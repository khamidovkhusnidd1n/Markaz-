import { TrainingPlanItem } from '../types';

export interface TrainingPlanScheduleTrainee {
  id: string;
  fullName: string;
  regionKey: string;
  regionUz: string;
  workplace: string;
  directionKey: string;
  courseNameUz: string;
  attendanceStatus?: 'planned' | 'completed' | 'moved' | 'excused_absent' | 'unexcused_absent' | string;
  statusLabel?: string;
  movedToYear?: number | null;
  movedToMonth?: string;
  certificateNumber?: string;
  statusNote?: string;
  isMovedOut?: boolean;
  isMovedIn?: boolean;
  movedFromYear?: number | null;
  movedFromMonth?: string;
}

export interface TrainingPlanScheduleMonth {
  key: string;
  labelUz: string;
  trainees: TrainingPlanScheduleTrainee[];
}

export interface TrainingPlanScheduleYear {
  year: string;
  totalCount: number;
  months: TrainingPlanScheduleMonth[];
}

export const TRAINING_PLAN_SCHEDULE: TrainingPlanScheduleYear[] = [
  {
    "year": "2027",
    "totalCount": 398,
    "months": [
      {
        "key": "yanvar",
        "labelUz": "Yanvar",
        "trainees": [
          {
            "id": "2027-yanvar-001",
            "fullName": "Boltaboyev Şavkatbek",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-002",
            "fullName": "Bozorova Nargis Abduğaniyevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-003",
            "fullName": "Umurzakov Elyor Muxamadaliyeviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-004",
            "fullName": "Idiboev Oybek Jumanazaroviç",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-005",
            "fullName": "Pirmambetov Bayrambay Allanazaroviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Jollibay Izentayev nomidagi Qoraqalpoğiston Respublikasi ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-006",
            "fullName": "Axmetzyanov Nadir Faritoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-007",
            "fullName": "Qurbonov Doston Rustam öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-008",
            "fullName": "Islamov Baxrom Tuyçiyeviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-009",
            "fullName": "Kuvondikova Nodira Eşpulatovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-010",
            "fullName": "Bekçanova Nargiza Kurbanbayevna",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-011",
            "fullName": "Xusanov Qodir Nosirdjanoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-012",
            "fullName": "Ibrohimjonov Nodirjon Botir öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-013",
            "fullName": "Ismatova Nilufar Başmanovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-014",
            "fullName": "Alayarov Kaxramon Baxramkuiloviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-015",
            "fullName": "Kunnazarova Nabira Baxtibay qizi",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 22-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-016",
            "fullName": "Jiyemuratov Sadubay Jusipoviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-017",
            "fullName": "Kuttimuratova Nabat Joldasbekovna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-018",
            "fullName": "Erimbetova Şarofat Yusupbayevna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-019",
            "fullName": "Dauletbayev Pölat Abatoviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-020",
            "fullName": "Abdullayeva Gulbaxor Ravşanbek qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-021",
            "fullName": "Isoqov Zokir Ataquloviç",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-022",
            "fullName": "Asadova Dilorom Şaripovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-023",
            "fullName": "Jabborov Jömardbek Xamroqul öğli",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-024",
            "fullName": "Usmonova Komila Muxtorovna",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 8-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-025",
            "fullName": "Tuxtasinov Umidjon Maxmudoviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-026",
            "fullName": "Zokirov Farrux Şokirjon öğli",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 3-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-027",
            "fullName": "Öktamova Muqaddas Xurşiddin qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 24-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-028",
            "fullName": "Mixliyeva Mahliyo Qahramon qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy 11-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-029",
            "fullName": "Zokirova Gulnoza Şuhratovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-030",
            "fullName": "Safarov Sardor Jumanazar öğli",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Termiz ixtisoslaştirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-031",
            "fullName": "Kayumova Dildora Xaitvayevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-032",
            "fullName": "Nazirkulova Maxfirat Vaxobovna",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Qöqon ixtisoslaştirilgan san'at maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-033",
            "fullName": "Badalova Ziyoda Muxamadjanovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-034",
            "fullName": "Sattorova Muqaddas Baxrom qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-035",
            "fullName": "Nuriddinova Asal Uluğbek qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-036",
            "fullName": "Yunusaliyeva Zarina Şeraliyevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 8-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-037",
            "fullName": "Xayitova G.T.",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 20-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-038",
            "fullName": "Sodiqova Şoxistaxon Toxirjon qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 8-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-039",
            "fullName": "Dalimova Maxbuba Abduğofur qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 13-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-040",
            "fullName": "Asrayeva Feruza Murodovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-041",
            "fullName": "Bozorova Zuxra Muxammadievna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-042",
            "fullName": "Çoriyeva Kamola Şokirovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-043",
            "fullName": "Muhammadieva Madina Şuhrat qizi",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-044",
            "fullName": "Samandarova Şaxlo Şokirovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-045",
            "fullName": "Eşmurodova Lutfiya Xusenovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 7-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-046",
            "fullName": "Rustamova Gulhayo Napas qizi",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 23-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-047",
            "fullName": "Niyazova Venera Uzakovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 23-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-048",
            "fullName": "Toirova Zebo Rajabovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 7-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-049",
            "fullName": "Vafoyeva Umriya Rözimurotovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "15-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-050",
            "fullName": "Hazratqulova Anora Töraboy qizi",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 14-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-051",
            "fullName": "Qöqonova Feruza Baxromjon qizi",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan 10-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-052",
            "fullName": "Amanova Zulfiya Olimjonovna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 3-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-053",
            "fullName": "Taşbulova Gulşoda Norqözievna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo 10-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-054",
            "fullName": "Egamnazarova Kamola Umarali qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 19-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-yanvar-055",
            "fullName": "Ğaniyeva Gulina Omon qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadaryo 16-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          }
        ]
      },
      {
        "key": "fevral",
        "labelUz": "Fevral",
        "trainees": [
          {
            "id": "2027-fevral-001",
            "fullName": "Oripov Baxtiyor",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-002",
            "fullName": "Kulmanov Erik Nesipbekoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-003",
            "fullName": "Toşboyeva Maxbuba Abdujaborovna",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-004",
            "fullName": "Sattarov Uluğbek Islomoviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-005",
            "fullName": "Satniyazov Anvar Ismayl uli",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Jollibay Izentayev nomidagi Qoraqalpoğiston Respublikasi ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-006",
            "fullName": "Raxmonov Şoxruz Kamol öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-007",
            "fullName": "Izzatullayev Jovid Abduxoşimoviç",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-008",
            "fullName": "Madaminov Azamat Irkinoviç",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-009",
            "fullName": "Raximova Yakutjon Pulatovna",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-010",
            "fullName": "Qarşiyev Behzod Eşmamat öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-011",
            "fullName": "Abduraxmonova Muhayyo Nişonboyevna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-012",
            "fullName": "Beknazarov Yokub Sadullo öğli",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-013",
            "fullName": "Jumayeva Nargiza Istamovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 10-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-014",
            "fullName": "Şayaxova Svetlana Raşidovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 20-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-015",
            "fullName": "Genjebekov Raşid Şaribaeviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-016",
            "fullName": "Xaytbayeva Şaxida Rustamovna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 6-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-017",
            "fullName": "Razzakova Nargiza Ulugbekovna",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-018",
            "fullName": "Abdurazakova Moxigul Axmadjon qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 3-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-019",
            "fullName": "Mirzaeva O",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 4-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-020",
            "fullName": "Tuxtaşeva Guzal Boxodirovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-021",
            "fullName": "Mumindjanova Kamola Batirovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 6-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-022",
            "fullName": "Işonqulova Lola Maxmudovna",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 2-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-023",
            "fullName": "Ergaşev Madaminjon Azimoviç",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 8-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-024",
            "fullName": "Bekbötayev Nuriddin Faxriddin öğli",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo 10-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-025",
            "fullName": "Zaxidov Avkat Xaldaraliyeviç",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 7-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-026",
            "fullName": "Oçildiyeva Risolat Qahramon qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Termiz ixtisoslaştirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-027",
            "fullName": "Kurbanazarov Quvondiq Beknazar Öğli",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-028",
            "fullName": "Xudoyberdiyev Şodiyor Xibimtoş Öğli",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-029",
            "fullName": "Pirmatov Mustafo Toxiroviç",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-030",
            "fullName": "Jafarov Jamşid Bahodir öğli",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-031",
            "fullName": "Fayzullayev Hikmatulla Raşidoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-032",
            "fullName": "Usarov Bahtiyor Amanoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-033",
            "fullName": "Raximova Mohidil Furkatovna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-034",
            "fullName": "Möminov Sarvar Umidjon öğli",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-035",
            "fullName": "Akramov Mirzomazhar Obidoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 5-sonli BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-036",
            "fullName": "Sobirova Zuhrahon Ihtiyorjon qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-037",
            "fullName": "Toşpölatov Saloxiddin Baxranoviç",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-038",
            "fullName": "Usmonova Nargiza Töymurod qizi",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 10-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-039",
            "fullName": "Toşkonboyeva Madinaxon Dilşodjon qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-040",
            "fullName": "Ibroximova Roxilaxon Abdumalik qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-041",
            "fullName": "Rustamova Dilafruzxon Xusanjon qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-042",
            "fullName": "Sadriddinova Gulruxsora Rustamovna",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-043",
            "fullName": "Umbarov Çorşanbi Bobomuratoviç",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 17-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-044",
            "fullName": "Xolmatova Saodat Normamatovna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 14-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-045",
            "fullName": "Boyirova Noila Şavkatjon qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 9-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-046",
            "fullName": "Anarbayeva Nilufar Ziyodullayevna",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 20-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-047",
            "fullName": "Ilxomov Ibroxim Baxromoviç",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 33-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-048",
            "fullName": "Umurova Sohiba",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadaryo 25-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-049",
            "fullName": "Xalilova Zuxra Ğulom qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-050",
            "fullName": "Qarşiyev Ganişer Eşmamatoviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-051",
            "fullName": "Sobirov Şuxrat Töxtayeviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-fevral-052",
            "fullName": "Tojiboyev Ergaşali Allanboyeviç",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Qöqon ixtisoslaştirilgan san'at maktabi",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          },
          {
            "id": "2027-fevral-053",
            "fullName": "Axmedova Kamola Daniyarovna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          },
          {
            "id": "2027-fevral-054",
            "fullName": "Toşnazarov Öktam Fayziyeviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 2-son BMSM",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          },
          {
            "id": "2027-fevral-055",
            "fullName": "Kuttimuratov Serik Januzak uli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 4-son BMSM",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          },
          {
            "id": "2027-fevral-056",
            "fullName": "Rasulov Jamoliddin Baxodiroviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 21-son BMSM",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          },
          {
            "id": "2027-fevral-057",
            "fullName": "Abdumutallibov Şoxrux Kamoliddin öğli",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 7-son BMSM",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          },
          {
            "id": "2027-fevral-058",
            "fullName": "Abdiyev Axmad Raxmatullayeviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadaryo 6-son BMSM",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          },
          {
            "id": "2027-fevral-059",
            "fullName": "Begamov Orifali Davronoviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "sculpture",
            "courseNameUz": "Haykaltaroşlik (turlari böyiça)"
          }
        ]
      },
      {
        "key": "mart",
        "labelUz": "Mart",
        "trainees": [
          {
            "id": "2027-mart-001",
            "fullName": "Jörayev Şavkatjon Usaroviç",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-002",
            "fullName": "Mazitov Vladimir Sayaxoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-003",
            "fullName": "Olimova Mavluda Fatitilloyevna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-004",
            "fullName": "Mirzamaxmudova Gulçiroy Qodirjonovna",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-005",
            "fullName": "Kambarov Komil Adiloviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-006",
            "fullName": "Norqöziyev Nurullo Nuraliyeviç",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-007",
            "fullName": "Sayimova Mahliyo Şahriddinovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadadaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-008",
            "fullName": "Maşaripov Aybek Kurbanbaeviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Jollibay Izentayev nomidagi Qoraqalpoğiston Respublikasi ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-009",
            "fullName": "Şodiyeva Azizahon Botir qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-010",
            "fullName": "Suvankulova Maftuna Olimjonovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-011",
            "fullName": "Jahongirova Dilafröz Faxriddinovna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-012",
            "fullName": "Taganov Hurmat Ravşonbekoviç",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-013",
            "fullName": "Iskandarov Farrux Salohiddinoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-014",
            "fullName": "Normatov Ğanişer Xaydaraliyeviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-015",
            "fullName": "Nazarova Dilbar Gabdulgaziyevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-016",
            "fullName": "Mambetova Diana Djumabek qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 11-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-017",
            "fullName": "Jalğasbayeva Tursinay Kalibay qizi",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-018",
            "fullName": "Yeşimbetova Manzura Abdullayevna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 10-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-019",
            "fullName": "Ollayorova Nazokat Sotimoy qizi",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm 7-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-020",
            "fullName": "Xaydarova Diyora Şeraliyevna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-021",
            "fullName": "Xujamurodöva Zoxida Nematillayeva",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 26-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-022",
            "fullName": "Saidova Zarina Umidjonovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 7-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-023",
            "fullName": "Abdusamatova Maftuna Xidir qizi",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 11-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-024",
            "fullName": "Yusupova Niginabonu Xurşidjon qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 7-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-025",
            "fullName": "Pölatov Sur'atjon Abdixamidoviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan 3-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-026",
            "fullName": "Jöraqulova Dildora Xusan qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-027",
            "fullName": "Tursunov Mannon Utkiroviç",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 15-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-028",
            "fullName": "Saidova Feruza",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-029",
            "fullName": "Qurolova Sarvinoz Muxammatqul qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-mart-030",
            "fullName": "Sayfiyeva Gulhayo Husenjon qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          }
        ]
      },
      {
        "key": "aprel",
        "labelUz": "Aprel",
        "trainees": [
          {
            "id": "2027-aprel-001",
            "fullName": "Abdulvorisova Xilola Abdurafiqjon qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-002",
            "fullName": "Turğunova Nozimaxon Xatamboy qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-003",
            "fullName": "Maxsumov Jamşidbek Otabek öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-004",
            "fullName": "Ubaydullayeva Muattarbonu Djamşidovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-005",
            "fullName": "Umarov Ixvoljon Murotjonoviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-006",
            "fullName": "Abduraxmanov Sobirjon Foziljon öğli",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-007",
            "fullName": "Jörayev Ma'sud Tojiyeviç",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-008",
            "fullName": "Orazbaeva Zamira Azat qizi",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Jollibay Izentayev nomidagi Qoraqalpoğiston Respublikasi ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-009",
            "fullName": "Döstmuxammedov Boburbek Şavkat öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-010",
            "fullName": "Nazarova Zilola Ergaşboy qizi",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-011",
            "fullName": "Mamaşayeva Nozigul Xuşboqovna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-012",
            "fullName": "Vapayev Xuşnudbek Rustamoviç",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-013",
            "fullName": "Kabilov Tursunboy Anvarjonoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-014",
            "fullName": "Abdunazarov Mirzonazar Soxibnazaroviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-015",
            "fullName": "Çudova Anastasiya-Lurdes Eduardovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-016",
            "fullName": "Rustamov Azizbek Rustamjon öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-017",
            "fullName": "Arepov Rasul Duzelbay Oğli",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 10-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-018",
            "fullName": "Arziyeva Noila Abdivaitovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 26-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-019",
            "fullName": "Namozova Mehrinoz Ğayrat qizi",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 8-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-020",
            "fullName": "Jonişev Şahbozjon",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 18-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-021",
            "fullName": "Xotamova Şoxsanam Murotjon qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 7-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-022",
            "fullName": "Avazov Ubaydullo Turğunoviç",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 2-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-023",
            "fullName": "Isroilova Nozila Orifjon qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 3-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-024",
            "fullName": "Mirzaxmedov Davronbek Abdulxakimoviç",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 16-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-025",
            "fullName": "Avazboyeva Dilsora Şavkatjon qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadaryo 3-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-026",
            "fullName": "Karimova Aziza Asqar qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-027",
            "fullName": "Quziboyeva Rayxon Abdumuminovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-028",
            "fullName": "Raxmonova Kumuş Quldoşevna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-029",
            "fullName": "Qöldoşeva Nafisa Xoldjigitovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-aprel-030",
            "fullName": "Kuziyeva Malika Tursunaliyevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-031",
            "fullName": "Isamova Kumuşoy Izzatulla qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadadaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-032",
            "fullName": "Embergenova Umida Şaribaevna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Jollibay Izentayev nomidagi Qoraqalpoğiston Respublikasi ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-033",
            "fullName": "Ğafurova Madinabonu Bekmurot qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-034",
            "fullName": "Toşmurodova Sevara Nodir qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-035",
            "fullName": "Mansurova Ozoda Farxodjon qizi",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-036",
            "fullName": "Ibodova Xulkar Anvarovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 14-sonli BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-037",
            "fullName": "Yuldaşeva Gulçexra Akrmjonovna",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 6-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-038",
            "fullName": "Imomjonova Mayramxon Tolonboyevna",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 8-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-039",
            "fullName": "Xudoyberdieva Nargiza Abdulxoşimovna",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-040",
            "fullName": "Arabboyeva Feruzaxon Öktamovna",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 26-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-041",
            "fullName": "Omonova Qunduz Latipovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-042",
            "fullName": "Ravşanova Xanifa Baxtiyorovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-043",
            "fullName": "Tohirova Nasiba Baxtiyorovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-044",
            "fullName": "Safarova Gulruh Yuldoşovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 7-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-045",
            "fullName": "Ergaşova Ma'mura Utkirovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 7-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-046",
            "fullName": "Djurayeva Farida Napasovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 23-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-047",
            "fullName": "Teşayeva Aziza Azimovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 11-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-048",
            "fullName": "Ataxonova Hadiyaxon Muxtorovna",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 30-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-049",
            "fullName": "Yakubbayeva Dilafruz Maxmudjanovna",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan 13-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-050",
            "fullName": "Eşmuradova Munavara Nişanova",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo 10-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-051",
            "fullName": "Xojimuratova Dilafruz Xakimbayevna",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 16-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-052",
            "fullName": "Maxkamova Kamola Muxsinovna",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 32-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-053",
            "fullName": "Jöraeva Mohira Ravşanovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-aprel-054",
            "fullName": "Xurşidova Ruxsora Jamşid qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          }
        ]
      },
      {
        "key": "may",
        "labelUz": "May",
        "trainees": [
          {
            "id": "2027-may-001",
            "fullName": "Mirzabaxramov Izzatillo Akramjon öğli",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-002",
            "fullName": "Abdumöminova Saidaxon Ibroxim qizi",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-003",
            "fullName": "Qöçaqrov Azamat Şuxratjanoviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-004",
            "fullName": "Safarova Hilola Komil qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-005",
            "fullName": "Musayeva Surayyo Narimanovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 15-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-006",
            "fullName": "Dosanova Rixsixon Şuxrat qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 15-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-007",
            "fullName": "Niyozxöjayeva Oltinqiz Talgat qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-008",
            "fullName": "Jörayeva Dilovarxon Yaşarjon qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-009",
            "fullName": "Mamadiyev Javohir Abdunavi öğli",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadadaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-010",
            "fullName": "Eşanova Aytgul Kamal qizi",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Jollibay Izentayev nomidagi Qoraqalpoğiston Respublikasi ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-011",
            "fullName": "Urakov Ulaş Baratoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-012",
            "fullName": "Xaşimova Nargiza Anvarovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-013",
            "fullName": "Tursunaliyeva Sabina Şavkat qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-014",
            "fullName": "Sattorov Farruh Yöldoş öğli",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-015",
            "fullName": "Il'ina Valeriya Valer'yevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 22-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-016",
            "fullName": "Kutimova Şahnoza Şixnazarovna",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm 8-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-017",
            "fullName": "Ahadova Şaxribonu Azamat qizi",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 8-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-018",
            "fullName": "Nizomova Maftunaxon Baxodir qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-019",
            "fullName": "Murodova A'loxon Toxirjon qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-020",
            "fullName": "Djurayeva Gulçexra Saidaxmedovna",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-021",
            "fullName": "Olimjonova Odina Xamidjon qizi",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan 10-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-022",
            "fullName": "Aripova Xurşida Ğofurjonovna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 14-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-023",
            "fullName": "Haitov Mirzoumar Safaroviç",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 4-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-024",
            "fullName": "Musayeva Komila Qamariddin qizi",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo 8-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-025",
            "fullName": "Muharkulova Dilnur Nodi qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 9-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-026",
            "fullName": "Yakubova Feruza Maxamatovna",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 20-son BMSM",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-027",
            "fullName": "Qurbonova Muqaddas Sohibovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-028",
            "fullName": "Fayziyeva Sayyora Otamurodovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-029",
            "fullName": "Aliboev Rahim Rözieviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          },
          {
            "id": "2027-may-030",
            "fullName": "Möminov Jamşid Ğulomoviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "applied_arts",
            "courseNameUz": "Amaliy san'at (turlari böyiça)"
          }
        ]
      },
      {
        "key": "iyun",
        "labelUz": "Iyun",
        "trainees": [
          {
            "id": "2027-iyun-001",
            "fullName": "Miniç Olga Nikolayevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-002",
            "fullName": "Mirsaidov Mirvohid Mirzoxid öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-003",
            "fullName": "Namazov Xusan Samad öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-004",
            "fullName": "Nosirov Jamşid Irgaşeviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-005",
            "fullName": "Otamurodov Xudoyor Botirali öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-006",
            "fullName": "Karimov Aziz Farxadoviç",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-007",
            "fullName": "Yusupov Azizbek Odiljonoviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-008",
            "fullName": "Pölatov Baxridin Umaroviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-009",
            "fullName": "Abduraxmonov Ma’ruf Tursunoviç",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Qöqon ixtisoslaştirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-010",
            "fullName": "Raxmatdjanova Mohiraxon Xayotjon qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-011",
            "fullName": "Şoymurodova Azizaxon Raşidovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-012",
            "fullName": "Muhammadiyeva Dildora Ismatullayevna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-013",
            "fullName": "Bekçanova Şoira Kurbanbayevana",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-014",
            "fullName": "Xalilov Qobilbek Tölqin öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-015",
            "fullName": "Xamidova Dildora Tairovna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-016",
            "fullName": "Kuzibayeva Tamila Nigmatovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 2-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-017",
            "fullName": "Ubaydullayeva Dilnavo Şuxrat qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 27-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-018",
            "fullName": "Xudoyberganva Feruza Kozimovna",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-019",
            "fullName": "Abduğopporov Dostonbek Oxunjon öğli",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 2-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-020",
            "fullName": "Nutfullayev Muxtor Nematoviç",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 17-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-021",
            "fullName": "Abduvaliyeva Nozima Murtoza qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 19-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-022",
            "fullName": "Fayziyev Faxriddin Tojiboeviç",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 29-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-023",
            "fullName": "Mirzayev Şavkat Bahromoviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadaryo 3-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-024",
            "fullName": "Atabaev Nursultan Maksetoviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Nukus ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-025",
            "fullName": "Ibragimova Iroda Ibragimovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-026",
            "fullName": "Taşpulatova Sitora Nuriddinovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-027",
            "fullName": "Urinova Marğuba Şirinboyevna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-028",
            "fullName": "Urinova Maşhura Şirinboyevna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-029",
            "fullName": "Islomova Dilafruz Fazliddin qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-iyun-030",
            "fullName": "Rasulkariyeva Munisa Alişer qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-031",
            "fullName": "Şadjalilova Mafirat Şaislamovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-032",
            "fullName": "Turabekova Marjona Usubali qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-033",
            "fullName": "Töxtayev Toxir Ergaşeviç",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-034",
            "fullName": "Ergaşova Hulkar Şuxrat qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadadaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-035",
            "fullName": "Abdiraximov Asadjon Alimardon öğli",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-036",
            "fullName": "Sadullayev Farrux Otanazaroviç",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-037",
            "fullName": "Toşboyev Xusan Baxtiyaroviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-038",
            "fullName": "Mamajonova Şaxzoda Yaqubjonovna",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 22-son BMSM",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-039",
            "fullName": "Sarimsoqov Dilşodbek Muqumjonoviç",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 25-son BMSM",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-040",
            "fullName": "Botirova Maloxat Ravşan qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 25-son BMSM",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-041",
            "fullName": "Şokirova Gulnozaa Abddulhamit qizi",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 26-son BMSM",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-042",
            "fullName": "Eraliyeva Sarvinoz Mirzaxalil qizi",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 14-son BMSM",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-043",
            "fullName": "Lapasova Sarvinoz Yusuf qizi",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 11-son BMSM",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-044",
            "fullName": "Misirova Zilola A'zam qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 1-son BMSM",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-045",
            "fullName": "Ergaşev Javlon Normuradoviç",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax ixtisoslaştirilgan san'at maktabi",
            "directionKey": "graphics",
            "courseNameUz": "Grafika (turlari böyiça)"
          },
          {
            "id": "2027-iyun-046",
            "fullName": "Muxamedaleva Nafosat Danyarovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-047",
            "fullName": "Raximova Muxabbat Muxammadxonovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Pavel Benkov nomidagi Respublika ixtisoslaştirilgan rassomlik maktabi",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-048",
            "fullName": "Amanova Nigora Abdurazzakovna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-049",
            "fullName": "Yelfimova Yelena Anatolevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 22-son BMSM",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-050",
            "fullName": "Ibragimova Zulfuzar Baxtiyorovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 3-son BMSM",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-051",
            "fullName": "Ismoilova Şaxsina Jumaboy qizi",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 24-son BMSM",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-052",
            "fullName": "Saidova Gulnoza Nematullanevna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 25-son BMSM",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-053",
            "fullName": "Aliqulova Nilufar Baxodir qizi",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax 3-son BMSM",
            "directionKey": "museology",
            "courseNameUz": "Muzeyşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-054",
            "fullName": "Alibekov Azimjon Davdavronbekoviç",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax ixtisoslaştirilgan san'at maktabi",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-055",
            "fullName": "Salyamov Jamşid Djurayeviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          },
          {
            "id": "2027-iyun-056",
            "fullName": "Absalomova Gulrux Maxmadoliyevna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "art_history",
            "courseNameUz": "San'atşunoslik (turlari böyiça)"
          }
        ]
      },
      {
        "key": "sentabr",
        "labelUz": "Sentabr",
        "trainees": [
          {
            "id": "2027-sentabr-001",
            "fullName": "Botirjonova Umida Ural qizi",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-002",
            "fullName": "Odilbekov Ixtiyor Baxtiyor öğli",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-003",
            "fullName": "Tadjibayev Kozimjon Nasibjonoviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-004",
            "fullName": "Umarov Abdupattox Kambaroviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-005",
            "fullName": "Artikmatov Yuldaşali Şermuxammedoviç",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Qöqon ixtisoslaştirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-006",
            "fullName": "Kamalova Nurjamal Maratovna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Jollibay Izentayev nomidagi Qoraqalpoğiston Respublikasi ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-007",
            "fullName": "Örayev Alişer Saidoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-008",
            "fullName": "Ummatov Komron Bahriddin öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-009",
            "fullName": "Yermatova Xadiça Kuryazovna",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-010",
            "fullName": "Mamataliyeva Moxigul Abdusalom qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-011",
            "fullName": "Mamatkulova Diyora Quvondiq qizi",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-012",
            "fullName": "Axmedov Odiljon Mamadaliyeviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-013",
            "fullName": "Yeliseyeva Alina Nikolayevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 4-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-014",
            "fullName": "Abdullatipova Rozaliya Gafiyatullayevna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 7-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-015",
            "fullName": "Allanova M.B",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 17-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-016",
            "fullName": "Tumankova E.A.",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 20-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-017",
            "fullName": "Minvarovva Madinaxon Muzaffar qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 27-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-018",
            "fullName": "Saparbaeva Gulsawir Janabaevna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-019",
            "fullName": "Kuatova Amangul Gaipbayevna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-020",
            "fullName": "Ibragimova Nilufar Furqat qizi",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 26-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-021",
            "fullName": "Qurbonova Mahliyoxon Şerqözi qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 29-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-022",
            "fullName": "Rasulov Şuxrat Raxmonoviç",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 2-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-023",
            "fullName": "Xayriddinov Abdujabbor Alişer öğli",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 20-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-024",
            "fullName": "Nazarova Zuhra Abdumajitovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadaryo 5-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-025",
            "fullName": "Sulaymanov Timur Amangeldieviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Nukus ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-026",
            "fullName": "Alimov Karim Salimoviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-027",
            "fullName": "Amirqulov Ozod Erkin öğli",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-028",
            "fullName": "Kurbonova Gulçexra Abdullayevna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-sentabr-029",
            "fullName": "Egamberdiyeva Mehrigul Azamat qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          }
        ]
      },
      {
        "key": "oktabr",
        "labelUz": "Oktabr",
        "trainees": [
          {
            "id": "2027-oktabr-001",
            "fullName": "Abduqodirov Şokir Abduraxmon öğli",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-002",
            "fullName": "Kasimov Zafar Zokirjanoviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-003",
            "fullName": "Tohirova Nargiz Abdunazarovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-004",
            "fullName": "Usmonova Aziza Utkir qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadadaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-005",
            "fullName": "Kasimov Maxsud",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Qöqon ixtisoslaştirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-006",
            "fullName": "Bazarov Rustam Şarifoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-007",
            "fullName": "Sobirjanova Şaxlo Gayrat Qiz",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-008",
            "fullName": "Umbarov Abror Abdixoliqoviç",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-009",
            "fullName": "Qulahmadov Sohib Farxod Öğli",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-010",
            "fullName": "Xaitboyev Yöldaşbay Kurbanbayeviç",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-011",
            "fullName": "Amanbayeva Dilnavoz Murod qizi",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-012",
            "fullName": "Aşurov Bekzod Marufoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-013",
            "fullName": "Ahmadiy Abdulloh Abdulğani öğli",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-014",
            "fullName": "Manaxov Aleksandr Anatoleviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 4-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-015",
            "fullName": "Manaxov Aleksandr Anatoleviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 17-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-016",
            "fullName": "Isoxodjayeva Hafiza Anvarovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 29-BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-017",
            "fullName": "Berlibaeva Baxitjan Rustemovna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 17-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-018",
            "fullName": "Yuldaşev Bobirjon",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 29-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-019",
            "fullName": "Xujakulova Xadiça Egamberdiyevna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 7-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-020",
            "fullName": "Şukurova Dilfuza Ahmadovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 13-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-021",
            "fullName": "Kabilova Orasta Dilmurodjon qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-022",
            "fullName": "Umarbakiyeva Dilrabo Djumakulovna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 16-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-023",
            "fullName": "Mamajonov Bahodir Mamatxonoviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-024",
            "fullName": "Boyirova Noila Şavkatjon qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-025",
            "fullName": "Ibodullayeva Marjona",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadaryo 24-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-026",
            "fullName": "Sayfulloyeva Lobar Ğani qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy 3-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-027",
            "fullName": "Xojiyev Şerali",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy 1-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-028",
            "fullName": "Allabergenova Dano Adambayevna",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Ellikqal'a ixtisoslaştirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-029",
            "fullName": "Djurayeva Şahlo Beknazarovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-oktabr-030",
            "fullName": "Jumayeva Ğoliba Şakarovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          }
        ]
      },
      {
        "key": "noyabr",
        "labelUz": "Noyabr",
        "trainees": [
          {
            "id": "2027-noyabr-001",
            "fullName": "Mamatsaidova Muxabbat Xoşimjanovna",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-002",
            "fullName": "Maxkamov Abdumajit Abdusattaroviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-003",
            "fullName": "Raximberdiyev Anvar Tursunboyeviç",
            "regionKey": "namangan",
            "regionUz": "Namangan viloyati",
            "workplace": "Namangan ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-004",
            "fullName": "Jumayev Muhriddin Maqsudjon öğli",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadadaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-005",
            "fullName": "Musaxanova Muxabbat Ravşan qizi",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-006",
            "fullName": "Rasulov Bobur Olim öğli",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-007",
            "fullName": "Umarbekova Şaxnoza Akbarovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-008",
            "fullName": "Yunusov Abdurauf Şayman öğli",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-009",
            "fullName": "Jabborova Dilfuza Axmad qizi",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Rözi Çoriyev nomidagi Surxondaryo ixtisoslaştirilgan san’at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-010",
            "fullName": "Bekçanov Baxpdir Baxrombekoviç",
            "regionKey": "khorezm",
            "regionUz": "Xorazm viloyati",
            "workplace": "Xorazm ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-011",
            "fullName": "Ergaşeva Nuriya Abdurasulovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-012",
            "fullName": "Raxmonberdiyev Taxirjan Kamoliddinoviç",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-013",
            "fullName": "Tursunxodjayeva Gulçexra Muradjanovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 6-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-014",
            "fullName": "Tumankov V.R.",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 20-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-015",
            "fullName": "Nurazizov Ilham Nurillaeviç",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 17-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-016",
            "fullName": "Xaytboyeva Muyassar Yuldaş qizi",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-017",
            "fullName": "Yuldaşev Farxod Toxiroviç",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 12-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-018",
            "fullName": "Urakova Saodat Salomovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 4-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-019",
            "fullName": "Kamolova Şaxnoza Iskandarovna",
            "regionKey": "bukhara",
            "regionUz": "Buxoro viloyati",
            "workplace": "Buxoro 17-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-020",
            "fullName": "Mamatqulova Şaxzoda Odiljon qizi",
            "regionKey": "fergana",
            "regionUz": "Farğona viloyati",
            "workplace": "Farğona 5-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-021",
            "fullName": "Misirova Sevara Jumanazarovna",
            "regionKey": "surkhandarya",
            "regionUz": "Surxondaryo viloyati",
            "workplace": "Surxondaryo 9-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-022",
            "fullName": "Sodiqova Nasiba Şuhrat qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 2-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-023",
            "fullName": "Muharkulova Dilnur Nodi qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 21-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-024",
            "fullName": "Qurbonov Şuhrat Dilşod öğli",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy 11-son BMSM",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-025",
            "fullName": "Ramatullayev Olimjon Sadullayeviç",
            "regionKey": "jizzakh",
            "regionUz": "Jizzax viloyati",
            "workplace": "Jizzax ixtisoslaştirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-026",
            "fullName": "Sadinova Umida Sabirovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-027",
            "fullName": "Törayev Baxriddin Hyaydar Öğli",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-028",
            "fullName": "Hamdamova Baxriniso Bahodirovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-029",
            "fullName": "Xasanova Sitora Şuxrat qizi",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "fine_arts",
            "courseNameUz": "Tasviriy san'at (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-030",
            "fullName": "Karimova Gulnoz Fayziyevna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-031",
            "fullName": "Kamolova Feruza Şermatovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-032",
            "fullName": "Xudoynazarov Jasurbek Muhammadoviç",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-033",
            "fullName": "Jumayev Sunnatillo Xazratoviç",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-034",
            "fullName": "Quçqorova Munisa Komiljon qizi",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qaşqadadaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-035",
            "fullName": "Adilova Leyla Amirovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-036",
            "fullName": "Nigmatov Aslomiddin Asatillayeviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-037",
            "fullName": "Usmanov Muminjon Urmanoviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-038",
            "fullName": "Boboqulova Durdona Turğunovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-039",
            "fullName": "Kazakova Nodira Azatovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Respublika ixtisoslaştirilgan dizayn maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-040",
            "fullName": "Qutbidinova Nurgul Azatovna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo ixtisoslaştirilgan san'at maktab-internati",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-041",
            "fullName": "Saidaxmedov Said Aliyeviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 14-sonli BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-042",
            "fullName": "Sattarova Lutfiya Abduxalilovna",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 22-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-043",
            "fullName": "Omonov Rişad Abduxaliloviç",
            "regionKey": "tashkent_city",
            "regionUz": "Toşkent şahri",
            "workplace": "Toşkent şahar 22-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-044",
            "fullName": "Berdibekov Yusufbek",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Qoraqalpoğiston 14-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-045",
            "fullName": "Aqbolayev Abdurazzaq Rejavaliyeviç",
            "regionKey": "andijan",
            "regionUz": "Andijon viloyati",
            "workplace": "Andijon 9-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-046",
            "fullName": "Elmuradov Kamoliddin Abduraxmonoviç",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 7-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-047",
            "fullName": "Razzaqova Bahora Baxtiyarovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 7-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-048",
            "fullName": "Sadinova Hayitgul Napasovna",
            "regionKey": "samarkand",
            "regionUz": "Samarqand viloyati",
            "workplace": "Samarqand 23-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-049",
            "fullName": "Aliyeva Sayyora Mazbutovna",
            "regionKey": "sirdaryo",
            "regionUz": "Sirdaryo viloyati",
            "workplace": "Sirdaryo 10-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-050",
            "fullName": "Xaydarova Begzoda Ibrohim qizi",
            "regionKey": "tashkent_region",
            "regionUz": "Toşkent viloyati",
            "workplace": "Toşkent viloyati 30-son BMSM",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-051",
            "fullName": "Kayipova Bibinaz Bazarbay kizi",
            "regionKey": "karakalpakstan",
            "regionUz": "Qoraqalpoğiston Respublikasi",
            "workplace": "Nukus ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-052",
            "fullName": "Sidikova Madina Abduraşidovna",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-053",
            "fullName": "Kenjayev Toşkent Qahramonoviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-054",
            "fullName": "Eşnazarov Arslon Şaymurodoviç",
            "regionKey": "kashkadarya",
            "regionUz": "Qaşqadaryo viloyati",
            "workplace": "Qarşi ixtisoslahstirilgan san'at maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          },
          {
            "id": "2027-noyabr-055",
            "fullName": "Söfiyeva Sarvinoz Dilmurotovna",
            "regionKey": "navoi",
            "regionUz": "Navoiy viloyati",
            "workplace": "Navoiy ixtisoslaştirilgan madaniyat maktabi",
            "directionKey": "design",
            "courseNameUz": "Dizayn (turlari böyiça)"
          }
        ]
      }
    ]
  }
];

function normalizeSearchText(text: string): string {
  return text
    .toLowerCase()
    .replace(/ö/g, 'o')
    .replace(/ğ/g, 'g')
    .replace(/ş/g, 's')
    .replace(/ç/g, 'c')
    .replace(/sh/g, 's')
    .replace(/ch/g, 'c')
    .replace(/o['‘’ʻʼ`]/g, 'o')
    .replace(/g['‘’ʻʼ`]/g, 'g')
    .replace(/['‘’ʻʼ`]/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

export function searchLocalTrainingPlan(query: string, region?: string): TrainingPlanItem[] {
  const trimmed = query.trim();
  if (trimmed.length < 3) return [];

  const normQuery = normalizeSearchText(trimmed);
  const normRegion = region ? normalizeSearchText(region) : '';
  const allRegions = !normRegion || normRegion === 'barcasi';

  const matches: TrainingPlanItem[] = [];
  for (const yearItem of TRAINING_PLAN_SCHEDULE) {
    for (const month of yearItem.months) {
      const periodLabel = `${yearItem.year}-yil ${month.labelUz}`;
      for (const trainee of month.trainees) {
        if (!allRegions && !normalizeSearchText(trainee.regionUz).includes(normRegion)) {
          continue;
        }
        const searchable = normalizeSearchText(
          `${trainee.fullName} ${trainee.workplace} ${trainee.courseNameUz} ${periodLabel}`
        );
        if (searchable.includes(normQuery)) {
          matches.push({
            id: trainee.id,
            fullName: trainee.fullName,
            region: trainee.regionUz,
            workplace: trainee.workplace,
            courseName: trainee.courseNameUz,
            lastTrainingDate: periodLabel,
            status: 'Rejalaştirilgan',
          });
          if (matches.length >= 20) {
            return matches;
          }
        }
      }
    }
  }
  return matches;
}
