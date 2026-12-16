// News with inline images
export interface NewsImage {
  id: string;
  imageUrl: string;
  order: number;
}

export interface NewsItem {
  title_translated?: string;
  content_translated?: string;
  id: string;
  title: string;
  category?: string;
  categoryId?: string;
  content: string;
  date: string;
  image: string; // First image URL for backwards compatibility
  images?: NewsImage[]; // All images
  isImportant?: boolean;
  isActive?: boolean;
  externalLink?: string;
  videoUrl?: string;
  views_count?: number;
}

// Gallery image (single image in album)
export interface GalleryImage {
  id: string;
  imageUrl: string;
  order: number;
}

// Gallery album with multiple images
export interface GalleryItem {
  id: string;
  title: string;
  coverImageUrl: string;
  images: GalleryImage[];
  order: number;
  isActive?: boolean;
}

export interface ArtGalleryItem {
  id: string;
  imageUrl: string;
  title: string;
  author: string;
  description?: string;
  createdAt?: string;
  order: number;
  isActive?: boolean;
}

export interface Appeal {
  id: string;
  fullName: string;
  region: string;
  appealType: 'murojaat' | 'shikoyat' | 'taklif';
  appealTypeDisplay?: string;
  description: string;
  phone: string;
  email?: string;
  telegramLink?: string;
  createdAt?: string;
}

export interface Application {
  id: string;
  applicationNumber?: string;
  fullName: string;
  region: string;
  applicationType: 'professional_development' | 'retraining';
  applicationTypeDisplay?: string;
  workplace: string;
  direction: string;
  diplomaSpecialty?: string;
  diplomaFileUrl?: string;
  diplomaSupplementFileUrl?: string;
  portfolioFileUrl?: string;
  phone: string;
  telegramLink?: string;
  status?: 'pending' | 'in_progress' | 'commission_review' | 'creative_exam' | 'resolved' | 'conditional_accepted' | 'rejected' | 'appeal';
  statusDisplay?: string;
  decisionType?: 'pending' | 'direct_match' | 'compatible' | 'conditional' | 'incompatible';
  decisionTypeDisplay?: string;
  scoreSubjects?: number;
  scoreCompetencies?: number;
  scoreCreative?: number;
  scoreQualification?: number;
  scoreCredits?: number;
  scoreExperience?: number;
  scorePortfolio?: number;
  totalScore?: number;
  adminNote?: string;
  createdAt?: string;
  updatedAt?: string;
}

// Teacher without URL fields
export interface Teacher {
  id: string;
  fullName: string;
  region: string;
  position: string;
  position_translated?: string;
  degree: string;
  degree_translated?: string;
  title: string;
  title_translated?: string;
  awards?: string;
  awards_translated?: string;
  biography?: string;
  biography_translated?: string;
  photoUrl?: string;
}

export interface Course {
  id: string;
  title: string;
  type: 'retraining' | 'professional_development' | 'short_professional_development' | 'profession_learning';
  typeDisplay?: string;
  duration?: string;
  description?: string;
  phoneNumbers?: string;
  email?: string;
  telegramLink?: string;
  photoUrl?: string;
}

export interface Personnel {
  id: string;
  fullName: string;
  region?: string;
  position: string;
  position_ru?: string;
  position_en?: string;
  position_translated?: string;
  phone: string;
  email?: string;
  receptionHours: string;
  photoUrl?: string;
  category: 'leadership' | 'staff';
  duties?: string;
  duties_ru?: string;
  duties_en?: string;
  duties_translated?: string;
  biography?: string;
  biography_ru?: string;
  biography_en?: string;
  biography_translated?: string;
}

// Journal without title and description
export interface JournalIssue {
  id: string;
  year: string;
  issueNumber?: string;
  pdfUrl: string;
  thumbnailUrl?: string;
}

// Document simplified
export interface Document {
  id: string;
  title: string;
  category: 'regulatory' | 'plan' | 'open_data' | 'library';
  fileUrl: string;
  coverImageUrl?: string;
  date: string;
}

