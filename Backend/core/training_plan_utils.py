"""Shared normalization and Excel import utilities for TrainingPlanRecord."""
from io import BytesIO
import re
import openpyxl

from .uzbek_alphabet import to_new_uzbek_alphabet

MONTH_CHOICES = [
    ('yanvar', 'Yanvar'),
    ('fevral', 'Fevral'),
    ('mart', 'Mart'),
    ('aprel', 'Aprel'),
    ('may', 'May'),
    ('iyun', 'Iyun'),
    ('iyul', 'Iyul'),
    ('avgust', 'Avgust'),
    ('sentabr', 'Sentabr'),
    ('oktabr', 'Oktabr'),
    ('noyabr', 'Noyabr'),
    ('dekabr', 'Dekabr'),
]

MONTH_LABEL_MAP = dict(MONTH_CHOICES)
MONTH_ORDER_MAP = {key: idx for idx, (key, _) in enumerate(MONTH_CHOICES, 1)}

REGION_CHOICES = [
    ('tashkent_city', 'Toşkent şahri'),
    ('tashkent_region', 'Toşkent viloyati'),
    ('sirdaryo', 'Sirdaryo viloyati'),
    ('jizzakh', 'Jizzax viloyati'),
    ('samarkand', 'Samarqand viloyati'),
    ('kashkadarya', 'Qaşqadaryo viloyati'),
    ('surkhandarya', 'Surxondaryo viloyati'),
    ('bukhara', 'Buxoro viloyati'),
    ('navoi', 'Navoiy viloyati'),
    ('khorezm', 'Xorazm viloyati'),
    ('andijan', 'Andijon viloyati'),
    ('namangan', 'Namangan viloyati'),
    ('fergana', 'Farğona viloyati'),
    ('karakalpakstan', 'Qoraqalpoğiston Respublikasi'),
]

STANDARD_DIRECTIONS = [
    ('fine_arts', "Tasviriy san'at (turlari böyiça)"),
    ('design', "Dizayn (turlari böyiça)"),
    ('applied_arts', "Amaliy san'at (turlari böyiça)"),
    ('graphics', "Grafika (turlari böyiça)"),
    ('art_history', "San'atşunoslik (turlari böyiça)"),
    ('sculpture', "Haykaltaroşlik (turlari böyiça)"),
    ('museology', "Muzeyşunoslik (turlari böyiça)"),
]

_CYRILLIC_RE = re.compile(r'[А-Яа-яЁёЎўҚқҒғҲҳ]')

_CYR_DIGRAPHS = {
    'Ў': 'Oʻ', 'ў': 'oʻ',
    'Қ': 'Q', 'қ': 'q',
    'Ғ': 'Gʻ', 'ғ': 'gʻ',
    'Ҳ': 'H', 'ҳ': 'h',
    'Ш': 'Sh', 'ш': 'sh',
    'Ч': 'Ch', 'ч': 'ch',
    'Ё': 'Yo', 'ё': 'yo',
    'Ю': 'Yu', 'ю': 'yu',
    'Я': 'Ya', 'я': 'ya',
    'Ц': 'Ts', 'ц': 'ts',
    'Щ': 'Shch', 'щ': 'shch',
}

_CYR_SIMPLE = {
    'А': 'A', 'а': 'a',
    'Б': 'B', 'б': 'b',
    'В': 'V', 'в': 'v',
    'Г': 'G', 'г': 'g',
    'Д': 'D', 'д': 'd',
    'Ж': 'J', 'ж': 'j',
    'З': 'Z', 'з': 'z',
    'И': 'I', 'и': 'i',
    'Й': 'Y', 'й': 'y',
    'К': 'K', 'к': 'k',
    'Л': 'L', 'л': 'l',
    'М': 'M', 'м': 'm',
    'Н': 'N', 'н': 'n',
    'О': 'O', 'о': 'o',
    'П': 'P', 'п': 'p',
    'Р': 'R', 'р': 'r',
    'С': 'S', 'с': 's',
    'Т': 'T', 'т': 't',
    'У': 'U', 'у': 'u',
    'Ф': 'F', 'ф': 'f',
    'Х': 'X', 'х': 'x',
    'Ъ': 'ʼ', 'ъ': 'ʼ',
    'Ы': 'I', 'ы': 'i',
    'Ь': '', 'ь': '',
    'Э': 'E', 'э': 'e',
}

