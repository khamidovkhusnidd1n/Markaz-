"""
Official Uzbek Latin alphabet converter per Law No. OʻRQ-1184 (21.10.2026):
    Oʻ / oʻ -> Ö / ö
    Gʻ / gʻ -> Ğ / ğ
    Sh / sh -> Ş / ş
    Ch / ch -> Ç / ç

Preserves HTML tags, URLs, emails, template placeholders, and foreign brand names.
"""
import re

PROTECTED_TOKEN_RE = re.compile(
    r'(<[^>]+>'
    r'|https?://[^\s<>"\']+'
    r'|www\.[^\s<>"\']+'
    r'|[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}'
    r'|\{\{[^}]+\}\}'
    r'|&[a-zA-Z#0-9]+;'
    r'|\b(?:WhatsApp|Photoshop|Chrome|Sketch|ArchiCAD|AutoCAD|English|Microsoft|Dashboard|Pushkin|Chopin|Bach|Michelangelo|UNESCO|UZCERT|Cashback|Check)\b)',
    re.IGNORECASE,
)

_O_UPPER = re.compile(r"O[\u02bb\u2018\u2019'`\u02bc]")
_O_LOWER = re.compile(r"o[\u02bb\u2018\u2019'`\u02bc]")
_G_UPPER = re.compile(r"G[\u02bb\u2018\u2019'`\u02bc]")
_G_LOWER = re.compile(r"g[\u02bb\u2018\u2019'`\u02bc]")


def _convert_plain(segment: str) -> str:
    segment = _O_UPPER.sub('Ö', segment)
    segment = _O_LOWER.sub('ö', segment)
    segment = _G_UPPER.sub('Ğ', segment)
    segment = _G_LOWER.sub('ğ', segment)
    segment = segment.replace('SH', 'Ş').replace('Sh', 'Ş').replace('sh', 'ş')
    segment = segment.replace('CH', 'Ç').replace('Ch', 'Ç').replace('ch', 'ç')
    return segment


def to_new_uzbek_alphabet(text: str) -> str:
    if not text or not isinstance(text, str):
        return text
    parts = PROTECTED_TOKEN_RE.split(text)
    return ''.join(
        part if idx % 2 == 1 else _convert_plain(part)
        for idx, part in enumerate(parts)
    )
