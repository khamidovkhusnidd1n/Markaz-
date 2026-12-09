import i18n from '../i18n';
import { convertObjectToNewUzbek } from '../utils';
import {
  AppContent,
  Appeal,
  Application,
  ArtGalleryItem,
  Course,
  Document,
  GalleryImage,
  GalleryItem,
  InternationalMedia,
  InternationalPartner,
  InternationalProject,
  InternationalProjectImage,
  InternationalSettings,
  JournalIssue,
  JournalSettings,
  NewsItem,
  Statistics,
  PDPlanRecord,
  TrainingPlanItem,
  Department,
  Pedagogue,
  PedagogueProject,
  Personnel,
  Teacher,
} from '../types';
import { INITIAL_STATS } from '../constants';

const API_URL_CACHE_KEY = 'working_api_base_url_v2';
const TOKEN_KEY = 'auth_token';
const REFRESH_KEY = 'refresh_token';

function safeStorageGet(key: string) {
  if (typeof window === 'undefined') return null;
  try {
    return window.localStorage.getItem(key);
  } catch {
    return null;
  }
}

function safeStorageSet(key: string, value: string) {
  if (typeof window === 'undefined') return;
  try {
    window.localStorage.setItem(key, value);
  } catch {}
}

function safeStorageRemove(key: string) {
  if (typeof window === 'undefined') return;
  try {
    window.localStorage.removeItem(key);
  } catch {}
}

function readConfiguredApiUrl() {
  const configured = (
    import.meta.env.VITE_API_URL?.trim() ||
    import.meta.env.VITE_API_BASE_URL?.trim() ||
    import.meta.env.REACT_APP_API_URL?.trim() ||
    import.meta.env.API_BASE_URL?.trim() ||
    ''
  );
  if (import.meta.env.PROD && (configured.includes('localhost') || configured.includes('127.0.0.1'))) {
    return '';
  }
  return configured;
}

function resolveApiBaseUrls() {
  const configured = readConfiguredApiUrl();

  if (typeof window === 'undefined') {
    return [configured || 'https://uzbamalaka.uz/api'];
  }

  const { protocol, hostname, origin } = window.location;
  const isLocalHost = ['localhost', '127.0.0.1'].includes(hostname);
  const candidates = new Set<string>();
  const cached = safeStorageGet(API_URL_CACHE_KEY)?.trim();

  if (isLocalHost) {
    if (configured) candidates.add(configured);
    if (cached && cached !== configured) candidates.add(cached);
    candidates.add(`${origin}/api`);
    candidates.add(`${protocol}//127.0.0.1:8000/api`);
    candidates.add(`${protocol}//127.0.0.1:8001/api`);
    candidates.add('http://localhost:8000/api');
    candidates.add('http://localhost:8001/api');
    return Array.from(candidates);
  }

  // Always prefer same-origin first on production to avoid www vs non-www CORS preflight failures
  candidates.add(`${origin}/api`);

  const isAcceptableProdUrl = (url?: string | null): url is string => {
    if (!url) return false;
    if (url.includes('localhost') || url.includes('127.0.0.1')) return false;
    if (protocol === 'https:' && url.startsWith('http://')) return false;
    return true;
  };

  if (isAcceptableProdUrl(configured)) candidates.add(configured);
  if (isAcceptableProdUrl(cached) && cached !== configured) candidates.add(cached);

  const altHostnames = new Set([hostname]);
  if (hostname.startsWith('www.')) altHostnames.add(hostname.replace(/^www\./, ''));
  else altHostnames.add(`www.${hostname}`);

  for (const host of altHostnames) {
    candidates.add(`https://${host}/api`);
    if (protocol !== 'https:') {
      candidates.add(`http://${host}/api`);
    }
  }
  candidates.add('https://uzbamalaka.uz/api');
  candidates.add('https://www.uzbamalaka.uz/api');

  return Array.from(candidates);
}

function getApiBaseUrls() {
  const configured = readConfiguredApiUrl();
  const cached = safeStorageGet(API_URL_CACHE_KEY)?.trim();
  if (configured && cached && cached !== configured) {
    safeStorageRemove(API_URL_CACHE_KEY);
  }
  return resolveApiBaseUrls();
}

function backendUnavailableMessage() {
  const candidates = getApiBaseUrls().join(', ');
  const lang = (i18n.language || 'uz').substring(0, 2);
  if (lang === 'ru') {
    return `Ошибка подключения к серверу. Проверенные адреса: ${candidates}`;
  }
  if (lang === 'en') {
    return `Failed to connect to the backend server. Checked URLs: ${candidates}`;
  }
  return `Backend bilan ulanishda xatolik. Backend server ishlayotganini tekshiring. Tekshirilgan manzillar: ${candidates}`;
}

type Method = 'GET' | 'POST' | 'PATCH' | 'PUT' | 'DELETE';