_VOWELS = set('AEIOUÖaeiouöАЕЁИОУЫЭЮЯЎаеёиоуыэюяў')
_LOWER_NAME_SUFFIXES = {"o'g'li", "o‘g‘li", "oʻgʻli", "oʼgʼli", "öğli", "qizi", "uli", "kizi", "ugli"}


def transliterate_cyrillic(text: str) -> str:
    if not text or not _CYRILLIC_RE.search(text):
        return text
    out = []
    n = len(text)
    for i, ch in enumerate(text):
        if ch in ('Е', 'е'):
            prev = text[i - 1] if i > 0 else ''
            is_word_start = i == 0 or not prev.isalpha()
            after_vowel_or_sign = prev in _VOWELS or prev in ('Ъ', 'ъ', 'Ь', 'ь', "'", '’', '‘', 'ʻ', 'ʼ')
            if is_word_start or after_vowel_or_sign:
                out.append('Ye' if ch == 'Е' else 'ye')
            else:
                out.append('E' if ch == 'Е' else 'e')
        elif ch in _CYR_DIGRAPHS:
            repl = _CYR_DIGRAPHS[ch]
            if ch.isupper():
                nxt = text[i + 1] if i + 1 < n else ''
                prv = text[i - 1] if i > 0 else ''
                if (nxt.isalpha() and nxt.isupper()) or (prv.isalpha() and prv.isupper()):
                    repl = repl.upper()
            out.append(repl)
        elif ch in _CYR_SIMPLE:
            out.append(_CYR_SIMPLE[ch])
        else:
            out.append(ch)
    return ''.join(out)


def _smart_title_token(token: str, is_first: bool) -> str:
    low = token.lower()
    if low in _LOWER_NAME_SUFFIXES and not is_first:
        return low
    if '-' in token:
        return '-'.join(
            _smart_title_token(part, idx == 0 and is_first)
            for idx, part in enumerate(token.split('-'))
        )
    chars = list(low)
    for idx, ch in enumerate(chars):
        if ch.isalpha():
            chars[idx] = ch.upper()
            break
    return ''.join(chars)


def clean_workplace_text(raw: str | None) -> str:
    if not raw:
        return ''
    s = str(raw).replace('\u0131', 'i').replace('\u0130', 'I')
    s = re.sub(r'[\s\xa0]+', ' ', s).strip()
    s = transliterate_cyrillic(s)
    return to_new_uzbek_alphabet(s)


def clean_person_name(raw: str | None) -> str:
    if not raw:
        return ''
    s = str(raw).replace('\u0131', 'i').replace('\u0130', 'I')
    s = re.sub(r'[\s\xa0]+', ' ', s).strip()
    s = re.sub(r'\s+XXX\b\.?', '', s, flags=re.IGNORECASE).strip()
    s = transliterate_cyrillic(s)
    s = re.sub(r'([a-zöğıçş])([A-ZÖĞİŞÇ])', r'\1 \2', s)
    s = re.sub(r'\s+', ' ', s).strip()

    alpha_chars = [c for c in s if c.isalpha()]
    if len(alpha_chars) > 3 and all(c.isupper() for c in alpha_chars):
        tokens = s.split(' ')
        s = ' '.join(_smart_title_token(tok, i == 0) for i, tok in enumerate(tokens))
    else:
        tokens = s.split(' ')
        fixed = []
        for i, tok in enumerate(tokens):
            t_low = tok.lower()
            if t_low in _LOWER_NAME_SUFFIXES and i > 0:
                fixed.append(t_low)
            elif tok and tok[0].islower() and t_low not in _LOWER_NAME_SUFFIXES:
                chars = list(tok)
                chars[0] = chars[0].upper()
                fixed.append(''.join(chars))
            else:
                fixed.append(tok)
        s = ' '.join(fixed)

    tokens = s.split(' ')
    if tokens:
        last = tokens[-1]
        if last.endswith('.') and len(last.rstrip('.')) > 2 and '.' not in last[:-1]:
            tokens[-1] = last[:-1]
    s = ' '.join(tokens).strip()
    return to_new_uzbek_alphabet(s)


