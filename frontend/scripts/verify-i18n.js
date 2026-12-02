import fs from 'node:fs';
import assert from 'node:assert/strict';
import i18next from 'i18next';

const resources = Object.fromEntries(
  ['uz', 'ru', 'en'].map(lang => [
    lang,
    { translation: JSON.parse(fs.readFileSync(new URL(`../i18n/locales/${lang}.json`, import.meta.url), 'utf8')) },
  ])
);

function leaves(obj, prefix = '') {
  return Object.entries(obj).flatMap(([key, value]) =>
    typeof value === 'object' && value !== null ? leaves(value, prefix + key + '.') : [prefix + key]
  );
}

function getNested(obj, path) {
  return path.split('.').reduce((acc, part) => (acc && typeof acc === 'object' ? acc[part] : undefined), obj);
}

const uzKeys = leaves(resources.uz.translation);
assert.ok(uzKeys.length > 0, 'uz.json must not be empty');

// Strict check: verify every UZ key exists with a non-empty value directly in each locale file (no fallback masking)
for (const lang of ['uz', 'ru', 'en']) {
  const bundle = resources[lang].translation;
  const missing = uzKeys.filter(key => {
    const val = getNested(bundle, key);
    return typeof val !== 'string' || val.trim().length === 0;
  });
  assert.equal(missing.length, 0, `${lang}.json missing/empty keys: ${missing.slice(0, 10).join(', ')}`);
}

// Verify i18next fallback to Uzbek works when a key is intentionally absent in RU/EN
const fallbackResources = structuredClone(resources);
fallbackResources.uz.translation.__fallback_probe__ = 'Uzbek Fallback OK';
await i18next.init({ resources: fallbackResources, fallbackLng: 'uz', interpolation: { escapeValue: false } });
await i18next.changeLanguage('en');
assert.equal(i18next.t('__fallback_probe__'), 'Uzbek Fallback OK');

console.log(`UZ/RU/EN strict key check (${uzKeys.length} keys x 3 locales) and Uzbek fallback passed.`);