async function apiRequest<T>(endpoint: string, options: RequestInit = {}, retried = false): Promise<T> {
  const token = safeStorageGet(TOKEN_KEY);
  const lang = (i18n.language || 'uz').substring(0, 2);
  const sep = endpoint.includes('?') ? '&' : '?';
  const urlWithLang = `${endpoint}${sep}lang=${lang}`;

  const headers: HeadersInit = { ...options.headers };

  if (token) {
    (headers as Record<string, string>).Authorization = `Bearer ${token}`;
  }

  if (!(options.body instanceof FormData)) {
    (headers as Record<string, string>)['Content-Type'] = 'application/json';
  }

  const requestSignal = options.signal || AbortSignal.timeout(15000);
  let response: Response | null = null;
  let successfulBaseUrl: string | null = null;

  for (const baseUrl of getApiBaseUrls()) {
    try {
      const candidateResponse = await fetch(`${baseUrl}${urlWithLang}`, { ...options, headers, signal: requestSignal });
      // Only skip on 404 — everything else (including errors) is treated as a valid response
      if (candidateResponse.status === 404) {
        response = candidateResponse;
        continue;
      }
      response = candidateResponse;
      successfulBaseUrl = baseUrl;
      break;
    } catch {
      // Network error — try next candidate
      response = null;
    }
  }

  if (!response) {
    throw new Error(backendUnavailableMessage());
  }

  if (successfulBaseUrl) {
    safeStorageSet(API_URL_CACHE_KEY, successfulBaseUrl);
  }

  if (response.status === 401 && !retried) {
    const refreshed = await BackendAPI.refreshToken();
    if (refreshed) return apiRequest<T>(endpoint, options, true);
  }

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    let detailMsg = errorData.message || errorData.detail;
    if (!detailMsg && errorData && typeof errorData === 'object') {
      const fieldErrors = Object.entries(errorData)
        .map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(', ') : String(v)}`)
        .join(' | ');
      if (fieldErrors) detailMsg = fieldErrors;
    }
    throw new Error(detailMsg || `HTTP ${response.status}`);
  }

  const text = await response.text();
  const parsed = (text ? JSON.parse(text) : {}) as T;
  return lang === 'uz' ? convertObjectToNewUzbek(parsed) : parsed;
}

const toDate = (value?: string) => {
  if (!value) return '';
  const lang = (i18n.language || 'uz').substring(0, 2);
  const locale = lang === 'en' ? 'en-US' : lang === 'ru' ? 'ru-RU' : 'uz-UZ';
  return new Date(value).toLocaleDateString(locale);
};


function transformDepartment(item: any): Department {
  return {
    id: item.id,
    name: item.name || '',
    name_ru: item.name_ru || '',
    name_en: item.name_en || '',
    icon_name: item.icon_name || '',
    color_classes: item.color_classes || '',
    description: item.description || '',
    description_ru: item.description_ru || '',
    description_en: item.description_en || '',
    tasks: item.tasks || '',
    tasks_ru: item.tasks_ru || '',
    tasks_en: item.tasks_en || '',
    detail_text: item.detail_text || '',
    detail_text_ru: item.detail_text_ru || '',
    detail_text_en: item.detail_text_en || '',
    detail_image: item.detail_image || '',
    detail_video_url: item.detail_video_url || '',
    order: item.order || 0,
    department_posts: item.department_posts || [],
      department_tasks: (item.department_tasks || []).map((t: any) => ({
      id: t.id,
      department: t.department,
      title: t.title || '',
      title_ru: t.title_ru || '',
      title_en: t.title_en || '',
      task_text: t.task_text || '',
      task_text_ru: t.task_text_ru || '',
      task_text_en: t.task_text_en || '',
      order: t.order || 0,
    })),
    images: (item.images || []).map((img: any) => ({
      id: img.id,
      image: img.image || '',
      image_url: img.image_url || '',
      order: img.order || 0,
    })),
    videos: (item.videos || []).map((v: any) => ({
      id: v.id,
      video_url: v.video_url || '',
      order: v.order || 0,
    })),
  };
}

function transformPedagogue(item: any): Pedagogue {
  return {
    id: item.id,
    full_name: item.full_name || '',
    full_name_ru: item.full_name_ru || '',
    full_name_en: item.full_name_en || '',
    bio: item.bio || '',
    bio_ru: item.bio_ru || '',
    bio_en: item.bio_en || '',
    image: item.image || '',
    order: item.order || 0,
    projects: (item.projects || []).map(transformPedagogueProject),
  };
}

function transformPedagogueProject(item: any): PedagogueProject {
  return {
    id: item.id,
    pedagogue: item.pedagogue,
    title: item.title || '',
    title_ru: item.title_ru || '',
    title_en: item.title_en || '',
    description: item.description || '',
    description_ru: item.description_ru || '',
    description_en: item.description_en || '',
    views_count: item.views_count || 0,
    votes_count: item.votes_count || 0,
    images: (item.images || []).map((img: any) => ({
      id: Number(img.id),
      image: img.image || '',
      project: item.id,
    })),
  };
}

function transformNewsItem(item: any): NewsItem {
  const images = (item.images || []).map((img: any) => ({
    id: String(img.id),
    imageUrl: img.image_url || '',
    order: img.order || 0,
  }));
  return {
    id: item.id,
    title: item.title_translated || item.title || '',
    category: item.category_name || '',
    categoryId: item.category_id ? String(item.category_id) : '',
    content: item.content_translated || item.content || '',
    date: item.created_at || '',
    image: images[0]?.imageUrl || item.image_url || '',
    images,
    isImportant: item.is_important,
    isActive: item.is_active,
    views_count: item.views_count || 0,
  };
}

function transformGalleryItem(item: any): GalleryItem {
  return {
    id: item.id,
    title: item.title_translated || item.title || '',
    coverImageUrl: item.cover_image_url || '',
    images: (item.images || []).map((img: any): GalleryImage => ({
      id: String(img.id),
      imageUrl: img.image_url || '',
      order: img.order || 0,
    })),
    order: item.order || 0,
    isActive: item.is_active,
  };
}

function transformArtGalleryItem(item: any): ArtGalleryItem {
  return {
    id: item.id,
    imageUrl: item.image_url || '',
    title: item.title_translated || item.title || '',
    author: item.author || '',
    description: item.description_translated || item.description || '',
    createdAt: item.created_at || '',
    order: item.order || 0,
    isActive: item.is_active,
  };
}

function transformAppeal(item: any): Appeal {
  return {
    id: item.id,
    fullName: item.full_name || '',
    region: item.region || '',
    appealType: item.appeal_type,
    appealTypeDisplay: item.appeal_type_display || '',
    description: item.description || '',
    phone: item.phone || '',
    email: item.email || '',
    telegramLink: item.telegram_link || '',
    createdAt: item.created_at || '',
  };
}

function transformApplication(item: any): Application {
  return {
    id: String(item.id || ''),
    applicationNumber: item.application_number_display || item.application_number || '',
    fullName: item.full_name || '',
    region: item.region || '',
    applicationType: item.application_type,
    applicationTypeDisplay: item.application_type_display || '',
    workplace: item.workplace || '',
    direction: item.direction || '',
    diplomaSpecialty: item.diploma_specialty || '',
    diplomaFileUrl: item.diploma_file_url || '',
    diplomaSupplementFileUrl: item.diploma_supplement_file_url || '',
    portfolioFileUrl: item.portfolio_file_url || '',
    phone: item.phone || '',
    telegramLink: item.telegram_link || '',
    status: item.status || 'pending',
    statusDisplay: item.status_display || '',
    decisionType: item.decision_type || 'pending',
    decisionTypeDisplay: item.decision_type_display || '',
    scoreSubjects: Number(item.score_subjects || 0),
    scoreCompetencies: Number(item.score_competencies || 0),
    scoreCreative: Number(item.score_creative || 0),
    scoreQualification: Number(item.score_qualification || 0),
    scoreCredits: Number(item.score_credits || 0),
    scoreExperience: Number(item.score_experience || 0),
    scorePortfolio: Number(item.score_portfolio || 0),
    totalScore: Number(item.total_score || 0),
    adminNote: item.admin_note || '',
    createdAt: item.created_at || '',
    updatedAt: item.updated_at || '',
  };
}

function transformTeacher(item: any): Teacher {
  return {
    id: item.id,
    fullName: item.full_name || '',
    region: item.region || '',
    position: item.position || '',
    position_translated: item.position_translated || item.position || '',
    degree: item.degree || '',
    degree_translated: item.degree_translated || item.degree || '',
    title: item.title || '',
    title_translated: item.title_translated || item.title || '',
    awards: item.awards || '',
    awards_translated: item.awards_translated || item.awards || '',
    biography: item.biography || '',
    biography_translated: item.biography_translated || item.biography || '',
    photoUrl: item.photo_url || '',
  };
}

function transformPersonnel(item: any): Personnel {
  return {
    id: String(item.id),
    fullName: item.full_name || '',
    region: item.region || '',
    position: item.position || '',
    position_ru: item.position_ru || '',
    position_en: item.position_en || '',
    position_translated: item.position_translated,
    phone: item.phone || '',
    email: item.email || '',
    receptionHours: item.reception_hours || '',
    photoUrl: item.photo_url || '',
    category: item.category,
    duties: item.duties || '',
    duties_ru: item.duties_ru || '',
    duties_en: item.duties_en || '',
    duties_translated: item.duties_translated,
    biography: item.biography || '',
    biography_ru: item.biography_ru || '',
    biography_en: item.biography_en || '',
    biography_translated: item.biography_translated,
  };
}

function transformCourse(item: any): Course {
  return {
    id: item.id,
    title: item.title_translated || item.title || '',
    type: item.course_type,
    typeDisplay: item.course_type_display || '',
    duration: item.duration || '',
    description: item.description_translated || item.description || '',
    phoneNumbers: item.phone_numbers || '',
    email: item.email || '',
    telegramLink: item.telegram_link || '',
    photoUrl: item.photo_url || '',
  };
}

function transformJournalIssue(item: any): JournalIssue {
  return {
    id: item.id,
    year: item.year || '',
    issueNumber: item.issue_number || '',
    pdfUrl: item.pdf_url || '',
    thumbnailUrl: item.thumbnail_url || '',
  };
}

function transformDocument(item: any): Document {
  return {
    id: item.id,
    title: item.title_translated || item.title || '',
    category: item.category,
    fileUrl: item.file_url || '',
    coverImageUrl: item.cover_image_url || '',
    date: item.created_at || '',
  };
}

function transformPDPlanRecord(item: any): PDPlanRecord {
  const recordType = ((item.record_type || item.series || 'MO').toUpperCase() === 'QT' ? 'QT' : 'MO') as 'MO' | 'QT';
  return {
    id: item.id,
    recordType,
    fullName: item.full_name || '',
    region: item.region || '',
    workplace: item.workplace || '',
    courseType: item.course_type || '',
    series: item.series || recordType,
    number: item.number || '',
    duration: item.duration || '',
    isVerified: item.is_verified,
  };
}

function transformStatistics(data: any): Statistics {
  if (!data) return INITIAL_STATS;

  // BUG FIX: Backend may return yearly_data OR studentsCount or students_count
  const yearly =
    data.yearly_data ||
    data.students_count ||
    data.studentsCount ||
    [];

  const rd = data.report_details || data.reportDetails || {};

  return {
    totalPedagogs: data.total_pedagogs || data.totalPedagogs || 0,
    professors: data.professors || 0,
    dotsents: data.dotsents || 0,
    academics: data.academics || 0,
    potential: data.potential || 0,
    studentsCount: yearly.map((item: any) => ({
      year: item.year || '',
      count: item.professional_development_count || item.count || 0,
      retraining: item.retraining_count || item.retraining || 0,
    })),
    retrainingCount: yearly.map((item: any) => ({
      year: item.year || '',
      count: item.retraining_count || item.count || 0,
    })),
    reportDetails: {
      sectionBadge: rd.section_badge ?? rd.sectionBadge ?? "KO'RSATKICHLAR VA HISOBOT",
      sectionTitle: rd.section_title ?? rd.sectionTitle ?? "Markaz faoliyati statistikasi",
      card1Badge: rd.card1_badge ?? rd.card1Badge ?? "O'quv faoliyati",
      card1Title: rd.card1_title ?? rd.card1Title ?? "Qayta tayyorlash va malaka oshirish faoliyati",
      card1Summary: rd.card1_summary ?? rd.card1Summary ?? "",
      moTotalLabel: rd.mo_total_label ?? rd.moTotalLabel ?? "Jami malaka oshirganlar",
      moTotal: rd.mo_total ?? rd.moTotal ?? 1743,
      moHigherEduLabel: rd.mo_higher_edu_label ?? rd.moHigherEduLabel ?? "Oliy ta'lim muassasalaridan",
      moHigherEdu: rd.mo_higher_edu ?? rd.moHigherEdu ?? 284,
      moCultureMinistryLabel: rd.mo_culture_ministry_label ?? rd.moCultureMinistryLabel ?? "O'zbekiston Respublikasi Madaniyat vazirligi tasarrufidagi ta'lim muassasalaridan",
      moCultureMinistry: rd.mo_culture_ministry ?? rd.moCultureMinistry ?? 740,
      moArtAcademyLabel: rd.mo_art_academy_label ?? rd.moArtAcademyLabel ?? "O'zbekiston Badiiy akademiyasi tasarrufidagi ta'lim muassasalaridan",
      moArtAcademy: rd.mo_art_academy ?? rd.moArtAcademy ?? 578,
      moShortCoursesLabel: rd.mo_short_courses_label ?? rd.moShortCoursesLabel ?? "Qisqa malaka oshirish kurslarida",
      moShortCourses: rd.mo_short_courses ?? rd.moShortCourses ?? 141,
      qtTotalLabel: rd.qt_total_label ?? rd.qtTotalLabel ?? "Jami qayta tayyorlash kurslarida",
      qtTotal: rd.qt_total ?? rd.qtTotal ?? 389,
      qtPaintingLabel: rd.qt_painting_label ?? rd.qtPaintingLabel ?? "Rangtasvir (turlari bo'yicha)",
      qtPainting: rd.qt_painting ?? rd.qtPainting ?? 0,
      qtEmbroideryLabel: rd.qt_embroidery_label ?? rd.qtEmbroideryLabel ?? "Badiiy kashtachilik usta-rassomi",
      qtEmbroidery: rd.qt_embroidery ?? rd.qtEmbroidery ?? 0,
      qtGoldEmbroideryLabel: rd.qt_gold_embroidery_label ?? rd.qtGoldEmbroideryLabel ?? "Badiiy zardo'zlik usta-rassomi",
      qtGoldEmbroidery: rd.qt_gold_embroidery ?? rd.qtGoldEmbroidery ?? 0,
      card2Badge: rd.card2_badge ?? rd.card2Badge ?? "Xalqaro aloqalar",
      card2Title: rd.card2_title ?? rd.card2Title ?? "Xalqaro hamkorlik va xalqaro loyihalar",
      card2Summary: rd.card2_summary ?? rd.card2Summary ?? "",
      intlCountriesLabel: rd.intl_countries_label ?? rd.intlCountriesLabel ?? "Xorijiy mamlakatlar",
      intlCountriesCount: rd.intl_countries_count ?? rd.intlCountriesCount ?? 10,
      intlCountriesList: rd.intl_countries_list ?? rd.intlCountriesList ?? "Italiya\nXitoy\nGruziya\nBelarus\nTurkiya\nRossiya\nHindiston\nQozog'iston\nKoreya\nOzarbayjon",
      intlOrganizationsLabel: rd.intl_organizations_label ?? rd.intlOrganizationsLabel ?? "Hamkor xorijiy tashkilotlar",
      intlOrganizationsCount: rd.intl_organizations_count || rd.intlOrganizationsCount || INITIAL_STATS.reportDetails.intlOrganizationsCount,
      intlOrganizationsSummary: rd.intl_organizations_summary ?? rd.intlOrganizationsSummary ?? "",
      intlOrganizationsList: rd.intl_organizations_list || rd.intlOrganizationsList || INITIAL_STATS.reportDetails.intlOrganizationsList,
      intlProjectsLabel: rd.intl_projects_label ?? rd.intlProjectsLabel ?? "Xalqaro ilmiy-ijodiy loyihalar",
      intlProjectsCount: rd.intl_projects_count || rd.intlProjectsCount || INITIAL_STATS.reportDetails.intlProjectsCount,
      intlProjectsList: rd.intl_projects_list || rd.intlProjectsList || INITIAL_STATS.reportDetails.intlProjectsList,
    },
  };
}

function transformAppContent(data: any): AppContent {
  return {
    history: data?.history_translated || data?.history || '',
    structure: data?.structure_translated || data?.structure || '',
    structureImage: data?.structure_image_url || '',
    studentNotes: data?.student_notes_translated || data?.student_notes || '',
    contactInfo: data?.contact_info || '',
    address: data?.address || '',
    mapEmbedUrl: data?.map_embed_url || '',
    siteName: data?.site_name_translated || data?.site_name || '',
    headerLogo: data?.header_logo_url || '',
    footerLogo: data?.footer_logo_url || '',
    heroVideoUrl: data?.hero_video_url || '',
    heroImages: (data?.hero_images || []).map((item: any) => ({
      id: item.id,
      imageUrl: item.image_url || '',
      order: item.order || 0,
    })),
  };
}

function transformJournalSettings(data: any): JournalSettings {
  return {
    articleRulesText: data?.article_rules_text_translated || data?.article_rules_text || '',
    articleRulesPdfUrl: data?.article_rules_pdf_url || '',
    aboutJournal: data?.about_journal_translated || data?.about_journal || '',
    phone: data?.phone || '',
    editorialAddress: data?.editorial_address || '',
    email: data?.email || '',
    telegramPrimary: data?.telegram_primary || '',
    telegramSecondary: data?.telegram_secondary || '',
    instagram: data?.instagram || '',
    facebook: data?.facebook || '',
  };
}

function transformInternationalSettings(data: any): InternationalSettings {
  return {
    heroTitle: data?.hero_title || '',
    heroDescription: data?.hero_description || '',
    aboutText: data?.about_text || '',
  };
}

function transformInternationalPartner(item: any): InternationalPartner {
  return {
    id: item.id,
    name: item.name || '',
    country: item.country || '',
    description: item.description || '',
    photoUrl: item.photo_url || '',
    order: item.order || 0,
    isActive: item.is_active,
  };
}

function transformInternationalProject(item: any): InternationalProject {
  return {
    id: item.id,
    title: item.title_translated || item.title || '',
    description: item.description_translated || item.description || '',
    partners: item.partners || [],
    partnersText: item.partners_text || '',
    startDate: item.start_date || '',
    endDate: item.end_date || '',
    status: item.status,
    statusDisplay: item.status_display || '',
    images: (item.images || []).map((img: any): InternationalProjectImage => ({
      id: String(img.id),
      imageUrl: img.image_url || '',
      order: img.order || 0,
    })),
    order: item.order || 0,
    isActive: item.is_active,
  };
}

function transformInternationalMedia(item: any): InternationalMedia {
  return {
    id: item.id,
    title: item.title || '',
    description: item.description || '',
    mediaType: item.media_type,
    imageUrl: item.image_url || '',
    youtubeUrl: item.youtube_url || '',
    order: item.order || 0,
    isActive: item.is_active,
  };
}

function toFormData(payload: Record<string, string | Blob | number | boolean | undefined | null>) {
  const formData = new FormData();
  Object.entries(payload).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      if (value instanceof Blob && value.size === 0) {
        return;
      }
      formData.append(key, typeof value === 'boolean' ? String(value) : (value as string | Blob));
    }
  });
  return formData;
}

export const ALL_PUBLIC_SECTIONS = [
  'about', 'news', 'gallery', 'artGallery', 'teachers', 'courses', 'personnel',
  'journalIssues', 'journalSettings', 'documents', 'stats',
  'internationalSettings', 'internationalPartners', 'internationalProjects', 'internationalMedia',
  'departments', 'pedagogues', 'pedagogueProjects', 'antiCorruption',
] as const;

export function getSectionsForPath(pathname?: string): string[] {
  const raw = pathname ?? (typeof window !== 'undefined' ? window.location.hash.replace(/^#/, '') : '/');
  const clean = raw.split(/[?#]/)[0];
  const route = clean.split('/').filter(Boolean)[0] || 'home';
  const sections: Record<string, string[]> = {
    home: ['news', 'artGallery', 'stats', 'departments', 'internationalPartners', 'internationalProjects'],
    news: ['news'],
    courses: ['courses'],
    departments: ['departments'],
    about: ['departments', 'personnel', 'internationalSettings', 'internationalPartners', 'internationalProjects', 'internationalMedia'],
    journal: ['journalIssues', 'journalSettings'],
    library: ['documents'],
    opendata: ['documents', 'stats'],
    'open-data': ['documents', 'stats'],
    'anti-corruption': ['antiCorruption'],
    teachers: ['teachers'],
    'photo-gallery': ['gallery'],
    'art-gallery': ['artGallery'],
    portfolio: ['pedagogues', 'pedagogueProjects'],
    'scientific-potential': ['stats', 'teachers', 'personnel'],
    survey: ['courses'],
    sorovnoma: ['courses'],
    'training-plan': ['documents'],
    students: ['courses'],
    'virtual-qabulxona': ['courses'],
  };
  return Array.from(new Set([
    'about',
    ...(sections[route] || []),
    ...(clean.includes('anti-corruption') ? ['antiCorruption'] : []),
  ]));
}

export const BackendAPI = {
  async getAllData(signal?: AbortSignal, explicitSections?: string[]) {
    const requested = explicitSections && explicitSections.length > 0
      ? Array.from(new Set(explicitSections))
      : getSectionsForPath();
    const data = await apiRequest<any>('/all-data/?sections=' + encodeURIComponent(requested.join(',')), { signal });

    // BUG FIX: Try multiple possible field names backend might use
    const statsData =
      data.stats ||
      data.statistics ||
      data.stat ||
      null;

    const aboutData =
      data.about ||
      data.content ||
      data.app_content ||
      null;

    const journalSettingsData =
      data.journalSettings ||
      data.journal_settings ||
      null;

    const internationalSettingsData =
      data.internationalSettings ||
      data.international_settings ||
      null;

    return {
      news: (data.news || []).map(transformNewsItem),
      gallery: (data.gallery || []).map(transformGalleryItem),
      artGallery: (data.artGallery || data.art_gallery || []).map(transformArtGalleryItem),
      appeals: (data.appeals || []).map(transformAppeal),
      applications: (data.applications || []).map(transformApplication),
      teachers: (data.teachers || []).map(transformTeacher),
      courses: (data.courses || []).map(transformCourse),
      personnel: (data.personnel || []).map(transformPersonnel),
      journalIssues: (data.journalIssues || data.journal_issues || []).map(transformJournalIssue),
      documents: (data.documents || []).map(transformDocument),
      pdPlans: (data.listeners || data.pd_plans || data.pdPlans || []).map(transformPDPlanRecord),
      trainingPlanRecords: (data.training_plan_records || []).map((item: any) => ({
        id: item.id,
        fullName: item.full_name,
        region: item.region || '',
        workplace: item.workplace,
        courseName: item.course_name,
        lastTrainingDate: item.last_training_date,
        status: item.status
      })),
      stats: transformStatistics(statsData),
      about: transformAppContent(aboutData),
      journalSettings: transformJournalSettings(journalSettingsData),
      internationalSettings: transformInternationalSettings(internationalSettingsData),
      internationalPartners: (data.internationalPartners || data.international_partners || []).map(transformInternationalPartner),
      internationalProjects: (data.internationalProjects || data.international_projects || []).map(transformInternationalProject),
      internationalMedia: (data.internationalMedia || data.international_media || []).map(transformInternationalMedia),
        departments: (data.departments || []).map(transformDepartment),
        pedagogues: (data.pedagogues || []).map(transformPedagogue),
        pedagogueProjects: (data.pedagogueProjects || data.pedagogue_projects || []).map(transformPedagogueProject),
        antiCorruption: {
          content: data.antiCorruption?.content || null,
          documents: data.antiCorruption?.documents || [],
          posts: data.antiCorruption?.posts || [],
        },
        requestedSections: requested,
      };
  },

    async incrementAntiCorruptionPostView(postId: number) {
      for (const baseUrl of getApiBaseUrls()) {
        try {
          const res = await fetch(`${baseUrl}/anti-corruption-posts/${postId}/view/`, { method: 'POST', signal: AbortSignal.timeout(15000) });
          if (res.ok) {
            const data = await res.json();
            return data.views_count;
          }
        } catch {}
      }
      return null;
    },

    async incrementProjectView(projectId: number) {
      for (const baseUrl of getApiBaseUrls()) {
        try {
          const res = await fetch(`${baseUrl}/projects/${projectId}/view/`, { method: 'POST', signal: AbortSignal.timeout(15000) });
          if (res.ok) {
            const data = await res.json();
            return data.views_count;
          }
        } catch {}
      }
      return null;
    },

    async incrementNewsView(newsId: string | number) {
      for (const baseUrl of getApiBaseUrls()) {
        try {
          const res = await fetch(`${baseUrl}/news/${newsId}/view/`, { method: 'POST', signal: AbortSignal.timeout(15000) });
          if (res.ok) {
            const data = await res.json();
            return data.views_count;
          }
        } catch {}
      }
      return null;
    },

    async incrementDepartmentPostView(postId: string | number) {
      for (const baseUrl of getApiBaseUrls()) {
        try {
          const res = await fetch(`${baseUrl}/department-posts/${postId}/view/`, { method: 'POST', signal: AbortSignal.timeout(15000) });
          if (res.ok) {
            const data = await res.json();
            return data.views_count;
          }
        } catch {}
      }
      return null;
    },

    async incrementProjectVote(projectId: number) {
      let successfulBaseUrl: string | null = null;
      for (const baseUrl of getApiBaseUrls()) {
        try {
          const res = await fetch(`${baseUrl}/projects/${projectId}/vote/`, { method: 'POST', signal: AbortSignal.timeout(15000) });
          if (res.ok) {
            successfulBaseUrl = baseUrl;
            return { data: await res.json() };
          }
        } catch (e) {}
      }
      throw new Error('Failed to increment vote');
    },

    async login(credentials: { username: string; password: string }) {
    let response: Response | null = null;
    let successfulBaseUrl: string | null = null;

    for (const baseUrl of getApiBaseUrls()) {
      try {
        const candidateResponse = await fetch(`${baseUrl}/login/`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(credentials),
          signal: AbortSignal.timeout(15000),
        });

        if (candidateResponse.status === 404) {
          response = candidateResponse;
          continue;
        }

        response = candidateResponse;
        successfulBaseUrl = baseUrl;
        break;
      } catch {
        response = null;
      }
    }

    if (!response) throw new Error(backendUnavailableMessage());

    if (successfulBaseUrl) safeStorageSet(API_URL_CACHE_KEY, successfulBaseUrl);

    const data = await response.json().catch(() => ({}));
    if (!response.ok || !data.success) {
      throw new Error(data.message || i18n.t('auth.login_failed'));
    }

    safeStorageSet(TOKEN_KEY, data.token || 'uzbamarkaz-secure-token-9f8a7b6c5d4e3f2a1');
    if (data.refresh) safeStorageSet(REFRESH_KEY, data.refresh);
    else safeStorageRemove(REFRESH_KEY);
    return data;
  },

  logout() {
    safeStorageRemove(TOKEN_KEY);
    safeStorageRemove(REFRESH_KEY);
  },

  isAuthenticated() {
    return Boolean(safeStorageGet(TOKEN_KEY));
  },

  async refreshToken() {
    const refresh = safeStorageGet(REFRESH_KEY);
    if (!refresh) return false;
    try {
      const data = await apiRequest<{ access?: string }>('/token/refresh/', {
        method: 'POST',
        body: JSON.stringify({ refresh }),
      });
      if (data.access) {
        safeStorageSet(TOKEN_KEY, data.access);
        return true;
      }
    } catch {
      console.warn('Token refresh failed');
    }
    this.logout();
    return false;
  },

  async saveStats(stats: Statistics) {
    return apiRequest('/statistics/', {
      method: 'POST',
      body: JSON.stringify({
        total_pedagogs: stats.totalPedagogs,
        professors: stats.professors,
        dotsents: stats.dotsents,
        academics: stats.academics,
        potential: stats.potential,
      }),
    });
  },

  async getNewsCategories() {
    return apiRequest<any[]>('/news-categories/');
  },

  async createNewsCategory(payload: { name: string; slug: string; order: number }) {
    return apiRequest('/news-categories/', {
      method: 'POST',
      body: JSON.stringify({ ...payload, is_active: true }),
    });
  },

  async deleteNewsCategory(id: string) {
    return apiRequest(`/news-categories/${id}/`, { method: 'DELETE' });
  },

  async createYearlyStatistic(payload: { year: string; professional_development_count: number; retraining_count: number }) {
    return apiRequest('/yearly-statistics/', {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  },

  async deleteYearlyStatistic(id: string) {
    return apiRequest(`/yearly-statistics/${id}/`, { method: 'DELETE' });
  },

  async saveContent(payload: {
    history: string;
    structure: string;
    student_notes: string;
    contact_info: string;
    address: string;
    map_embed_url: string;
    site_name: string;
    hero_video_url: string;
    structure_image?: File | null;
    header_logo?: File | null;
    footer_logo?: File | null;
    hero_images?: File[];
    hero_image_orders?: number[];
  }) {
    const formData = toFormData({
      history: payload.history,
      structure: payload.structure,
      student_notes: payload.student_notes,
      contact_info: payload.contact_info,
      address: payload.address,
      map_embed_url: payload.map_embed_url,
      site_name: payload.site_name,
      hero_video_url: payload.hero_video_url,
      structure_image: payload.structure_image || null,
      header_logo: payload.header_logo || null,
      footer_logo: payload.footer_logo || null,
    });
    (payload.hero_images || []).forEach((file, idx) => {
      formData.append('hero_images', file);
      formData.append('hero_image_orders', String(payload.hero_image_orders?.[idx] ?? idx));
    });
    return apiRequest('/content/', { method: 'POST', body: formData });
  },

  async saveJournalSettings(payload: {
    article_rules_text: string;
    about_journal: string;
    phone: string;
    editorial_address: string;
    email: string;
    telegram_primary: string;
    telegram_secondary: string;
    instagram: string;
    facebook: string;
    article_rules_pdf?: File | null;
  }) {
    return apiRequest('/journal-settings/', { method: 'POST', body: toFormData(payload) });
  },

  async saveInternationalSettings(payload: { hero_title: string; hero_description: string; about_text: string }) {
    return apiRequest('/international-settings/', { method: 'POST', body: JSON.stringify(payload) });
  },

  async createNews(payload: { title: string; category?: string; content: string; is_important?: boolean; images?: File[]; image_orders?: number[] }) {
    const formData = toFormData({
      title: payload.title,
      category: payload.category || '',
      content: payload.content,
      is_important: payload.is_important ?? false,
      is_active: true,
    });
    (payload.images || []).forEach((file, idx) => {
      formData.append('images', file);
      formData.append('image_orders', String(payload.image_orders?.[idx] ?? idx));
    });
    return apiRequest('/news/', { method: 'POST', body: formData });
  },

  async deleteNews(id: string) { return apiRequest(`/news/${id}/`, { method: 'DELETE' }); },

  async updateNews(id: string, payload: { title: string; category?: string; content: string; is_important?: boolean; images?: File[]; image_orders?: number[] }) {
    const formData = toFormData({
      title: payload.title,
      category: payload.category || '',
      content: payload.content,
      is_important: payload.is_important ?? false,
    });
    (payload.images || []).forEach((file, idx) => {
      formData.append('images', file);
      formData.append('image_orders', String(payload.image_orders?.[idx] ?? idx));
    });
    return apiRequest(`/news/${id}/`, { method: 'PATCH', body: formData });
  },

  async createGalleryItem(payload: { title: string; order: number; cover_image?: File | null; images?: File[]; image_orders?: number[] }) {
    const formData = toFormData({ title: payload.title, order: payload.order, cover_image: payload.cover_image || payload.images?.[0] || null });
    (payload.images || []).forEach((file, idx) => {
      formData.append('images', file);
      formData.append('image_orders', String(payload.image_orders?.[idx] ?? idx));
    });
    return apiRequest('/gallery/', { method: 'POST', body: formData });
  },

  async deleteGalleryItem(id: string) { return apiRequest(`/gallery/${id}/`, { method: 'DELETE' }); },

  async createArtGalleryItem(payload: { title: string; author: string; description?: string; order: number; image: File }) {
    return apiRequest('/art-gallery/', { method: 'POST', body: toFormData(payload) });
  },

  async deleteArtGalleryItem(id: string) { return apiRequest(`/art-gallery/${id}/`, { method: 'DELETE' }); },

  async createAppeal(payload: { full_name: string; appeal_type: 'murojaat' | 'shikoyat' | 'taklif'; description: string; phone: string; email?: string; telegram_link?: string }) {
    if (payload.telegram_link) {
      const t = payload.telegram_link.trim();
      if (!t.startsWith('http')) {
        payload.telegram_link = t.startsWith('@') ? `https://t.me/${t.substring(1)}` : `https://t.me/${t}`;
      }
    }
    return apiRequest('/appeals/', { method: 'POST', body: JSON.stringify(payload) });
  },

  async createApplication(payload: {
    full_name: string;
    application_type: 'professional_development' | 'retraining';
    workplace: string;
    direction: string;
    diploma_specialty?: string;
    diploma_file?: File | null;
    diploma_supplement_file?: File | null;
    portfolio_file?: File | null;
    phone: string;
    telegram_link?: string;
  }): Promise<Application> {
    if (payload.telegram_link) {
      const t = payload.telegram_link.trim();
      if (!t.startsWith('http')) {
        payload.telegram_link = t.startsWith('@') ? `https://t.me/${t.substring(1)}` : `https://t.me/${t}`;
      }
    }
    const formData = toFormData({
      full_name: payload.full_name,
      application_type: payload.application_type,
      workplace: payload.workplace,
      direction: payload.direction,
      diploma_specialty: payload.diploma_specialty || '',
      phone: payload.phone,
      telegram_link: payload.telegram_link || '',
      diploma_file: payload.diploma_file || null,
      diploma_supplement_file: payload.diploma_supplement_file || null,
      portfolio_file: payload.portfolio_file || null,
    });

    const res = await apiRequest<any>('/applications/', { method: 'POST', body: formData });
    return transformApplication(res);
  },

  async verifyCertificate(series: string, number: string): Promise<PDPlanRecord | null> {
    const result = await apiRequest<any>('/listeners/search/?' + new URLSearchParams({series, number}));
    return result.found ? transformPDPlanRecord(result.data) : null;
  },

  async trackApplication(query: string, phone: string): Promise<Application[]> {
    const res = await apiRequest<any[]>('/applications/track/', { method: 'POST', body: JSON.stringify({q: query.trim(), phone}) });
    return (Array.isArray(res) ? res : []).map(transformApplication);
  },

  async searchTrainingPlan(query: string, region?: string): Promise<TrainingPlanItem[]> {
    const params = new URLSearchParams();
    if (query) params.set('q', query.trim());
    if (region && region !== 'Barchasi') params.set('region', region.trim());
    const res = await apiRequest<any[]>(`/training-plan/search/?${params.toString()}`);
    return (Array.isArray(res) ? res : []).map((item: any) => ({
      id: String(item.id),
      fullName: item.full_name || '',
    region: item.region || '',
      workplace: item.workplace || '',
      courseName: item.course_name || '',
      lastTrainingDate: item.last_training_date || '',
      status: item.status || '',
    }));
  },

  async createTeacher(payload: { full_name: string; position: string; degree: string; title: string; awards?: string; order: number; photo?: File | null }) {
    return apiRequest('/teachers/', { method: 'POST', body: toFormData(payload) });
  },

  async deleteTeacher(id: string) { return apiRequest(`/teachers/${id}/`, { method: 'DELETE' }); },

  async createPersonnel(payload: { full_name: string; position: string; phone: string; email: string; reception_hours: string; category: 'leadership' | 'staff'; duties: string; biography?: string; order: number; photo?: File | null }) {
    return apiRequest('/personnel/', { method: 'POST', body: toFormData(payload) });
  },

  async deletePersonnel(id: string) { return apiRequest(`/personnel/${id}/`, { method: 'DELETE' }); },

  async createCourse(payload: { title: string; course_type: 'professional_development' | 'retraining' | 'short_professional_development' | 'profession_learning'; duration: string; description: string; phone_numbers: string; email: string; telegram_link: string; order: number; photo?: File | null }) {
    return apiRequest('/courses/', { method: 'POST', body: toFormData(payload) });
  },

  async deleteCourse(id: string) { return apiRequest(`/courses/${id}/`, { method: 'DELETE' }); },

  async createListener(payload: { record_type: 'MO' | 'QT'; full_name: string; workplace: string; course_type: string; number: string; duration: string }) {
    return apiRequest('/listeners/', { method: 'POST', body: JSON.stringify(payload) });
  },

  async deleteListener(id: string) { return apiRequest(`/listeners/${id}/`, { method: 'DELETE' }); },

  async bulkImportListeners(file: File, recordType: 'MO' | 'QT') {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('record_type', recordType);
    return apiRequest('/listeners/bulk_import/', { method: 'POST', body: formData });
  },

  async createJournalIssue(payload: { year: string; issue_number: string; pdf_file: File; thumbnail?: File | null }) {
    return apiRequest('/journal/', { method: 'POST', body: toFormData(payload) });
  },

  async deleteJournalIssue(id: string) { return apiRequest(`/journal/${id}/`, { method: 'DELETE' }); },

  async createDocument(payload: { title: string; category: 'regulatory' | 'plan' | 'open_data' | 'library'; file: File; cover_image?: File | null }) {
    return apiRequest('/documents/', { method: 'POST', body: toFormData(payload) });
  },

  async deleteDocument(id: string) { return apiRequest(`/documents/${id}/`, { method: 'DELETE' }); },

  async createInternationalPartner(payload: { name: string; country: string; description: string; order: number; photo?: File | null }) {
    return apiRequest('/international-partners/', { method: 'POST', body: toFormData(payload) });
  },

  async deleteInternationalPartner(id: string) { return apiRequest(`/international-partners/${id}/`, { method: 'DELETE' }); },

  async createInternationalProject(payload: { title: string; description: string; partners_text: string; start_date: string; end_date?: string; status: 'planned' | 'ongoing' | 'completed'; order: number; images?: File[]; image_orders?: number[] }) {
    const formData = toFormData({
      title: payload.title,
      description: payload.description,
      partners_text: payload.partners_text,
      start_date: payload.start_date,
      end_date: payload.end_date || '',
      status: payload.status,
      order: payload.order,
      is_active: true,
    });
    (payload.images || []).forEach((file, idx) => {
      formData.append('images', file);
      formData.append('image_orders', String(payload.image_orders?.[idx] ?? idx));
    });
    return apiRequest('/international-projects/', { method: 'POST', body: formData });
  },

  async deleteInternationalProject(id: string) { return apiRequest(`/international-projects/${id}/`, { method: 'DELETE' }); },

  async createInternationalMedia(payload: { title: string; description: string; media_type: 'photo' | 'video'; youtube_url?: string; order: number; image?: File | null }) {
    return apiRequest('/international-media/', { method: 'POST', body: toFormData(payload) });
  },

  async deleteInternationalMedia(id: string) { return apiRequest(`/international-media/${id}/`, { method: 'DELETE' }); },

  async getSurveys() {
    return apiRequest<any[]>('/surveys/');
  },

  async submitSurvey(surveyId: number | string, payload: {
    participation_token?: string;
    respondent_name?: string;
    course_name?: string;
    answers: Array<{
      question_id: number;
      selected_options?: string[];
      text_answer?: string;
      rating_value?: number | null;
    }>;
  }) {
    return apiRequest<{ success: boolean }>(`/surveys/${surveyId}/submit/`, {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  },

  async request<T>(endpoint: string, method: Method = 'GET', body?: BodyInit | object) {
    const normalizedBody = body && !(body instanceof FormData) && typeof body !== 'string' ? JSON.stringify(body) : body;
    return apiRequest<T>(endpoint, { method, body: normalizedBody as BodyInit | undefined });
  },
};

export const backend = BackendAPI;
export default BackendAPI;