def _fold_lookup(text: str | None) -> str:
    if not text:
        return ''
    s = transliterate_cyrillic(str(text).replace('\u0131', 'i').replace('\u0130', 'I')).lower()
    s = (
        s.replace('ö', 'o')
        .replace('ğ', 'g')
        .replace('ş', 's')
        .replace('ç', 'c')
        .replace('sh', 's')
        .replace('ch', 'c')
    )
    s = re.sub(r"['‘’ʻʼ`.,]", '', s)
    return re.sub(r'\s+', ' ', s).strip()


def normalize_region(raw: str | None) -> tuple[str, str]:
    cleaned = clean_workplace_text(raw)
    if not cleaned:
        return ('', '')
    folded = _fold_lookup(cleaned)
    if 'toskent' in folded or 'toshkent' in folded or 'tashkent' in folded:
        if any(w in folded for w in ('sahar', 'sahri', 'city', 'gor')):
            return ('tashkent_city', 'Toşkent şahri')
        if 'viloyat' in folded or 'obl' in folded or 'region' in folded:
            return ('tashkent_region', 'Toşkent viloyati')
        return ('tashkent_city', 'Toşkent şahri')

    keyword_map = [
        ('sirdaryo', ('sirdaryo', 'Sirdaryo viloyati')),
        ('jizzax', ('jizzakh', 'Jizzax viloyati')),
        ('samarqand', ('samarkand', 'Samarqand viloyati')),
        ('qasqadaryo', ('kashkadarya', 'Qaşqadaryo viloyati')),
        ('surxondaryo', ('surkhandarya', 'Surxondaryo viloyati')),
        ('buxoro', ('bukhara', 'Buxoro viloyati')),
        ('navoiy', ('navoi', 'Navoiy viloyati')),
        ('xorazm', ('khorezm', 'Xorazm viloyati')),
        ('andijon', ('andijan', 'Andijon viloyati')),
        ('namangan', ('namangan', 'Namangan viloyati')),
        ('fargona', ('fergana', 'Farğona viloyati')),
        ('qoraqalpog', ('karakalpakstan', 'Qoraqalpoğiston Respublikasi')),
        ('qoraqalpoq', ('karakalpakstan', 'Qoraqalpoğiston Respublikasi')),
    ]
    for kw, result in keyword_map:
        if kw in folded:
            return result
    return ('', cleaned)


def normalize_direction(raw: str | None) -> tuple[str, str]:
    cleaned = clean_workplace_text(raw)
    if not cleaned:
        return ('custom:other', '')
    folded = _fold_lookup(cleaned)
    keyword_map = [
        ('tasviriy', ('fine_arts', "Tasviriy san'at (turlari böyiça)")),
        ('dizayn', ('design', 'Dizayn (turlari böyiça)')),
        ('amaliy', ('applied_arts', "Amaliy san'at (turlari böyiça)")),
        ('grafik', ('graphics', 'Grafika (turlari böyiça)')),
        ('sanatsunos', ('art_history', "San'atşunoslik (turlari böyiça)")),
        ('haykal', ('sculpture', 'Haykaltaroşlik (turlari böyiça)')),
        ('muzey', ('museology', 'Muzeyşunoslik (turlari böyiça)')),
    ]
    for kw, result in keyword_map:
        if kw in folded:
            return result
    return (f'custom:{cleaned.lower()}', cleaned)


