import ipaddress
from django.conf import settings
from django.core.cache import cache
from django.http import HttpResponse
from django.utils.deprecation import MiddlewareMixin


def _admin_prefix():
    return '/' + (getattr(settings, 'ADMIN_URL', 'admin/') or 'admin/').strip('/')


def _is_ip_allowed(client_ip, allowlist):
    try:
        addr = ipaddress.ip_address(client_ip)
    except ValueError:
        return False
    for entry in allowlist:
        try:
            if '/' in entry:
                if addr in ipaddress.ip_network(entry, strict=False):
                    return True
            elif addr == ipaddress.ip_address(entry):
                return True
        except ValueError:
            continue
    return False


class AdminIPAllowlistMiddleware:
    """
    ADMIN_ALLOWED_IPS sozlangan bo'lsa, Django admin paneliga faqat ruxsat etilgan IP/CIDR lardan kirishga ruxsat beradi.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        allowlist = getattr(settings, 'ADMIN_ALLOWED_IPS', None) or []
        if allowlist:
            prefix = _admin_prefix()
            path = request.path or ''
            path_info = getattr(request, 'path_info', '') or ''
            is_admin_req = (
                path == prefix or path.startswith(prefix + '/')
                or path_info == prefix or path_info.startswith(prefix + '/')
                or path == f'/api{prefix}' or path.startswith(f'/api{prefix}/')
            )
            if is_admin_req:
                from core.views import get_client_ip
                if not _is_ip_allowed(get_client_ip(request), allowlist):
                    return HttpResponse(
                        "Admin paneliga kirish taqiqlangan.",
                        status=403, content_type='text/plain; charset=utf-8',
                    )
        return self.get_response(request)


class AdminLoginBruteForceMiddleware:
    """
    Django admin login sahifasini brute-force hujumlaridan himoya qiladi.
    Bir IP dan 15 daqiqa ichida 5 ta xato urinishdan so'ng 15 daqiqaga bloklanadi.
    """
    MAX_ATTEMPTS = 5
    WINDOW = 15 * 60

    def __init__(self, get_response):
        self.get_response = get_response

    @staticmethod
    def _is_admin_login(request):
        if request.method != 'POST':
            return False
        norm = request.path.rstrip('/')
        prefix = _admin_prefix()
        return norm.endswith(f'{prefix}/login') or norm.endswith('/admin/login')

    def __call__(self, request):
        if not self._is_admin_login(request):
            return self.get_response(request)

        from core.views import get_client_ip
        ip = get_client_ip(request)
        lock_key = f"admin_login_lock_{ip}"
        count_key = f"admin_login_fail_{ip}"

        if cache.get(lock_key):
            return HttpResponse(
                "Ko'p marotaba xato urinish. Xavfsizlik yuzasidan 15 daqiqaga bloklandingiz.",
                status=429, content_type='text/plain; charset=utf-8',
            )

        response = self.get_response(request)

        # Muvaffaqiyatli kirishda Django 302 qaytaradi, xatoda forma qayta ko'rsatiladi (200)
        if response.status_code == 200:
            fails = (cache.get(count_key) or 0) + 1
            if fails >= self.MAX_ATTEMPTS:
                cache.set(lock_key, True, timeout=self.WINDOW)
                cache.delete(count_key)
            else:
                cache.set(count_key, fails, timeout=self.WINDOW)
        elif response.status_code in (301, 302):
            cache.delete(count_key)
        return response


class SecurityHeadersMiddleware(MiddlewareMixin):
    """
    UZCERT & OWASP Security Headers Middleware.
    Adds defense-in-depth security headers and strips server information leak headers.
    """
    def process_response(self, request, response):
        # 1. Strip server disclosure headers
        if response.has_header('X-Powered-By'):
            del response['X-Powered-By']
        if response.has_header('Server'):
            del response['Server']

        # 2. Add HSTS (HTTP Strict Transport Security - 1 year, subdomains, preload)
        if not response.has_header('Strict-Transport-Security'):
            response['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains; preload'

        # 3. Add Clickjacking Protection
        if not response.has_header('X-Frame-Options'):
            response['X-Frame-Options'] = 'SAMEORIGIN'

        # 4. Prevent MIME-sniffing
        if not response.has_header('X-Content-Type-Options'):
            response['X-Content-Type-Options'] = 'nosniff'

        # 5. XSS Filter (Legacy browsers)
        if not response.has_header('X-XSS-Protection'):
            response['X-XSS-Protection'] = '1; mode=block'

        # 6. Referrer Policy
        if not response.has_header('Referrer-Policy'):
            response['Referrer-Policy'] = 'strict-origin-when-cross-origin'

        # 7. Device Permissions Policy
        if not response.has_header('Permissions-Policy'):
            response['Permissions-Policy'] = 'camera=(), microphone=(), geolocation=(), payment=()'

        # 8. Content-Security-Policy (OWASP & UZCERT)
        # Admin: allow self + inline/eval + assets so Jazzmin/AdminLTE renders properly
        # API endpoints: strict default-src 'none' (JSON API has no rendering need)
        # Frontend / Other views: allow self + essential CDNs
        if not response.has_header('Content-Security-Policy'):
            path = request.path or ''
            path_info = getattr(request, 'path_info', '')
            content_type = response.get('Content-Type', '')

            # Check if this is a Django Admin request
            admin_slug = _admin_prefix().strip('/')
            is_admin = (admin_slug in path) or (admin_slug in path_info) or ('admin' in path) or ('admin' in path_info)

            if is_admin:
                response['Content-Security-Policy'] = (
                    "default-src 'self'; "
                    "script-src 'self' 'unsafe-inline' 'unsafe-eval' https:; "
                    "style-src 'self' 'unsafe-inline' https:; "
                    "font-src 'self' data: https:; "
                    "img-src 'self' data: https: blob:; "
                    "connect-src 'self' https:; "
                    "frame-ancestors 'self'; "
                    "base-uri 'self'; "
                    "form-action 'self'"
                )
            elif content_type.startswith('application/json') or (path.startswith('/api/') and not content_type.startswith('text/html')):
                response['Content-Security-Policy'] = (
                    "default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
                )
            else:
                response['Content-Security-Policy'] = (
                    "default-src 'self'; "
                    "script-src 'self' https://cdn.tailwindcss.com; "
                    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
                    "font-src 'self' https://fonts.gstatic.com data:; "
                    "img-src 'self' data: https: blob:; "
                    "connect-src 'self' https://uzbamalaka.uz; "
                    "frame-ancestors 'self'; "
                    "base-uri 'self'; "
                    "form-action 'self'"
                )

        return response
