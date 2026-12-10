# -*- coding: utf-8 -*-
from datetime import date
from django.db import migrations
from core.uzbek_alphabet import to_new_uzbek_alphabet


DOC1_UZ_RAW = """O‘ZBEKISTON BADIIY AKADEMIYASI HUZURIDAGI BADIIY TA’LIM YO‘NALISHLARIDA PEDAGOG VA MUTAXASSIS KADRLARNI QAYTA TAYYORLASH HAMDA ULARNING MALAKASINI OSHIRISH MARKAZI

KORRUPSIYAGA QARSHI KURASHISH CHORA-TADBIRLARI

Umumiy ma’lumot
1. O‘zbekiston Badiiy akademiyasi huzuridagi Badiiy ta’lim yo‘nalishlarida pedagog va mutaxassis kadrlarni qayta tayyorlash hamda ularning malakasini oshirish markazida korrupsiyaning oldini olish, xizmat faoliyatida qonuniylik, halollik, xolislik va shaffoflik tamoyillariga rioya etish muhim vazifalardan biri hisoblanadi.
2. Markazda korrupsiyaga qarshi kurashish ishlari O‘zbekiston Respublikasining “Korrupsiyaga qarshi kurashish to‘g‘risida”gi Qonuni, “Manfaatlar to‘qnashuvi to‘g‘risida”gi Qonuni, “Ta’lim to‘g‘risida”gi Qonuni hamda boshqa tegishli qonunchilik hujjatlari talablariga muvofiq amalga oshiriladi.
3. Korrupsiya shaxsning o‘z mansab yoki xizmat mavqeyidan shaxsiy yoxud o‘zga shaxslarning manfaatlarini ko‘zlab moddiy yoki nomoddiy naf olish maqsadida qonunga xilof ravishda foydalanishini anglatadi. Shu sababli korrupsiyaga qarshi kurashish faqat sodir etilgan huquqbuzarliklarni aniqlash bilan cheklanmay, balki bunday holatlarga sabab bo‘lishi mumkin bo‘lgan shart-sharoitlarni barvaqt aniqlash va bartaraf etishni ham nazarda tutadi.
4. Korrupsiyaga qarshi kurashish Markaz faoliyatining barcha yo‘nalishlarida, jumladan, tinglovchilarni o‘qishga qabul qilish, ta’lim jarayonini tashkil etish, kadrlar bilan ishlash, moliyaviy-xo‘jalik faoliyati, davlat xaridlarini amalga oshirish, shartnomaviy munosabatlar va xizmat ko‘rsatish jarayonlarida qonuniylikni ta’minlashni nazarda tutadi.

Korrupsiyaga qarshi kurashishning asosiy tamoyillari
5. Markaz faoliyatida korrupsiyaga qarshi kurashish O‘zbekiston Respublikasining “Korrupsiyaga qarshi kurashish to‘g‘risida”gi Qonunida belgilangan asosiy prinsiplar hamda ta’lim sohasidagi qonunchilik talablariga asoslanadi.
Jumladan:
• qonuniylik va qonun ustuvorligiga rioya qilish;
• fuqarolarning huquqlari, erkinliklari va qonuniy manfaatlari ustuvorligini ta’minlash;
• ochiqlik va shaffoflik tamoyillariga amal qilish;
• faoliyatda tizimlilik va izchillikni ta’minlash;
• xodimlarning halolligi, mas’uliyati va hisobdorligini oshirish;
• xizmat vazifalarini xolis va vijdonan bajarish;
• korrupsiyaviy xavf-xatarlarning oldini olish choralarini ustuvor qo‘llash;
• manfaatlar to‘qnashuviga yo‘l qo‘ymaslik va yuzaga kelgan holatlarni qonunchilikda belgilangan tartibda tartibga solish;
• korrupsiyaga oid huquqbuzarliklarga nisbatan murosasiz munosabatni shakllantirish;
• korrupsiyaga qarshi kurashish sohasida xodimlarning huquqiy bilimi va madaniyatini oshirish.
6. Mazkur tamoyillar Markaz faoliyatida qarorlar qabul qilish, tashkiliy va boshqaruv jarayonlarini amalga oshirish, tinglovchilar hamda hamkor tashkilotlar bilan munosabatlarni yo‘lga qo‘yishda muhim mezon hisoblanadi.

Korrupsiyaviy xavf-xatarlarning oldini olish
7. Markaz faoliyatida korrupsiyaviy xavf-xatarlar yuzaga kelishi mumkin bo‘lgan jarayonlarni aniqlash, ularning sabab va shart-sharoitlarini o‘rganish hamda oldini olishga alohida e’tibor qaratiladi.
Bunda quyidagi yo‘nalishlar muhim ahamiyatga ega:
• tinglovchilarni o‘qishga qabul qilish jarayonida belgilangan talab va mezonlarga rioya etish, qabul shartlari va tartiblari to‘g‘risidagi ma’lumotlarning ochiqligini ta’minlash;
• ta’lim jarayonida tinglovchilarning bilim va ko‘nikmalarini baholashning xolisligi, adolatliligi va shaffofligini ta’minlash;
• tinglovchilarga nisbatan asossiz imtiyozlar yoki ustunliklar berilishiga yo‘l qo‘ymaslik;
• xizmat vazifalarini bajarishda mansab vakolatlaridan shaxsiy manfaatlar yo‘lida foydalanishga yo‘l qo‘ymaslik;
• xodimlarni ishga qabul qilish, lavozimga tayinlash va rag‘batlantirish jarayonlarida qonuniylik hamda xolislikka rioya etish;
• davlat xaridlari va moliyaviy operatsiyalarda qonunchilik talablariga, ochiqlik, raqobat va xolislik prinsiplariga amal qilish;
• moddiy va moliyaviy resurslardan maqsadli, oqilona hamda samarali foydalanish;
• shartnomalar tuzish va xizmat ko‘rsatuvchi tashkilotlarni tanlashda manfaatlar to‘qnashuviga yo‘l qo‘ymaslik;
• xodimlar va tinglovchilar bilan munosabatlarda adolat, tenglik va o‘zaro hurmat tamoyillariga amal qilish.
8. Korrupsiyaviy xavf-xatarlarni kamaytirish maqsadida Markaz faoliyatidagi tashkiliy, ta’limiy, moliyaviy va ma’muriy jarayonlar tahlil qilinishi, mavjud kamchiliklarni bartaraf etish hamda ichki nazorat mexanizmlarini takomillashtirishga qaratilgan choralar ko‘rilishi muhim hisoblanadi.

Ta’lim jarayonida qonuniylik va shaffoflikni ta’minlash
9. Markaz faoliyatining asosiy yo‘nalishlaridan biri pedagog va mutaxassis kadrlarni qayta tayyorlash hamda ularning malakasini oshirishdan iborat. Shu bois ta’lim jarayonining barcha bosqichlarida qonuniylik, xolislik va shaffoflikni ta’minlash korrupsiyaning oldini olishning muhim yo‘nalishi hisoblanadi.
O‘zbekiston Respublikasining “Ta’lim to‘g‘risida”gi Qonunida ta’lim sohasida kamsitishlarga yo‘l qo‘ymaslik, ta’lim olish uchun teng imkoniyatlarni ta’minlash, ta’lim faoliyatida ochiqlik va shaffoflik kabi prinsiplar belgilangan.
10. Ushbu talablardan kelib chiqib, Markazda tinglovchilarni o‘qishga qabul qilish, o‘quv mashg‘ulotlarini tashkil etish, bilimlarni baholash, yakuniy nazorat va tegishli hujjatlarni rasmiylashtirish jarayonlarida belgilangan mezonlarga rioya etilishi, har bir tinglovchiga teng va xolis munosabatda bo‘linishi muhim ahamiyat kasb etadi.

Xodimlarning mas’uliyati
11. Markaz xodimlari o‘z xizmat vazifalarini bajarishda korrupsiyaga qarshi kurashish talablariga rioya etishi, xizmat mavqeyidan shaxsiy manfaatlar yo‘lida foydalanmasligi, noqonuniy manfaat yoki imtiyozlarni qabul qilmasligi hamda korrupsiyaviy holatlarga olib kelishi mumkin bo‘lgan vaziyatlarning oldini olishi lozim.
Xodimlar:
• xizmat vazifalarini qonunchilik va lavozim majburiyatlariga muvofiq bajarishi;
• o‘z vakolatlaridan shaxsiy yoki boshqa shaxslarning manfaatlari yo‘lida foydalanmasligi;
• xizmat faoliyati bilan bog‘liq qarorlarni qabul qilishda xolislik va adolat tamoyillariga amal qilishi;
• manfaatlar to‘qnashuvi yuzaga kelgan yoki yuzaga kelishi mumkin bo‘lgan holatlar haqida qonunchilikda belgilangan tartibda xabar berishi;
• xizmat faoliyati davomida ma’lum bo‘lgan maxfiy axborot va shaxsga doir ma’lumotlarni qonunchilik talablariga muvofiq himoya qilishi;
• korrupsiyaviy huquqbuzarliklar yoki ularga imkon beruvchi holatlarga duch kelganda belgilangan tartibda tegishli choralar ko‘rilishiga ko‘maklashishi zarur.
Har bir xodim o‘z faoliyatida halollik, xolislik, mas’uliyat va kasbiy odob-axloq qoidalariga amal qilishi, shuningdek, Markazning qonuniy manfaatlarini ta’minlashga mas’uliyat bilan yondashishi kerak.

Korrupsiyaga qarshi kurashish madaniyatini shakllantirish
12. Markazda korrupsiyaga qarshi kurashish madaniyatini shakllantirish maqsadida xodimlarning huquqiy savodxonligini oshirish, tushuntirish va targ‘ibot tadbirlarini tashkil etish, korrupsiyaviy xavf-xatarlar to‘g‘risida xabardorlikni kuchaytirish hamda faoliyat jarayonlarida ochiqlik va hisobdorlikni ta’minlashga qaratilgan chora-tadbirlar amalga oshiriladi.
13. Korrupsiyaga qarshi kurashish madaniyatini shakllantirishda xodimlarning qonunchilik talablarini bilishi, xizmat odob-axloqi qoidalariga rioya etishi, manfaatlar to‘qnashuvini o‘z vaqtida aniqlashi va bunday holatlarning oldini olishga mas’uliyat bilan yondashishi muhim o‘rin tutadi.
Shuningdek, Markaz faoliyatiga oid ma’lumotlarning qonunchilikda belgilangan tartibda rasmiy veb-saytda yoritilishi, ta’lim jarayonlari va tashkiliy faoliyatning ochiqligini ta’minlash, jismoniy va yuridik shaxslarning murojaatlarini belgilangan tartibda ko‘rib chiqish korrupsiyaviy xavf-xatarlarni kamaytirishga xizmat qiladi.
14. Korrupsiyaga qarshi kurashish barcha xodimlarning umumiy mas’uliyati bo‘lib, Markaz faoliyatida qonuniylik, halollik, adolat va shaffoflik muhitini shakllantirishga, ta’lim xizmatlari sifatini oshirishga hamda jamoatchilik ishonchini mustahkamlashga xizmat qiladi.

Normativ-huquqiy asoslar
• O‘zbekiston Respublikasining 2017-yil 3-yanvardagi O‘RQ-419-son “Korrupsiyaga qarshi kurashish to‘g‘risida”gi Qonuni.
• O‘zbekiston Respublikasining 2024-yil 5-iyundagi O‘RQ-931-son “Manfaatlar to‘qnashuvi to‘g‘risida”gi Qonuni.
• O‘zbekiston Respublikasining 2020-yil 23-sentabrdagi O‘RQ-637-son “Ta’lim to‘g‘risida”gi Qonuni.
• O‘zbekiston Respublikasining 2021-yil 22-apreldagi O‘RQ-684-son “Davlat xaridlari to‘g‘risida”gi Qonuni."""