// Listener with MO/QT types (replacing separate Certificate)
export interface PDPlanRecord {
  id: string;
  recordType: 'MO' | 'QT'; // MO - Malaka oshirish, QT - Qayta tayyorlash
  fullName: string;
  region: string;
  workplace: string; // Ish joyi
  courseType: string; // Yo'nalish
  series: string; // Seriya
  number: string; // Raqam
  duration: string; // O'qish muddati (davri)
  isVerified?: boolean;
}

export interface Statistics {
  totalPedagogs: number;
  professors: number;
  dotsents: number;
  academics: number;
  potential: number;
  studentsCount: { year: string; count: number; retraining: number }[];
  retrainingCount: { year: string; count: number }[];
  reportDetails?: {
    sectionBadge?: string;
    sectionTitle?: string;
    card1Badge?: string;
    card1Title?: string;
    card1Summary?: string;
    moTotalLabel?: string;
    moTotal: number;
    completedMoCount?: number;
    moHigherEduLabel?: string;
    moHigherEdu: number;
    moCultureMinistryLabel?: string;
    moCultureMinistry: number;
    moArtAcademyLabel?: string;
    moArtAcademy: number;
    moShortCoursesLabel?: string;
    moShortCourses: number;
    qtTotalLabel?: string;
    qtTotal: number;
    qtPaintingLabel?: string;
    qtPainting: number;
    qtEmbroideryLabel?: string;
    qtEmbroidery: number;
    qtGoldEmbroideryLabel?: string;
    qtGoldEmbroidery: number;
    card2Badge?: string;
    card2Title?: string;
    card2Summary?: string;
    intlCountriesLabel?: string;
    intlCountriesCount: number;
    intlCountriesList: string;
    intlOrganizationsLabel?: string;
    intlOrganizationsCount: number;
    intlOrganizationsSummary?: string;
    intlOrganizationsList: string;
    intlProjectsLabel?: string;
    intlProjectsCount: number;
    intlProjectsList: string;
  };
}

export interface AppContent {
  history: string;
  structure: string;
  structureImage: string;
  studentNotes?: string;
  contactInfo?: string;
  address?: string;
  mapEmbedUrl?: string;
  siteName?: string;
  headerLogo?: string;
  footerLogo?: string;
  heroVideoUrl?: string;
  heroImages?: { id: string; imageUrl: string; order: number }[];
}

export interface JournalSettings {
  articleRulesText: string;
  articleRulesPdfUrl?: string;
  aboutJournal: string;
  phone?: string;
  editorialAddress?: string;
  email?: string;
  telegramPrimary?: string;
  telegramSecondary?: string;
  instagram?: string;
  facebook?: string;
}

export interface InternationalSettings {
  heroTitle: string;
  heroDescription: string;
  aboutText: string;
}

export interface InternationalPartner {
  id: string;
  name: string;
  country: string;
  description: string;
  photoUrl?: string;
  order: number;
  isActive?: boolean;
}

export interface InternationalProjectImage {
  id: string;
  imageUrl: string;
  order: number;
}

export interface InternationalProject {
  id: string;
  title: string;
  description: string;
  partners: string[];
  partnersText: string;
  startDate: string;
  endDate?: string;
  status: 'planned' | 'ongoing' | 'completed';
  statusDisplay?: string;
  images: InternationalProjectImage[];
  order: number;
  isActive?: boolean;
}

export interface InternationalMedia {
  id: string;
  title: string;
  description: string;
  mediaType: 'photo' | 'video';
  imageUrl?: string;
  youtubeUrl?: string;
  order: number;
  isActive?: boolean;
}

export interface DepartmentTask {
  id: number;
  department: number;
  title: string;
  title_ru?: string;
  title_en?: string;
  task_text: string;
  task_text_ru?: string;
  task_text_en?: string;
  order: number;
}


export interface DepartmentImage {
  id: number;
  image: string;
  image_url?: string;
  order: number;
}

export interface DepartmentVideo {
  id: number;
  video_url: string;
  order: number;
}

