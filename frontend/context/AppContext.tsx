import React, { createContext, useCallback, useContext, useEffect, useState, useRef } from 'react';
import { useTranslation } from 'react-i18next';
import { TrainingPlanItem,
  AppContent,
  Appeal,
  Application,
  ArtGalleryItem,
  Course,
  Document,
  GalleryItem,
  InternationalMedia,
  InternationalPartner,
  InternationalProject,
  InternationalSettings,
  JournalIssue,
  JournalSettings,
  NewsItem,
  PDPlanRecord,
  Personnel,
  Statistics,
  Teacher,
  Department,
  Pedagogue,
  PedagogueProject,
  AntiCorruptionData,
} from '../types';
import { BackendAPI } from '../services/backend';
import { INITIAL_STATS } from '../constants';

interface AppState {
  news: NewsItem[];
  gallery: GalleryItem[];
  artGallery: ArtGalleryItem[];
  appeals: Appeal[];
  applications: Application[];
  teachers: Teacher[];
  courses: Course[];
  personnel: Personnel[];
  journalIssues: JournalIssue[];
  documents: Document[];
  pdPlans: PDPlanRecord[];
  trainingPlanRecords: TrainingPlanItem[];
  stats: Statistics;
  aboutContent: AppContent;
  journalSettings: JournalSettings;
  internationalSettings: InternationalSettings;
  internationalPartners: InternationalPartner[];
  internationalProjects: InternationalProject[];
  internationalMedia: InternationalMedia[];
  loading: boolean;
  // BUG FIX: expose error state so UI can show a friendly message
  backendError: string | null;
  departments: Department[];
  pedagogues: Pedagogue[];
  pedagogueProjects: PedagogueProject[];
  antiCorruption: AntiCorruptionData | null;
  refreshData: () => Promise<void>;
}

const defaultAbout: AppContent = {
  history: '',
  structure: '',
  structureImage: '',
  studentNotes: '',
  contactInfo: '',
  address: '',
  mapEmbedUrl: '',
  siteName: '',
  headerLogo: '',
  footerLogo: '',
  heroVideoUrl: '',
  heroImages: [],
};

const defaultJournalSettings: JournalSettings = {
  articleRulesText: '',
  articleRulesPdfUrl: '',
  aboutJournal: '',
};

const defaultInternationalSettings: InternationalSettings = {
  heroTitle: '',
  heroDescription: '',
  aboutText: '',
};

const AppContext = createContext<AppState | undefined>(undefined);