_MONTH_ALIASES = [
    ('yanvar', 'yanvar'), ('january', 'yanvar'), ('январ', 'yanvar'),
    ('fevral', 'fevral'), ('february', 'fevral'), ('феврал', 'fevral'),
    ('mart', 'mart'), ('march', 'mart'), ('март', 'mart'),
    ('aprel', 'aprel'), ('april', 'aprel'), ('апрел', 'aprel'),
    ('may', 'may'), ('май', 'may'),
    ('iyun', 'iyun'), ('june', 'iyun'), ('июн', 'iyun'),
    ('iyul', 'iyul'), ('july', 'iyul'), ('июл', 'iyul'),
    ('avgust', 'avgust'), ('august', 'avgust'), ('август', 'avgust'),
    ('sentyabr', 'sentabr'), ('sentabr', 'sentabr'), ('september', 'sentabr'), ('сентябр', 'sentabr'),
    ('oktyabr', 'oktabr'), ('oktabr', 'oktabr'), ('october', 'oktabr'), ('октябр', 'oktabr'),
    ('noyabr', 'noyabr'), ('november', 'noyabr'), ('ноябр', 'noyabr'),
    ('dekabr', 'dekabr'), ('december', 'dekabr'), ('декабр', 'dekabr'),
]


def parse_month_key(raw: str | None) -> str:
    if not raw:
        return ''
    s = str(raw).strip()
    if not s:
        return ''
    low = s.lower()
    for alias, key in _MONTH_ALIASES:
        if re.search(rf'(?:^|\b|\d){re.escape(alias)}', low):
            return key

    # Match ISO date YYYY-MM-DD or DD.MM.YYYY
    iso_m = re.search(r'\b20\d{2}[-./](\d{1,2})(?:[-./]\d{1,2})?\b', s)
    if iso_m:
        m_num = int(iso_m.group(1))
        if 1 <= m_num <= 12:
            return MONTH_CHOICES[m_num - 1][0]

    dmy_m = re.search(r'\b\d{1,2}[./](\d{1,2})[./]20\d{2}\b', s)
    if dmy_m:
        m_num = int(dmy_m.group(1))
        if 1 <= m_num <= 12:
            return MONTH_CHOICES[m_num - 1][0]

    return ''


def parse_year_and_month(raw: str | None, default_year: int | None = None) -> tuple[int | None, str]:
    s = str(raw or '').strip()
    year_match = re.search(r'\b(20\d{2})\b', s)
    parsed_year = int(year_match.group(1)) if year_match else default_year
    parsed_month = parse_month_key(s)
    return parsed_year, parsed_month


def _find_header_and_map(rows_iter):
    """Scan initial rows for header names and map column indices."""
    scanned_non_empty = 0
    for row in rows_iter:
        if not any(row):
            continue
        scanned_non_empty += 1
        col_map = {}
        for idx, cell in enumerate(row):
            if cell is None:
                continue
            txt = clean_workplace_text(str(cell)).lower()
            folded = _fold_lookup(txt)
            if not folded:
                continue
            if txt.startswith('№') or folded in ('t/r', 'tr', 'n', 'no'):
                col_map.setdefault('num', idx)
            elif folded in ('fis', 'fio') or any(k in folded for k in ('fish', 'fio', 'ism familiya', 'tinglovci', 'familiya')):
                col_map.setdefault('full_name', idx)
            elif any(k in folded for k in ('hudud', 'viloyat')):
                col_map.setdefault('region', idx)
            elif 'is joyi' in folded or 'taskilot' in folded:
                col_map['workplace'] = idx
            elif 'muassasa' in folded and 'tugatgan' not in folded:
                col_map.setdefault('workplace', idx)
            elif 'yonalis' in folded or 'kurs' in folded:
                # Prefer exact 'yonalis'/'kurs nomi' over secondary columns like 'malaka osiradigan yonalisi'
                if folded in ('yonalis', 'kurs', 'kurs nomi', 'kurs nomi (yonalis)'):
                    col_map['course_name'] = idx
                else:
                    col_map.setdefault('course_name', idx)
            elif folded in ('oy', 'oylar', 'muddat', 'oqis muddati', 'oqis muddati (davri)'):
                col_map.setdefault('month', idx)
            elif folded in ('yil', 'reja yili'):
                col_map.setdefault('year', idx)
            elif folded in ('holat', 'holati', 'status'):
                col_map.setdefault('status', idx)

        if 'full_name' in col_map:
            return col_map
        if scanned_non_empty >= 15:
            break
    return None


