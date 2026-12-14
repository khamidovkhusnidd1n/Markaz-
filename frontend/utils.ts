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

const UZ_PROTECTED_TOKEN_RE =
  /(<[^>]+>|https?:\/\/[^\s<>"']+|www\.[^\s<>"']+|[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|\{\{[^}]+\}\}|&[a-zA-Z#0-9]+;|\b(?:WhatsApp|Photoshop|Chrome|Sketch|ArchiCAD|AutoCAD|English|Microsoft|Dashboard|Pushkin|Chopin|Bach|Michelangelo|UNESCO|UZCERT|Cashback|Check)\b)/gi;

function convertUzPlainSegment(segment: string): string {
  return segment
    .replace(/O[\u02bb\u2018\u2019'`\u02bc]/g, 'Ö')
    .replace(/o[\u02bb\u2018\u2019'`\u02bc]/g, 'ö')
    .replace(/G[\u02bb\u2018\u2019'`\u02bc]/g, 'Ğ')
    .replace(/g[\u02bb\u2018\u2019'`\u02bc]/g, 'ğ')
    .replace(/SH/g, 'Ş')
    .replace(/Sh/g, 'Ş')
    .replace(/sh/g, 'ş')
    .replace(/CH/g, 'Ç')
    .replace(/Ch/g, 'Ç')
    .replace(/ch/g, 'ç');
}

export const toNewUzbekAlphabet = (text: string | null | undefined): string => {
  if (!text || typeof text !== 'string') return text || '';
  const parts = text.split(UZ_PROTECTED_TOKEN_RE);
  return parts
    .map((part, idx) => (idx % 2 === 1 ? part : convertUzPlainSegment(part)))
    .join('');
};

const UZ_SKIP_KEYS = new Set([
  'id', 'slug', 'url', 'photo_url', 'photoUrl', 'image', 'image_url', 'imageUrl',
  'cover_image', 'cover_image_url', 'coverImageUrl', 'file', 'file_url', 'fileUrl',
  'pdf_url', 'pdfUrl', 'thumbnail_url', 'thumbnailUrl', 'video', 'video_url', 'videoUrl',
  'email', 'phone', 'phone_numbers', 'phoneNumbers', 'telegram', 'telegram_link', 'telegramLink',
  'website', 'link', 'external_url', 'externalUrl', 'date', 'created_at', 'createdAt',
  'updated_at', 'updatedAt', 'status', 'category', 'type', 'record_type', 'recordType',
  'series', 'number', 'application_number', 'applicationNumber', 'application_type',
  'applicationType', 'course_type', 'courseType', 'code', 'country_code', 'countryCode',
  'flag', 'icon', 'icon_name', 'iconName', 'color', 'color_classes', 'colorClasses',
  'question_type', 'questionType', 'file_type', 'fileType', 'mime_type', 'mimeType',
  'ext', 'extension', 'language', 'lang',
  'key', 'token', 'access', 'refresh', 'username', 'password',
  'requestedSections', 'regionKey', 'directionKey', 'year',
]);

export function convertObjectToNewUzbek<T>(value: T): T {
  if (typeof value === 'string') {
    return toNewUzbekAlphabet(value) as unknown as T;
  }
  if (Array.isArray(value)) {
    return value.map((item) => convertObjectToNewUzbek(item)) as unknown as T;
  }
  if (value && typeof value === 'object') {
    const out: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(value as Record<string, unknown>)) {
      if (UZ_SKIP_KEYS.has(k) || k.endsWith('_ru') || k.endsWith('_en') || k.endsWith('Url') || k.endsWith('_url')) {
        out[k] = v;
      } else {
        out[k] = convertObjectToNewUzbek(v);
      }
    }
    return out as T;
  }
  return value;
}
