import DOMPurify from 'dompurify';

export const cleanCyrillicHtmlTags = (html: string | null | undefined): string => {
  if (!html) return '';
  return html
    .replace(/<ул>/gi, '<ul>')
    .replace(/<\/ул>/gi, '</ul>')
    .replace(/<ли>/gi, '<li>')
    .replace(/<\/ли>/gi, '</li>')
    .replace(/<п>/gi, '<p>')
    .replace(/<\/п>/gi, '</p>');
};

export const sanitizeHtml = (html: string | null | undefined): string => {
  if (!html) return '';
  return DOMPurify.sanitize(cleanCyrillicHtmlTags(html));
};

export const getImageUrl = (url: string | null | undefined): string => {
  if (!url) return '';
  if (url.startsWith('http://') || url.startsWith('https://')) {
    return url;
  }

  const rawConfigured = (import.meta.env.VITE_API_URL || import.meta.env.VITE_API_BASE_URL || '').trim();
  const isLocalConfigured = rawConfigured.includes('localhost') || rawConfigured.includes('127.0.0.1');
  const isLocalBrowser = typeof window !== 'undefined' && ['localhost', '127.0.0.1'].includes(window.location.hostname);
  const effectiveConfigured = (!isLocalConfigured || isLocalBrowser) ? rawConfigured : '';
  const baseUrl = effectiveConfigured.replace(/\/api\/?$/, '') || (typeof window !== 'undefined' ? window.location.origin : '');
  return `${baseUrl}${url.startsWith('/') ? '' : '/'}${url}`;
};

export const stripHtml = (html: string | null | undefined): string => {
  if (!html) return '';
  
  if (typeof DOMParser !== 'undefined') {
    try {
      const doc = new DOMParser().parseFromString(html, 'text/html');
      const text = doc.body.textContent || doc.body.innerText || '';
      return text.replace(/\s+/g, ' ').trim();
    } catch (e) {
      // fallback to regex
    }
  }

  return html
    .replace(/<[^>]*>/g, ' ')
    .replace(/&#39;/g, "'")
    .replace(/&#x27;/gi, "'")
    .replace(/&lsquo;/gi, "‘")
    .replace(/&rsquo;/gi, "’")
    .replace(/&ldquo;/gi, "“")
    .replace(/&rdquo;/gi, "”")
    .replace(/&quot;/gi, '"')
    .replace(/&apos;/gi, "'")
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&#\d+;/g, (match) => {
      const num = parseInt(match.slice(2, -1), 10);
      return isNaN(num) ? '' : String.fromCharCode(num);
    })
    .replace(/\s+/g, ' ')
    .trim();
};