def parse_training_plan_excel(file_bytes: bytes, target_year: int, force_year: bool = True) -> list[dict]:
    """
    Parse either:
    1) Official buyruq multi-sheet Excel (preferring 'JAMI ...' with month/direction section headers), or
    2) Simple flat template Excel (Yil | Oy | Yo'nalish | F.I.SH | Viloyat | Ish joyi | Holati).
    Never reads or returns sensitive PII columns (Passport, JSHSHIR, Phone, Birth Date).
    """
    wb = openpyxl.load_workbook(BytesIO(file_bytes), data_only=True, read_only=True)
    try:
        sheet_names = wb.sheetnames
        chosen_name = next((name for name in sheet_names if 'jami' in name.lower()), sheet_names[0])
        ws = wb[chosen_name]
        rows_iter = ws.iter_rows(min_row=1, values_only=True)

        col_map = _find_header_and_map(rows_iter)
        if not col_map or 'full_name' not in col_map:
            raise ValueError("Excel faylda 'F.I.SH' (yoki 'F.I.Ş') ustuni topilmadi.")

        records = []
        current_section_month = ''
        current_section_year = target_year
        current_section_course = ''
        blank_streak = 0
        has_num_col = 'num' in col_map
        name_idx = col_map['full_name']

        for row in rows_iter:
            if not any(row):
                blank_streak += 1
                if blank_streak > 200:
                    break
                continue
            blank_streak = 0

            non_empty = [str(c).strip() for c in row if c is not None and str(c).strip() != '']
            raw_name = row[name_idx] if name_idx < len(row) else None
            name_str = str(raw_name).strip() if raw_name is not None else ''

            # Detect section headers (e.g. '2028-yil YANVAR' or "Tasviriy san'at (turlari böyiça) yönalişi")
            if len(non_empty) == 1 and (not name_str or non_empty[0] == name_str):
                header_text = non_empty[0]
                sec_year, sec_month = parse_year_and_month(header_text)
                if sec_month:
                    current_section_month = sec_month
                    if sec_year and not force_year:
                        current_section_year = sec_year
                elif any(k in _fold_lookup(header_text) for k in ('yonalis', 'tasviriy', 'dizayn', 'amaliy', 'grafika', 'sanatsunos', 'haykal', 'muzey')):
                    current_section_course = header_text
                continue

            if not name_str or _fold_lookup(name_str) in ('fish', 'fis', 'fio', 'jami', 'hammasi', 'kontengent'):
                continue

            if has_num_col:
                num_idx = col_map['num']
                num_val = row[num_idx] if num_idx < len(row) else None
                if num_val is not None and str(num_val).strip() != '':
                    num_txt = str(num_val).strip()
                    if not re.match(r'^\d+\.?$', num_txt):
                        continue

            def _cell(key: str) -> str:
                idx = col_map.get(key)
                if idx is None or idx >= len(row) or row[idx] is None:
                    return ''
                val = str(row[idx]).strip()
                return '' if val.lower() == 'nan' else val

            raw_month = _cell('month')
            raw_year = _cell('year')
            parsed_row_year, parsed_row_month = parse_year_and_month(raw_month)

            if force_year:
                row_year = target_year
            else:
                if raw_year and re.search(r'20\d{2}', raw_year):
                    row_year = int(re.search(r'(20\d{2})', raw_year).group(1))
                elif parsed_row_year:
                    row_year = parsed_row_year
                else:
                    row_year = current_section_year or target_year

            row_month = parsed_row_month or current_section_month or 'yanvar'
            raw_course = _cell('course_name') or current_section_course
            raw_region = _cell('region')
            raw_workplace = _cell('workplace')
            raw_status = _cell('status')
            if not raw_status or raw_status == '-':
                raw_status = 'Rejalaştirilgan'

            cleaned_name = clean_person_name(name_str)
            if not cleaned_name:
                continue

            _, norm_region = normalize_region(raw_region)
            _, norm_course = normalize_direction(raw_course)

            records.append({
                'plan_year': row_year,
                'plan_month': row_month,
                'full_name': cleaned_name,
                'region': norm_region,
                'workplace': clean_workplace_text(raw_workplace),
                'course_name': norm_course,
                'status': to_new_uzbek_alphabet(raw_status),
                'order': len(records) + 1,
            })

        return records
    finally:
        wb.close()