DOC1_RU = """ЦЕНТР ПЕРЕПОДГОТОВКИ И ПОВЫШЕНИЯ КВАЛИФИКАЦИИ ПЕДАГОГИЧЕСКИХ И СПЕЦИАЛЬНЫХ КАДРОВ ПО НАПРАВЛЕНИЯМ ХУДОЖЕСТВЕННОГО ОБРАЗОВАНИЯ ПРИ АКАДЕМИИ ХУДОЖЕСТВ УЗБЕКИСТАНА

МЕРЫ ПО ПРОТИВОДЕЙСТВИЮ КОРРУПЦИИ

Общие сведения
1. В Центре при Академии художеств Узбекистана предупреждение коррупции, соблюдение принципов законности, честности, беспристрастности и прозрачности в служебной деятельности являются одними из приоритетных задач.
2. Работа по противодействию коррупции осуществляется в соответствии с Законами Республики Узбекистан «О противодействии коррупции» (ЗРУ-419), «О конфликте интересов» (ЗРУ-931), «Об образовании» (ЗРУ-637) и «О государственных закупках» (ЗРУ-684).
3. Противодействие коррупции включает не только выявление правонарушений, но и раннее устранение причин и условий, способствующих их возникновению во всех направлениях деятельности Центра: приём слушателей, организация учебного процесса, кадровая работа, финансово-хозяйственная деятельность, государственные закупки и договорные отношения.

Основные принципы противодействия коррупции
• соблюдение законности и верховенства закона;
• приоритет прав, свобод и законных интересов граждан;
• открытость, прозрачность, системность и последовательность деятельности;
• повышение честности, ответственности и подотчётности сотрудников;
• приоритетное применение превентивных мер по предупреждению коррупционных рисков;
• недопущение и своевременное урегулирование конфликта интересов;
• формирование нетерпимого отношения к коррупционным правонарушениям.

Предупреждение коррупционных рисков и прозрачность учебного процесса
Особое внимание уделяется соблюдению установленных критериев при приёме слушателей, объективности и прозрачности оценки знаний и итоговой аттестации, недопущению необоснованных привилегий, законности в кадровых вопросах и государственных закупках.

Ответственность сотрудников и антикоррупционная культура
Сотрудники обязаны добросовестно исполнять должностные обязанности, не допускать использования служебного положения в личных целях, защищать персональные данные, своевременно сообщать о конфликте интересов и способствовать укреплению доверия общественности через открытое освещение деятельности Центра на официальном веб-сайте."""

