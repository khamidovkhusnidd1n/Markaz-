# Sayt tuzatish cheklisti

- [x] Ariza kuzatuvi: aniq ariza raqami + telefon, faqat holat maydonlari, POST va no-store
- [x] Diplom fayllari: Django, Apache orqali xodimning model ruxsatini tekshirish
- [x] Model ruxsatlari: oddiy akkaunt va cheklangan xodim vakolatlari
- [x] Kontent keshi va xavfsizlik cheklovlarini alohida cache aliaslariga ajratish
- [x] Tinglovchilar ro'yxatini yopish, bosh sahifa va Students sertifikat qidiruvini serverga o'tkazish
- [x] Yashirilgan materiallar previewlarini yopish
- [x] Bo'limlar va 36 ta TypeScript xatosini bartaraf qilish
- [x] API uchun 15 soniya chegarasi, same-origin rasm URLlari, sahifaga kerakli bo'limlarni yuklash
- [x] Eski so'rov javobining yangi sahifa ma'lumotlarini almashtirishidan himoya
- [x] Build oldidan typecheck, tarjima fallback testi va ishga tushirish yo'llari
- [x] Fayl limitini 25 MB ga birxillashtirish va mobil kattalashtirish
- [x] Typecheck, UZ/RU/EN tarjima resolution/fallback va uch sahifa render testi o'tdi
- [x] Production frontend build o'tdi
- [x] Backend regressiya testlari yozildi
- [x] Django system check va barcha 46 ta backend testlari bajarildi (OK)
- [ ] Brauzerda haqiqiy backend bilan yakuniy integratsiya tekshiruvi

Jonli serverga joylashtirish bu ishga kirmaydi.

## Keyingi tekshiruv buyruqlari

Backend papkasida: `python manage.py check` va `python manage.py test core.tests`.
Frontend papkasida: `npm test` va `npm run build`.

Frontend va backend birga chiqarilishi kerak: ariza tracking endi POST orqali
`q` va `phone` qabul qiladi. Sertifikat tekshiruvi to'liq tur va raqamni talab qiladi.
Apache uchun yangilangan root va media .htaccess qoidalari ham chiqarilishi kerak.
Nginx konfiguratsiyasidagi media so'rovlarini Django orqali uzatish saqlanadi.
Bu qoidalar jonli serverda hali qo'llanmagan va sinovdan o'tkazilmagan.

Kontent sahifaga qarab yuklanadi; uzoq ro'yxatlar uchun to'liq pagination bu o'zgarishga kirmaydi.