export const AppProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { t, i18n } = useTranslation();
  const requestVersion = useRef(0);
  const [loading, setLoading] = useState(true);
  const [backendError, setBackendError] = useState<string | null>(null);
  const [news, setNews] = useState<NewsItem[]>([]);
  const [gallery, setGallery] = useState<GalleryItem[]>([]);
  const [artGallery, setArtGallery] = useState<ArtGalleryItem[]>([]);
  const [appeals, setAppeals] = useState<Appeal[]>([]);
  const [applications, setApplications] = useState<Application[]>([]);
  const [teachers, setTeachers] = useState<Teacher[]>([]);
  const [courses, setCourses] = useState<Course[]>([]);
  const [personnel, setPersonnel] = useState<Personnel[]>([]);
  const [journalIssues, setJournalIssues] = useState<JournalIssue[]>([]);
  const [documents, setDocuments] = useState<Document[]>([]);
  const [pdPlans, setPdPlans] = useState<PDPlanRecord[]>([]);
  const [trainingPlanRecords, setTrainingPlanRecords] = useState<TrainingPlanItem[]>([]);
  // BUG FIX: start with INITIAL_STATS so charts always have fallback data
  const [stats, setStats] = useState<Statistics>(INITIAL_STATS);
  const [aboutContent, setAboutContent] = useState<AppContent>(defaultAbout);
  const [journalSettings, setJournalSettings] = useState<JournalSettings>(defaultJournalSettings);
  const [internationalSettings, setInternationalSettings] = useState<InternationalSettings>(defaultInternationalSettings);
  const [internationalPartners, setInternationalPartners] = useState<InternationalPartner[]>([]);
  const [internationalProjects, setInternationalProjects] = useState<InternationalProject[]>([]);
  const [internationalMedia, setInternationalMedia] = useState<InternationalMedia[]>([]);
  const [departments, setDepartments] = useState<Department[]>([]);
  const [pedagogues, setPedagogues] = useState<Pedagogue[]>([]);
  const [pedagogueProjects, setPedagogueProjects] = useState<PedagogueProject[]>([]);
  const [antiCorruption, setAntiCorruption] = useState<AntiCorruptionData | null>(null);

  const refreshData = useCallback(async () => {
    const version = ++requestVersion.current;
    setLoading(true);
    setBackendError(null);
    try {
      const data = await BackendAPI.getAllData();
      if (version !== requestVersion.current) return;
      setNews(data.news);
      setGallery(data.gallery);
      setArtGallery(data.artGallery || []);
      setAppeals(data.appeals || []);
      setApplications(data.applications || []);
      setTeachers(data.teachers);
      setCourses(data.courses);
      setPersonnel(data.personnel);
      setJournalIssues(data.journalIssues);
      setDocuments(data.documents);
      setPdPlans(data.pdPlans);
      if (data.trainingPlanRecords) setTrainingPlanRecords(data.trainingPlanRecords);
      // BUG FIX: only update stats if backend returned real data
      if (data.stats && (data.stats.totalPedagogs > 0 || data.stats.studentsCount.length > 0)) {
        setStats(data.stats);
      }
      setAboutContent(data.about);
      setJournalSettings(data.journalSettings);
      setInternationalSettings(data.internationalSettings);
      setInternationalPartners(data.internationalPartners);
      setInternationalProjects(data.internationalProjects);
      setInternationalMedia(data.internationalMedia);
      setDepartments(data.departments || []);
      setPedagogues(data.pedagogues || []);
      setPedagogueProjects(data.pedagogueProjects || []);
      if (data.antiCorruption) setAntiCorruption(data.antiCorruption);
    } catch (error) {
      if (version !== requestVersion.current) return;
      const msg = error instanceof Error ? error.message : t('error.load_failed');
      console.error("Backend xatosi:", msg);
      // BUG FIX: store error but don't crash — keep existing/default data visible
      setBackendError(msg);
    } finally {
      if (version === requestVersion.current) setLoading(false);
    }
  }, [t]);

  useEffect(() => {
    refreshData();
    let route = window.location.hash.split('?')[0];
    const onRoute = () => {
      const next = window.location.hash.split('?')[0];
      if (next !== route) { route = next; refreshData(); }
    };
    window.addEventListener('hashchange', onRoute);
    return () => { window.removeEventListener('hashchange', onRoute); requestVersion.current++; };
  }, [i18n.language, refreshData]);

  // BUG FIX: Don't block render waiting for backend — show skeleton only on very first load
  // when there's literally nothing to show yet
  if (loading && news.length === 0 && gallery.length === 0 && !backendError) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-900 text-white">
        <div className="text-center">
          <div className="mx-auto mb-4 h-16 w-16 animate-spin rounded-full border-t-4 border-blue-500" />
          <p className="text-xs font-bold uppercase tracking-[0.3em]">{t('error.loading')}</p>
        </div>
      </div>
    );
  }

  return (
    <AppContext.Provider
      value={{
        news,
        gallery,
        artGallery,
        appeals,
        applications,
        teachers,
        courses,
        personnel,
        journalIssues,
        documents,
        pdPlans,
        trainingPlanRecords,
        stats,
        aboutContent,
        journalSettings,
        internationalSettings,
        internationalPartners,
        internationalProjects,
        internationalMedia,
    departments,
    pedagogues,
    pedagogueProjects,
    antiCorruption,
        loading,
        backendError,
        refreshData,
      }}
    >
      {backendError && (
        <div role="alert" className="bg-red-50 border-b border-red-200 p-4 text-center text-red-900">
          <p>{t('error.load_failed')}</p>
          <button type="button" onClick={() => refreshData()} className="mt-2 underline font-semibold">
            {t('common.retry', { defaultValue: 'Qayta urinish' })}
          </button>
        </div>
      )}
      {children}
    </AppContext.Provider>
  );
};

export const useApp = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within AppProvider');
  }
  return context;
};