DOC1_EN = """CENTER FOR RETRAINING AND PROFESSIONAL DEVELOPMENT OF PEDAGOGICAL AND SPECIALIST PERSONNEL IN ART EDUCATION UNDER THE ACADEMY OF ARTS OF UZBEKISTAN

ANTI-CORRUPTION MEASURES

General Information
1. Preventing corruption and upholding legality, integrity, impartiality, and transparency are core institutional priorities of the Center under the Academy of Arts of Uzbekistan.
2. Anti-corruption activities are governed by the Laws of the Republic of Uzbekistan 'On Combating Corruption' (O‘RQ-419), 'On Conflict of Interest' (O‘RQ-931), 'On Education' (O‘RQ-637), and 'On Public Procurement' (O‘RQ-684).
3. Anti-corruption measures cover early identification and elimination of corruption drivers across admissions, academic instruction, assessment, human resources, financial operations, public procurement, and contractual partnerships.

Core Principles
• rule of law and primacy of citizens' rights and legitimate interests;
• openness, transparency, and systematic accountability;
• impartial and conscientious performance of official duties;
• proactive prevention of corruption risks and conflicts of interest;
• zero tolerance toward corrupt practices and continuous legal awareness.

Academic Transparency & Staff Accountability
Equal opportunity, merit-based evaluation, objective certification, protection of confidential and personal data, and regular public reporting on the Center's official website ensure institutional integrity and public trust."""


DOC2_UZ_RAW = """O‘ZBEKISTON BADIIY AKADEMIYASI HUZURIDAGI BADIIY TA’LIM YO‘NALISHLARIDA PEDAGOG VA MUTAXASSIS KADRLARNI QAYTA TAYYORLASH HAMDA ULARNING MALAKASINI OSHIRISH MARKAZI

KORRUPSIYAVIY XAVF-XATARLARNI ANIQLASH VA BAHOLASH

Umumiy ma’lumot
Korrupsiyaviy xavf-xatarlarni aniqlash va baholash Markaz faoliyatida korrupsiyaga olib kelishi mumkin bo‘lgan sabablar, shart-sharoitlar va jarayonlarni o‘z vaqtida aniqlash hamda ularni bartaraf etishga qaratilgan muhim profilaktik yo‘nalish hisoblanadi.
Mazkur jarayon Markazning tashkiliy, ta’limiy, moliyaviy-xo‘jalik va boshqaruv faoliyatini tahlil qilish, korrupsiyaviy xavf-xatarlar mavjud bo‘lishi mumkin bo‘lgan yo‘nalishlarni aniqlash va ularni kamaytirish choralarini belgilashni nazarda tutadi.

Korrupsiyaviy xavf-xatarlarni baholashning maqsadi
Korrupsiyaviy xavf-xatarlarni baholashdan asosiy maqsad:
• korrupsiyaviy xavf-xatarlar yuzaga kelishi mumkin bo‘lgan faoliyat yo‘nalishlarini aniqlash;
• korrupsiyaga sabab bo‘luvchi omillar va shart-sharoitlarni o‘rganish;
• korrupsiyaviy xavf-xatarlarning ehtimoli va ta’sir darajasini baholash;
• aniqlangan xavf-xatarlarni kamaytirish yoki bartaraf etish choralarini ishlab chiqish;
• korrupsiyaga qarshi profilaktik tadbirlarning samaradorligini oshirish.

Korrupsiyaviy xavf-xatarlar yuzaga kelishi mumkin bo‘lgan yo‘nalishlar
1. Tinglovchilarni qabul qilish jarayoni
• tinglovchilarni qabul qilishda belgilangan tartib va mezonlarga rioya etmaslik;
• ayrim nomzodlarga asossiz imtiyoz yoki ustunlik berish;
• qabul jarayonida xolislik va shaffoflik talablarini buzish.

2. Ta’lim jarayonini tashkil etish
• tinglovchilarning bilimini baholashda xolislikka rioya qilmaslik;
• ta’lim natijalarini rasmiylashtirishda qonunbuzilishlarga yo‘l qo‘yish;
• o‘quv jarayonini tashkil etishda shaxsiy manfaatdorlikka asoslangan qarorlar qabul qilish.

3. Kadrlar bilan ishlash
• ishga qabul qilish, lavozimga tayinlash va mehnat munosabatlarida tanish-bilishchilikka yo‘l qo‘yish;
• xodimlarni rag‘batlantirish va mukofotlashda xolislik tamoyillariga rioya qilmaslik;
• qarindoshlik yoki boshqa shaxsiy aloqalar sababli asossiz imtiyozlar berish.

4. Moliyaviy-xo‘jalik faoliyati
• moliyaviy mablag‘lardan foydalanishda qonunchilik talablarini buzish;
• xaridlar jarayonida manfaatlar to‘qnashuviga yo‘l qo‘yish;
• tovarlar, ishlar va xizmatlar qiymatini belgilashda shaffoflikni ta’minlamaslik;
• moddiy boyliklardan maqsadsiz foydalanish.

5. Shartnomalar va hamkorlik munosabatlari
• shartnomalar tuzishda ayrim tashkilot yoki shaxslarga asossiz ustunlik berish;
• xizmat ko‘rsatuvchi tashkilotlarni tanlashda xolislik talablariga rioya qilmaslik;
• shartnomaviy majburiyatlarning bajarilishini lozim darajada nazorat qilmaslik.

Xavf-xatarlarni aniqlash va baholash
Korrupsiyaviy xavf-xatarlarni aniqlashda Markaz faoliyatiga oid ichki hujjatlar, ish jarayonlari, xizmat vazifalari, shartnomalar, murojaatlar, tekshiruv va monitoring natijalari hamda boshqa tegishli ma’lumotlar o‘rganilishi mumkin.
Baholash jarayonida quyidagilar hisobga olinadi:
• xavf-xatarning yuzaga kelish ehtimoli;
• uning Markaz faoliyatiga ta’sir darajasi;
• xavf-xatarni keltirib chiqaruvchi sabab va shart-sharoitlar;
• mavjud nazorat mexanizmlarining samaradorligi;
• xavf-xatarni kamaytirish imkoniyatlari.

Xavf-xatarlarni kamaytirish choralari
Aniqlangan korrupsiyaviy xavf-xatarlarni kamaytirish maqsadida quyidagi choralar ko‘rilishi mumkin:
• ish jarayonlarini takomillashtirish;
• vazifalar va mas’uliyat doirasini aniq belgilash;
• qarorlar qabul qilish jarayonida ochiqlik va xolislikni ta’minlash;
• ichki nazorat va monitoringni kuchaytirish;
• xodimlarning huquqiy savodxonligini oshirish;
• korrupsiyaga qarshi profilaktik tadbirlarni amalga oshirish;
• aniqlangan kamchiliklarni bartaraf etish bo‘yicha tegishli choralar ko‘rish.

Kutiladigan natijalar
Korrupsiyaviy xavf-xatarlarni muntazam aniqlash va baholash Markaz faoliyatida qonuniylikni mustahkamlash, boshqaruv jarayonlarining samaradorligini oshirish, korrupsiyaga olib keluvchi omillarni kamaytirish hamda xodimlar faoliyatida mas’uliyat va hisobdorlikni kuchaytirishga xizmat qiladi."""

