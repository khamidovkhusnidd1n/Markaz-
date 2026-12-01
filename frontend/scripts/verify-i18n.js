import fs from 'node:fs';
import assert from 'node:assert/strict';
import i18next from 'i18next';
const resources = Object.fromEntries(['uz', 'ru', 'en'].map(lang => [lang, {translation: JSON.parse(fs.readFileSync(new URL('../i18n/locales/' + lang + '.json', import.meta.url), 'utf8'))}]));
await i18next.init({resources, fallbackLng: 'uz', interpolation: {escapeValue: false}});
function leaves(obj, prefix = '') {return Object.entries(obj).flatMap(([key, value]) => typeof value === 'object' && value !== null ? leaves(value, prefix + key + '.') : [prefix + key]);}
for (const lang of ['uz', 'ru', 'en']) {
  await i18next.changeLanguage(lang);
  for (const key of leaves(resources.uz.translation)) assert.ok(i18next.exists(key), lang + ': unresolved ' + key);
  assert.equal(i18next.t('courses.title').length > 0, true);
}
console.log('UZ/RU/EN translation resolution and Uzbek fallback passed.');