export interface DepartmentPostImage {
  id: number;
  image?: string;
  image_url?: string;
  video?: string;
  video_url?: string;
}

export interface DepartmentPost {
  id: number;
  title: string;
  title_ru?: string;
  title_en?: string;
  content: string;
  content_ru?: string;
  content_en?: string;
  image?: string;
  image_url?: string;
  video?: string;
  video_url?: string;
  date: string;
  views_count: number;
  images?: DepartmentPostImage[];
}

export interface Department {
  tasks?: string;
  tasks_ru?: string;
  tasks_en?: string;
  detail_image?: string;
  detail_video_url?: string;
  id: number;
  name: string;
  name_ru?: string;
  name_en?: string;
  icon_name?: string;
  color_classes?: string;
  description: string;
  description_ru?: string;
  description_en?: string;
  detail_text: string;
  detail_text_ru?: string;
  detail_text_en?: string;
  order: number;
  department_posts?: DepartmentPost[];
  department_tasks?: DepartmentTask[];
  images?: DepartmentImage[];
  videos?: DepartmentVideo[];
}

export interface PedagogueProjectImage {
  id: number;
  image: string;
  project: number;
}

export interface PedagogueProject {
  id: number;
  title: string;
  title_ru?: string;
  title_en?: string;
  description?: string;
  description_ru?: string;
  description_en?: string;
  views_count: number;
  votes_count: number;
  images: PedagogueProjectImage[];
  pedagogue: number;
  pedagogue_name?: string;
}

export interface Pedagogue {
  id: number;
  full_name: string;
  full_name_ru?: string;
  full_name_en?: string;
  bio: string;
  bio_ru?: string;
  bio_en?: string;
  image?: string;
  projects: PedagogueProject[];
  order: number;
}
export interface TrainingPlanItem {
  id: string;
  fullName: string;
  region: string;
  workplace: string;
  courseName: string;
  lastTrainingDate: string;
  status: string;
  attendanceStatus?: 'planned' | 'completed' | 'moved' | 'excused_absent' | 'unexcused_absent' | string;
  statusLabel?: string;
  movedToYear?: number | null;
  movedToMonth?: string;
  certificateNumber?: string;
  statusNote?: string;
}

export interface AntiCorruptionDocument {
  id: number;
  title: string;
  title_ru?: string;
  title_en?: string;
  category: 'law' | 'internal' | 'report' | 'memo' | string;
  document_number?: string;
  date?: string;
  file?: string;
  file_url?: string;
  external_url?: string;
  description?: string;
  description_ru?: string;
  description_en?: string;
  content?: string;
  content_ru?: string;
  content_en?: string;
  order?: number;
  is_active?: boolean;
}

export interface AntiCorruptionContent {
  id?: number;
  title: string;
  title_ru?: string;
  title_en?: string;
  intro_text: string;
  intro_text_ru?: string;
  intro_text_en?: string;
  policy_goals?: string;
  policy_goals_ru?: string;
  policy_goals_en?: string;
  hotline_phone: string;
  agency_hotline: string;
  telegram_bot?: string;
  email?: string;
  officer_name?: string;
  officer_name_ru?: string;
  officer_name_en?: string;
  officer_position?: string;
  officer_position_ru?: string;
  officer_position_en?: string;
  officer_phone?: string;
  officer_photo?: string;
  officer_photo_url?: string;
  reception_hours?: string;
}

export interface AntiCorruptionPostImage {
  id: number;
  image: string;
  image_url: string;
  caption?: string;
  order?: number;
}

export interface AntiCorruptionPost {
  date?: string;
  id: number;
  title: string;
  title_ru?: string;
  title_en?: string;
  slug?: string;
  content: string;
  content_ru?: string;
  content_en?: string;
  image?: string;
  image_url?: string;
  images?: AntiCorruptionPostImage[];
  event_date: string;
  views_count: number;
  is_published?: boolean;
  order?: number;
  created_at?: string;
}

export interface AntiCorruptionData {
  content: AntiCorruptionContent;
  documents: AntiCorruptionDocument[];
  posts: AntiCorruptionPost[];
}