DOC2_RU = """ЦЕНТР ПЕРЕПОДГОТОВКИ И ПОВЫШЕНИЯ КВАЛИФИКАЦИИ ПЕДАГОГИЧЕСКИХ И СПЕЦИАЛЬНЫХ КАДРОВ ПО НАПРАВЛЕНИЯМ ХУДОЖЕСТВЕННОГО ОБРАЗОВАНИЯ ПРИ АКАДЕМИИ ХУДОЖЕСТВ УЗБЕКИСТАНА

ВЫЯВЛЕНИЕ И ОЦЕНКА КОРРУПЦИОННЫХ РИСКОВ

Общие сведения и цели оценки
Выявление и оценка коррупционных рисков направлены на своевременное обнаружение и устранение причин и условий, способных привести к коррупционным проявлениям в организационной, образовательной, финансово-хозяйственной и управленческой деятельности Центра.

Основные зоны потенциальных коррупционных рисков
1. Процесс приёма слушателей (нарушение критериев отбора, предоставление необоснованных преимуществ).
2. Организация учебного процесса (необъективность при оценке знаний и оформлении результатов обучения).
3. Кадровая работа (фаворитизм при найме, назначении и стимулировании сотрудников).
4. Финансово-хозяйственная деятельность (конфликт интересов при закупках, нецелевое использование ресурсов).
5. Договорные и партнёрские отношения (необоснованные преференции контрагентам, слабый контроль исполнения договоров).

Порядок оценки и меры по снижению рисков
При оценке учитываются вероятность возникновения риска, степень его влияния и эффективность внутреннего контроля. Для минимизации рисков совершенствуются рабочие регламенты, разграничиваются полномочия, обеспечиваются открытость решений, внутренний мониторинг и повышение правовой грамотности сотрудников."""

DOC2_EN = """CENTER FOR RETRAINING AND PROFESSIONAL DEVELOPMENT OF PEDAGOGICAL AND SPECIALIST PERSONNEL IN ART EDUCATION UNDER THE ACADEMY OF ARTS OF UZBEKISTAN

IDENTIFICATION AND ASSESSMENT OF CORRUPTION RISKS

Overview & Objectives
Corruption risk assessment is a key preventive mechanism aimed at identifying, evaluating, and mitigating factors and operational vulnerabilities across organizational, educational, financial, and administrative processes of the Center.

Key Risk Areas
1. Listener Admissions (deviation from admission criteria, undue preference, lack of transparency).
2. Educational Process Organization (biased grading, irregularities in formalizing academic outcomes).
3. Human Resources Management (nepotism or favoritism in hiring, promotion, and incentives).
4. Financial & Economic Operations (conflicts of interest in procurement, non-transparent pricing, misuse of assets).
5. Contracts & Partnerships (unfair contractor selection, insufficient oversight of contractual obligations).

Assessment Methodology & Mitigation Measures
Risks are evaluated based on likelihood, institutional impact, root causes, and control effectiveness. Mitigation includes clear delineation of duties, transparent decision-making, stronger internal monitoring, staff legal training, and corrective action plans."""


DOC3_UZ_RAW = """O‘ZBEKISTON BADIIY AKADEMIYASI HUZURIDAGI BADIIY TA’LIM YO‘NALISHLARIDA PEDAGOG VA MUTAXASSIS KADRLARNI QAYTA TAYYORLASH HAMDA ULARNING MALAKASINI OSHIRISH MARKAZI

MANFAATLAR TO‘QNASHUVINING OLDINI OLISH VA UNI BOSHQARISH

Umumiy ma’lumot
Manfaatlar to‘qnashuvi — shaxsning shaxsiy (bevosita yoki bilvosita) manfaatdorligi uning lavozim yoki xizmat majburiyatlarini lozim darajada bajarishiga ta’sir ko‘rsatayotgan yoxud ta’sir ko‘rsatishi mumkin bo‘lgan, shuningdek shaxsiy manfaatdorlik bilan fuqarolar, tashkilotlar, jamiyat yoki davlatning huquqlari va qonuniy manfaatlari o‘rtasida qarama-qarshilik yuzaga kelayotgan yoki yuzaga kelishi mumkin bo‘lgan vaziyatdir.
Shaxsiy manfaatdorlik xodimning o‘zi yoki unga aloqador shaxslar tomonidan muayyan qaror qabul qilinishi yoxud qaror qabul qilish jarayonida ishtirok etilishi natijasida olinishi mumkin bo‘lgan har qanday naf yoki afzallikni anglatadi. Bunday manfaatdorlik faqat moddiy daromad bilan cheklanmaydi, balki mulkiy, moliyaviy, xizmat, qarindoshlik va boshqa shaxsiy manfaatlarni ham qamrab olishi mumkin.
O‘zbekiston Badiiy akademiyasi huzuridagi Badiiy ta’lim yo‘nalishlarida pedagog va mutaxassis kadrlarni qayta tayyorlash hamda ularning malakasini oshirish markazida manfaatlar to‘qnashuvining oldini olish xizmat faoliyatida xolislik, adolat, shaffoflik va qonuniylikni ta’minlashning muhim shartidir.
Markaz xodimlari xizmat vazifalarini bajarishda shaxsiy manfaatlarini xizmat manfaatlaridan ustun qo‘ymasligi, o‘z vakolatlaridan shaxsiy yoki boshqa shaxslarning manfaatlarini ko‘zlab foydalanmasligi, shuningdek manfaatlar to‘qnashuvi yuzaga kelishi mumkin bo‘lgan holatlarni o‘z vaqtida aniqlashi va oshkor qilishi lozim.
Manfaatlar to‘qnashuvining oldini olish va uni tartibga solish O‘zbekiston Respublikasining “Manfaatlar to‘qnashuvi to‘g‘risida”gi Qonuni hamda korrupsiyaga qarshi kurashish sohasidagi boshqa qonunchilik hujjatlari talablariga muvofiq amalga oshiriladi.

Manfaatlar to‘qnashuvining turlari
Qonunchilikda manfaatlar to‘qnashuvi mavjud va ehtimoliy manfaatlar to‘qnashuvi shaklida namoyon bo‘ladi.

Ehtimoliy manfaatlar to‘qnashuvi
Xodimning shaxsiy manfaatdorligi kelgusida uning lavozim yoki xizmat majburiyatlarini lozim darajada bajarishiga ta’sir ko‘rsatishi mumkin bo‘lgan vaziyatdir. Bunda manfaatlar o‘rtasidagi qarama-qarshilik hali bevosita namoyon bo‘lmagan bo‘lsa-da, muayyan sharoitlar yuzaga kelganda xodimning xolis qaror qabul qilishiga ta’sir etish ehtimoli mavjud bo‘ladi.
Masalan, Markaz xodimining yaqin qarindoshi Markaz tomonidan tashkil etiladigan o‘quv kurslarida tinglovchi sifatida qatnashishi yoki xodimning qarindoshi Markaz bilan shartnomaviy munosabatlarga kirishishi mumkin bo‘lgan tashkilotda faoliyat yuritishi ehtimoliy manfaatlar to‘qnashuviga sabab bo‘lishi mumkin.

Mavjud manfaatlar to‘qnashuvi
Xodimning shaxsiy manfaatdorligi uning xizmat vazifalarini bajarishiga bevosita yoki bilvosita ta’sir ko‘rsatayotgan va shaxsiy manfaatlar bilan Markazning qonuniy manfaatlari o‘rtasida qarama-qarshilik yuzaga kelgan vaziyatdir.
Masalan, xodimning o‘ziga aloqador shaxsga nisbatan o‘qishga qabul qilish, baholash, rag‘batlantirish, ishga joylashtirish yoki shartnoma tuzish masalalarida qaror qabul qilishda ishtirok etishi mavjud manfaatlar to‘qnashuvini keltirib chiqarishi mumkin.
Har ikki holatda ham manfaatlar to‘qnashuvini yashirmaslik, tegishli ma’lumotlarni o‘z vaqtida oshkor qilish va qonunchilikda belgilangan tartibda uni tartibga solish muhim hisoblanadi.

Manfaatlar to‘qnashuviga sabab bo‘lishi mumkin bo‘lgan holatlar
Markaz faoliyatida manfaatlar to‘qnashuvi turli tashkiliy, ta’limiy, ma’muriy va moliyaviy jarayonlarda yuzaga kelishi mumkin. Jumladan:
• xodimning yaqin qarindoshi yoki o‘ziga aloqador shaxsiga nisbatan xizmat vakolatlari doirasida qaror qabul qilishi yoki qaror qabul qilish jarayonida ishtirok etishi;
• xodimning yaqin qarindoshi bevosita bo‘ysunuvida ishlashi yoki uning faoliyatini baholash, nazorat qilish va rag‘batlantirish vakolatiga ega bo‘lishi;
• xodimning o‘zi yoki unga aloqador shaxslar manfaatdor bo‘lgan tashkilot bilan shartnoma tuzish, xizmatlar xarid qilish yoki hamkorlik masalasini ko‘rib chiqishda ishtirok etishi;
• tinglovchilarni o‘qishga qabul qilish, ularning bilimini baholash, yakuniy nazorat natijalarini rasmiylashtirish yoki boshqa tashkiliy qarorlarni qabul qilishda shaxsiy manfaatdorlik mavjud bo‘lishi;
• ishga qabul qilish, lavozimga tayinlash, xizmat faoliyatini baholash, mukofotlash yoki rag‘batlantirish jarayonida qarindoshlik va boshqa shaxsiy aloqalarning ta’sir ko‘rsatishi;
• Markazning mol-mulki, moddiy resurslari yoki moliyaviy mablag‘laridan shaxsiy manfaatlar yo‘lida foydalanish;
• xizmat mavqeyidan foydalanib, o‘ziga yoki boshqa shaxslarga asossiz imtiyozlar yaratish;
• xizmat faoliyati davomida olingan, foydalanilishi cheklangan ma’lumotlardan shaxsiy manfaatlar yo‘lida foydalanish;
• xodimning xizmat vakolatlari doirasidagi masalalar bo‘yicha qaror qabul qilishda o‘zining yoki unga aloqador shaxslarning manfaatdorligini yashirishi.
Bunday vaziyatlarning mavjudligi har doim ham qonunbuzarlik sodir etilganligini anglatmaydi. Biroq ular manfaatlar to‘qnashuvini keltirib chiqarishi mumkinligi sababli tegishli tartibda oshkor etilishi va baholanishi lozim.

Manfaatlar to‘qnashuvining oldini olish
Manfaatlar to‘qnashuvining oldini olish xodimning xizmat faoliyatini amalga oshirish jarayonidayoq shaxsiy manfaatdorlik va xizmat majburiyatlari o‘rtasidagi ehtimoliy qarama-qarshiliklarni aniqlash hamda bartaraf etishga qaratilgan choralarni nazarda tutadi.
Ushbu maqsadda Markaz xodimlari:
• o‘z xizmat vazifalarini bajarishda Markazning, fuqarolarning va boshqa tashkilotlarning qonuniy manfaatlarini ustuvor qo‘yishi;
• xizmat vakolatlaridan shaxsiy yoki boshqa shaxslarning manfaatlarini ko‘zlab foydalanmasligi;
• shaxsiy manfaatlari xizmat vazifalariga ta’sir qilishi mumkin bo‘lgan holatlar haqida belgilangan tartibda xabar berishi;
• manfaatlar to‘qnashuvini yuzaga keltirishi mumkin bo‘lgan vaziyatlardan imkon qadar saqlanishi;
• yaqin qarindoshlari va o‘ziga aloqador shaxslar bilan bog‘liq masalalarda xolislik va qonuniylikni ta’minlashi;
• xizmat faoliyati davomida o‘ziga ma’lum bo‘lgan manfaatlar to‘qnashuvi holatlarini yashirmasligi;
• manfaatlar to‘qnashuviga oid ma’lumotlarni to‘liq, haqqoniy va o‘z vaqtida oshkor qilishi;
• xizmat faoliyatiga oid qarorlarni qabul qilishda shaxsiy manfaatdorlik ta’siriga yo‘l qo‘ymasligi lozim.
Shuningdek, manfaatlar to‘qnashuvining oldini olishda xodimlarning lavozim vazifalarini aniq belgilash, qarorlar qabul qilish jarayonlarida vakolatlarni to‘g‘ri taqsimlash, hujjatlarni belgilangan tartibda rasmiylashtirish va xizmat faoliyatining shaffofligini ta’minlash muhim ahamiyatga ega.

Manfaatlar to‘qnashuvini oshkor qilish
Manfaatlar to‘qnashuvi to‘g‘risidagi axborotni oshkor qilish xodim tomonidan mavjud manfaatlar to‘qnashuvi haqida xabarnoma hamda ehtimoliy manfaatlar to‘qnashuvi haqida deklaratsiya taqdim etish orqali amalga oshiriladi.
Xodim o‘zida mavjud yoki ehtimoliy manfaatlar to‘qnashuvi yuzaga kelganini aniqlagan taqdirda, bu haqda qonunchilikda belgilangan tartibda xabar berishi lozim. Bunda manfaatlar to‘qnashuvi bilan bog‘liq holatlarni yashirish yoki ularni o‘z vaqtida ma’lum qilmaslikka yo‘l qo‘yilmaydi.
Manfaatlar to‘qnashuvi to‘g‘risidagi ma’lumotlarni oshkor qilish quyidagi holatlarda amalga oshiriladi:
• ishga qabul qilish yoki lavozimga tayinlash jarayonida — xodimning shaxsiy manfaatlari uning kelgusidagi xizmat vazifalariga ta’sir qilishi mumkin bo‘lgan holatlar mavjud bo‘lsa;
• xizmat vazifalarini bajarish davomida — xodimning shaxsiy manfaatdorligi bilan xizmat majburiyatlari o‘rtasida mavjud manfaatlar to‘qnashuvi yuzaga kelganda;
• yangi holatlar aniqlanganda — xodimning shaxsiy yoki mulkiy manfaatlari, qarindoshlik va boshqa aloqalari xizmat faoliyatiga ta’sir ko‘rsatishi mumkin bo‘lsa;
• manfaatlar to‘qnashuvi mavjudligi yoki yuzaga kelishi mumkinligi haqida ma’lumot olinganda — tegishli holat qonunchilikda belgilangan tartibda oshkor qilinishi lozim.
Manfaatlar to‘qnashuvi haqidagi ma’lumotlarni oshkor qilishda xodim vaziyatning mazmunini, manfaatdorlik xususiyatini hamda uning xizmat vazifalariga qanday ta’sir ko‘rsatishi mumkinligini to‘liq va haqqoniy bayon etishi muhimdir.

Manfaatlar to‘qnashuvini aniqlash va ko‘rib chiqish
Manfaatlar to‘qnashuvini aniqlash faqat xodim tomonidan taqdim etilgan ma’lumotlar bilan cheklanmaydi. Qonunchilikda belgilangan vakolatlar doirasida manfaatlar to‘qnashuviga oid ma’lumotlar, murojaatlar, xabarnomalar, deklaratsiyalar va boshqa tegishli axborotlar ham o‘rganilishi mumkin.
Manfaatlar to‘qnashuvini ko‘rib chiqishda quyidagi jihatlarga e’tibor qaratiladi:
• xodimning shaxsiy manfaatdorligi mavjudligi yoki uning yuzaga kelish ehtimoli;
• xodimning lavozim va xizmat majburiyatlari doirasi;
• shaxsiy manfaatdorlikning xizmat vazifalarini bajarishga ta’sir ko‘rsatish darajasi;
• manfaatlar to‘qnashuvi Markazning yoki boshqa shaxslarning qonuniy manfaatlariga ta’sir ko‘rsatishi mumkinligi;
• mavjud vaziyatni bartaraf etish uchun zarur tashkiliy va huquqiy choralar.
Ko‘rib chiqish jarayonida xodimning tushuntirishlari va taqdim etgan ma’lumotlari o‘rganiladi, manfaatlar to‘qnashuvi holatining xususiyatidan kelib chiqib tegishli tartibga solish choralari belgilanadi.

Manfaatlar to‘qnashuvini bartaraf etish va tartibga solish choralari
Aniqlangan manfaatlar to‘qnashuvi holati uning xususiyati, xodimning vakolatlari va xizmat vazifalariga ta’siridan kelib chiqib, qonunchilik talablariga muvofiq tartibga solinadi.
Bunda quyidagi choralar qo‘llanilishi mumkin:
• xodimni manfaatlar to‘qnashuvi mavjud bo‘lgan masala yuzasidan qaror qabul qilish yoki uni ko‘rib chiqish jarayonidan chetlashtirish;
• tegishli masalani xolis va manfaatdor bo‘lmagan boshqa vakolatli xodim tomonidan ko‘rib chiqilishini ta’minlash;
• xodimning tegishli vazifalarni bajarish doirasini qayta ko‘rib chiqish;
• manfaatlar to‘qnashuviga sabab bo‘layotgan ma’lumotlardan foydalanishni qonunchilikka muvofiq cheklash;
• xodimning xizmat vazifalarini yoki bo‘ysunuv munosabatlarini qonunchilikda belgilangan tartibda o‘zgartirish;
• manfaatlar to‘qnashuvini keltirib chiqarayotgan shaxsiy manfaatdorlikni bartaraf etish bo‘yicha tegishli choralarni ko‘rish;
• qonunchilikda nazarda tutilgan boshqa tashkiliy va huquqiy choralarni qo‘llash.
Manfaatlar to‘qnashuvini tartibga solishdan asosiy maqsad xodimning shaxsiy manfaatdorligi xizmat vazifalarini xolis bajarishiga ta’sir ko‘rsatishining oldini olish, Markaz faoliyatida qonuniylikni ta’minlash va tegishli qarorlarning adolatli qabul qilinishiga erishishdan iborat.

Axborotning maxfiyligi
Manfaatlar to‘qnashuvi bilan bog‘liq ma’lumotlarni yig‘ish, saqlash, ko‘rib chiqish va ulardan foydalanish jarayonida maxfiylikni ta’minlash muhim ahamiyatga ega.
Manfaatlar to‘qnashuvini tartibga solish jarayonida xodimlarga yoki ular bilan aloqador shaxslarga tegishli bo‘lgan shaxsga doir ma’lumotlar va boshqa cheklangan axborotlarning oshkor etilishiga yo‘l qo‘yilmaydi. Bunday ma’lumotlardan faqat qonunchilikda belgilangan vakolatlar doirasida foydalanilishi lozim.
Manfaatlar to‘qnashuviga oid hujjatlarni ko‘rib chiqish va saqlashda shaxsga doir ma’lumotlarni himoya qilish, axborot xavfsizligi hamda maxfiylik talablariga rioya etilishi zarur.

Xodimlarning huquq va majburiyatlari
Manfaatlar to‘qnashuvi bilan bog‘liq munosabatlarda Markaz xodimlari qonunchilikda belgilangan huquq va majburiyatlarga ega.
Xodimlar manfaatlar to‘qnashuvi yuzasidan o‘zlariga ma’lum bo‘lgan holatlar haqida axborot taqdim etishi, tegishli vaziyatni xolis ko‘rib chiqish uchun zarur ma’lumotlarni berishi va belgilangan tartibda ko‘rilayotgan choralarga rioya qilishi lozim.
Shu bilan birga, xodimlar o‘zlariga nisbatan manfaatlar to‘qnashuvi mavjudligi haqidagi ma’lumotlar ko‘rib chiqilayotganda tegishli tushuntirishlar berish, o‘z huquq va qonuniy manfaatlarini qonunchilikda belgilangan tartibda himoya qilish huquqiga ega.
Manfaatlar to‘qnashuvi to‘g‘risidagi ma’lumotlarni taqdim etgan xodimga nisbatan faqat ushbu holatni oshkor qilganligi sababli noqonuniy bosim yoki ta’qib o‘tkazilishiga yo‘l qo‘yilmasligi kerak.

Qonunchilik talablarini buzganlik uchun javobgarlik
Manfaatlar to‘qnashuvi to‘g‘risidagi qonunchilik talablariga rioya etish Markaz xodimlarining xizmat majburiyatlaridan biri hisoblanadi.
Manfaatlar to‘qnashuvi mavjudligi haqida xabar bermaslik, manfaatlar to‘qnashuvini tartibga solish choralarini ko‘rmaslik yoki qonunchilikda belgilangan boshqa talablarni buzish tegishli javobgarlikka sabab bo‘lishi mumkin.
O‘zbekiston Respublikasining “Manfaatlar to‘qnashuvi to‘g‘risida”gi Qonunida manfaatlar to‘qnashuvi to‘g‘risidagi qonunchilikni buzganlik uchun javobgarlik nazarda tutilgan. Shu bilan birga, manfaatlar to‘qnashuviga yo‘l qo‘yilgan holda qabul qilingan qaror yoki tuzilgan bitim qonunchilikda belgilangan tartibda haqiqiy emas deb topilishi, buning natijasida yetkazilgan zarar esa aybdor shaxslardan undirilishi mumkin.
Markaz xodimlari manfaatlar to‘qnashuviga oid ma’lumotlarni o‘z vaqtida va to‘liq oshkor qilish, xizmat vazifalarini xolis bajarish hamda shaxsiy manfaatdorlik sababli Markazning qonuniy manfaatlariga zarar yetkazishi mumkin bo‘lgan harakatlarga yo‘l qo‘ymaslik uchun mas’ul hisoblanadi.
Manfaatlar to‘qnashuvining oldini olish Markazda sog‘lom ish muhitini shakllantirish, boshqaruv qarorlarining xolisligini ta’minlash, korrupsiyaviy xavf-xatarlarni kamaytirish hamda xodimlar, tinglovchilar va hamkor tashkilotlar bilan munosabatlarda ishonch va shaffoflikni mustahkamlashga xizmat qiladi.

Normativ-huquqiy asos
• O‘zbekiston Respublikasining 2024-yil 5-iyundagi O‘RQ-931-son “Manfaatlar to‘qnashuvi to‘g‘risida”gi Qonuni.
• O‘zbekiston Respublikasining 2017-yil 3-yanvardagi O‘RQ-419-son “Korrupsiyaga qarshi kurashish to‘g‘risida”gi Qonuni.
• O‘zbekiston Respublikasining 2019-yil 2-iyuldagi O‘RQ-547-son “Shaxsga doir ma’lumotlar to‘g‘risida”gi Qonuni."""

DOC3_RU = """ЦЕНТР ПЕРЕПОДГОТОВКИ И ПОВЫШЕНИЯ КВАЛИФИКАЦИИ ПЕДАГОГИЧЕСКИХ И СПЕЦИАЛЬНЫХ КАДРОВ ПО НАПРАВЛЕНИЯМ ХУДОЖЕСТВЕННОГО ОБРАЗОВАНИЯ ПРИ АКАДЕМИИ ХУДОЖЕСТВ УЗБЕКИСТАНА

ПРЕДОТВРАЩЕНИЕ И УРЕГУЛИРОВАНИЕ КОНФЛИКТА ИНТЕРЕСОВ

Общие положения
Конфликт интересов — ситуация, при которой личная (прямая или косвенная) заинтересованность сотрудника влияет или может повлиять на надлежащее исполнение им должностных обязанностей. Регулируется Законами Республики Узбекистан «О конфликте интересов» (ЗРУ-931 от 05.06.2024), «О противодействии коррупции» (ЗРУ-419) и «О персональных данных» (ЗРУ-547).

Виды конфликта интересов
• Потенциальный конфликт интересов — личная заинтересованность может в будущем повлиять на объективность решений (например, участие близкого родственника в учебных курсах Центра или работа в организации-контрагенте).
• Реальный конфликт интересов — личная заинтересованность непосредственно влияет на служебные решения (приём на обучение, оценивание, стимулирование, найм или заключение договора со связанным лицом).

Раскрытие и урегулирование конфликта интересов
Раскрытие осуществляется путём подачи уведомления о реальном конфликте интересов и декларации о потенциальном конфликте интересов при приёме на работу, исполнении обязанностей и возникновении новых обстоятельств.
Меры урегулирования включают отстранение сотрудника от принятия решения по соответствующему вопросу, передачу рассмотрения независимому должностному лицу, пересмотр круга обязанностей или подчинённости при строгом соблюдении конфиденциальности персональных данных.

Гарантии и ответственность
Недопустимо давление или преследование сотрудника за добросовестное раскрытие информации о конфликте интересов. Сокрытие конфликта интересов влечёт установленную законом ответственность, а решения и сделки, принятые в условиях конфликта интересов, могут быть признаны недействительными."""

DOC3_EN = """CENTER FOR RETRAINING AND PROFESSIONAL DEVELOPMENT OF PEDAGOGICAL AND SPECIALIST PERSONNEL IN ART EDUCATION UNDER THE ACADEMY OF ARTS OF UZBEKISTAN

PREVENTION AND MANAGEMENT OF CONFLICTS OF INTEREST

General Provisions
A conflict of interest arises when an employee's direct or indirect personal interest affects or may affect the impartial performance of official duties. Governed by the Laws of the Republic of Uzbekistan 'On Conflict of Interest' (O‘RQ-931 of June 5, 2024), 'On Combating Corruption' (O‘RQ-419), and 'On Personal Data' (O‘RQ-547).

Types of Conflict of Interest
• Potential Conflict of Interest — personal or family ties that could influence future official decisions (e.g., a close relative enrolling as a course listener or working for a prospective contractor).
• Actual Conflict of Interest — direct contradiction between personal interest and institutional duty (participating in admissions, grading, hiring, rewarding, or contracting decisions involving a related party).

Disclosure, Review & Resolution Measures
Employees must promptly submit a formal notification of an actual conflict of interest or a declaration of a potential conflict of interest upon hiring or whenever new circumstances arise.
Resolution measures include recusal from decision-making, reassignment of the matter to an impartial official, adjustment of duties or reporting lines, and strict protection of personal data confidentiality.

Rights, Whistleblower Protection & Liability
Employees disclosing a conflict of interest in good faith are protected from retaliation. Failure to disclose or manage a conflict of interest carries legal liability, and decisions or contracts concluded under a conflict of interest may be invalidated under the law."""


def replace_anticorruption_docs(apps, schema_editor):
    AntiCorruptionDocument = apps.get_model('core', 'AntiCorruptionDocument')
    AntiCorruptionContent = apps.get_model('core', 'AntiCorruptionContent')

    # Remove all old placeholder/generic documents
    AntiCorruptionDocument.objects.all().delete()

    today = date(2026, 12, 10)

    docs = [
        {
            'order': 1,
            'category': 'internal',
            'document_number': to_new_uzbek_alphabet("Markaz asosiy hujjati № 1"),
            'date': today,
            'title': to_new_uzbek_alphabet("Korrupsiyaga qarshi kurashish chora-tadbirlari"),
            'title_ru': "Меры по противодействию коррупции",
            'title_en': "Anti-Corruption Measures",
            'description': to_new_uzbek_alphabet(
                "Markazda korrupsiyaning oldini olish, asosiy tamoyillar, ta’lim jarayonida qonuniylik va shaffoflikni ta’minlash, xodimlarning mas’uliyati hamda korrupsiyaga qarshi kurashish madaniyatini shakllantirish chora-tadbirlari."
            ),
            'description_ru': "Меры по предупреждению коррупции в Центре, основные принципы, обеспечение прозрачности учебного процесса и ответственность сотрудников.",
            'description_en': "Institutional anti-corruption measures, core principles, academic transparency, staff responsibilities, and legal foundations of the Center.",
            'content': to_new_uzbek_alphabet(DOC1_UZ_RAW),
            'content_ru': DOC1_RU,
            'content_en': DOC1_EN,
            'is_active': True,
        },
        {
            'order': 2,
            'category': 'internal',
            'document_number': to_new_uzbek_alphabet("Markaz asosiy hujjati № 2"),
            'date': today,
            'title': to_new_uzbek_alphabet("Korrupsiyaviy xavf-xatarlarni aniqlash va baholash"),
            'title_ru': "Выявление и оценка коррупционных рисков",
            'title_en': "Identification and Assessment of Corruption Risks",
            'description': to_new_uzbek_alphabet(
                "Tinglovchilarni qabul qilish, ta’lim jarayonini tashkil etish, kadrlar bilan ishlash, moliyaviy-xo‘jalik faoliyati va shartnomaviy munosabatlarda korrupsiyaviy xavf-xatarlarni aniqlash, baholash hamda kamaytirish tartibi."
            ),
            'description_ru': "Порядок выявления, оценки и минимизации коррупционных рисков при приёме слушателей, организации обучения, кадровой и финансово-хозяйственной деятельности.",
            'description_en': "Framework for identifying, evaluating, and mitigating corruption risks across admissions, academic instruction, HR, finance, and contracts.",
            'content': to_new_uzbek_alphabet(DOC2_UZ_RAW),
            'content_ru': DOC2_RU,
            'content_en': DOC2_EN,
            'is_active': True,
        },
        {
            'order': 3,
            'category': 'internal',
            'document_number': to_new_uzbek_alphabet("Markaz asosiy hujjati № 3"),
            'date': today,
            'title': to_new_uzbek_alphabet("Manfaatlar to‘qnashuvining oldini olish va uni boshqarish"),
            'title_ru': "Предотвращение и урегулирование конфликта интересов",
            'title_en': "Prevention and Management of Conflicts of Interest",
            'description': to_new_uzbek_alphabet(
                "Markaz faoliyatida ehtimoliy va mavjud manfaatlar to‘qnashuvini aniqlash, oshkor qilish, ko‘rib chiqish, tartibga solish choralari, axborot maxfiyligi hamda xodimlarning huquq va majburiyatlari."
            ),
            'description_ru': "Порядок выявления, декларирования и урегулирования потенциального и реального конфликта интересов, защита конфиденциальности и ответственность сотрудников.",
            'description_en': "Procedures for preventing, disclosing, reviewing, and resolving potential and actual conflicts of interest, confidentiality safeguards, and staff obligations.",
            'content': to_new_uzbek_alphabet(DOC3_UZ_RAW),
            'content_ru': DOC3_RU,
            'content_en': DOC3_EN,
            'is_active': True,
        },
    ]

    for d in docs:
        AntiCorruptionDocument.objects.create(**d)

    # Also align AntiCorruptionContent overview summary with the Center's 3 official documents
    content_obj = AntiCorruptionContent.objects.first()
    if content_obj:
        content_obj.intro_text = to_new_uzbek_alphabet(
            "O‘zbekiston Badiiy akademiyasi huzuridagi Badiiy ta’lim yo‘nalishlarida pedagog va mutaxassis kadrlarni qayta tayyorlash hamda ularning malakasini oshirish markazida korrupsiyaning oldini olish, xizmat faoliyatida qonuniylik, halollik, xolislik va shaffoflik tamoyillariga rioya etish ustuvor vazifalardan biri hisoblanadi. Markazda korrupsiyaga qarshi kurashish ishlari “Korrupsiyaga qarshi kurashish to‘g‘risida”gi (O‘RQ-419), “Manfaatlar to‘qnashuvi to‘g‘risida”gi (O‘RQ-931), “Ta’lim to‘g‘risida”gi (O‘RQ-637) va “Davlat xaridlari to‘g‘risida”gi (O‘RQ-684) Qonunlar hamda Markazning ichki me’yoriy hujjatlari asosida amalga oshiriladi."
        )
        content_obj.policy_goals = to_new_uzbek_alphabet(
            "• Tinglovchilarni o‘qishga qabul qilish, ta’lim jarayonini tashkil etish va bilimlarni baholashda qonuniylik, xolislik hamda shaffoflikni ta’minlash;\n"
            "• Tashkiliy, ta’limiy, kadrlar, davlat xaridlari va moliyaviy-xo‘jalik jarayonlarida korrupsiyaviy xavf-xatarlarni barvaqt aniqlash, baholash va kamaytirish;\n"
            "• Mavjud va ehtimoliy manfaatlar to‘qnashuvining oldini olish, o‘z vaqtida oshkor etish va qonunchilikda belgilangan tartibda boshqarish;\n"
            "• Xodimlarning huquqiy savodxonligi, halolligi, kasbiy mas’uliyati va korrupsiyaga nisbatan murosasiz madaniyatini shakllantirish."
        )
        content_obj.hotline_phone = '+998 77 363 38 36'
        content_obj.officer_phone = '+998 77 363 38 36'
        content_obj.email = 'uzbahuzuridagimarkaz@gmail.com'
        content_obj.telegram_bot = 'https://t.me/uzbamalakamakebot'
        content_obj.save()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0039_convert_uzbek_to_new_alphabet'),
    ]

    operations = [
        migrations.RunPython(replace_anticorruption_docs, migrations.RunPython.noop),
    ]
