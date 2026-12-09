
import React from 'react';
// Corrected: Ensured clean and direct imports from react-router-dom
import { HashRouter, Routes, Route } from 'react-router-dom';
import { AppProvider } from './context/AppContext';
import { Layout } from './components/Layout';
import { useTranslation } from 'react-i18next';
import { toNewUzbekAlphabet } from './utils';
import './i18n'; // Initialize i18n to prevent useTranslation hook errors

// Lazy load pages for better performance
const Home = React.lazy(() => import('./pages/Home'));
const About = React.lazy(() => import('./pages/About'));
const AboutPage = React.lazy(() => import('./pages/AboutPage'));
const Courses = React.lazy(() => import('./pages/Courses'));
const CourseDetail = React.lazy(() => import('./pages/CourseDetail'));
const Journal = React.lazy(() => import('./pages/Journal'));
const Students = React.lazy(() => import('./pages/Students'));
const OpenData = React.lazy(() => import('./pages/OpenData'));
const NewsList = React.lazy(() => import('./pages/NewsList'));
const NewsDetail = React.lazy(() => import('./pages/NewsDetail'));
const VirtualQabulxona = React.lazy(() => import('./pages/VirtualQabulxona'));
const Departments = React.lazy(() => import('./pages/Departments'));
const DepartmentPage = React.lazy(() => import('./pages/DepartmentPage'));
const Library = React.lazy(() => import('./pages/Library'));
const TrainingPlan = React.lazy(() => import('./pages/TrainingPlan'));
const Portfolio = React.lazy(() => import('./pages/Portfolio'));
const AntiCorruption = React.lazy(() => import('./pages/AntiCorruption'));
const Survey = React.lazy(() => import('./pages/Survey'));

const Teachers = React.lazy(() => import('./pages/Teachers'));
const PhotoGallery = React.lazy(() => import('./pages/PhotoGallery'));
const ArtGallery = React.lazy(() => import('./pages/ArtGallery'));
const ScientificPotential = React.lazy(() => import('./pages/ScientificPotential'));

const DjangoAdminRedirect: React.FC = () => {
  const { t } = useTranslation();
  React.useEffect(() => {
    window.location.href = '/admin/';
  }, []);
  return (
    <div className="flex flex-col items-center justify-center min-h-[50vh] gap-3">
      <div className="animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-blue-900"></div>
      <p className="text-slate-600 font-medium">{t('common.redirecting_admin')}</p>
    </div>
  );
};

const UzbekAlphabetObserver: React.FC = () => {
  const { i18n } = useTranslation();

  React.useEffect(() => {
    const isUz = (i18n.language || 'uz').toLowerCase().startsWith('uz');
    if (!isUz || typeof document === 'undefined') return;
    const root = document.getElementById('root');
    if (!root) return;

    const SKIP_TAGS = new Set(['SCRIPT', 'STYLE', 'CODE', 'PRE', 'TEXTAREA', 'INPUT']);
    const convertNode = (node: Node) => {
      if (node.nodeType === Node.TEXT_NODE) {
        const parentTag = node.parentElement?.tagName;
        if (parentTag && SKIP_TAGS.has(parentTag)) return;
        const val = node.nodeValue;
        if (!val || !val.trim()) return;
        const converted = toNewUzbekAlphabet(val);
        if (converted !== val) node.nodeValue = converted;
      } else if (node.nodeType === Node.ELEMENT_NODE) {
        const el = node as HTMLElement;
        if (SKIP_TAGS.has(el.tagName)) return;
        for (const attr of ['placeholder', 'title', 'aria-label']) {
          const av = el.getAttribute(attr);
          if (av) {
            const cv = toNewUzbekAlphabet(av);
            if (cv !== av) el.setAttribute(attr, cv);
          }
        }
        el.childNodes.forEach(convertNode);
      }
    };

    convertNode(root);
    const observer = new MutationObserver((mutations) => {
      for (const m of mutations) {
        if (m.type === 'characterData') {
          convertNode(m.target);
        } else if (m.type === 'childList') {
          m.addedNodes.forEach(convertNode);
        }
      }
    });
    observer.observe(root, { childList: true, subtree: true, characterData: true });
    return () => observer.disconnect();
  }, [i18n.language]);

  return null;
};

const App: React.FC = () => {
  const { t } = useTranslation();
  return (
    <HashRouter>
      <AppProvider>
        <UzbekAlphabetObserver />
        <Layout>
          <React.Suspense fallback={
            <div className="flex items-center justify-center min-h-[60vh]">
              <div className="animate-spin rounded-full h-10 w-10 border-2 border-blue-200 border-t-blue-900"></div>
            </div>
          }>
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/about" element={<AboutPage />} />
              <Route path="/about/:section" element={<AboutPage />} />
              <Route path="/courses" element={<Courses />} />
              <Route path="/courses/:id" element={<CourseDetail />} />
              <Route path="/journal" element={<Journal />} />
              <Route path="/students" element={<Students />} />
              <Route path="/opendata" element={<OpenData />} />
              <Route path="/open-data" element={<OpenData />} />
              <Route path="/news" element={<NewsList />} />
              <Route path="/news/:id" element={<NewsDetail />} />
              <Route path="/anti-corruption" element={<AntiCorruption />} />
              <Route path="/about/anti-corruption" element={<AntiCorruption />} />
              <Route path="/virtual-qabulxona" element={<VirtualQabulxona />} />
              <Route path="/virtual-qabulxona/:tab" element={<VirtualQabulxona />} />
              <Route path="/departments" element={<Departments />} />
              <Route path="/departments/:slug" element={<DepartmentPage />} />
              <Route path="/library" element={<Library />} />
              <Route path="/training-plan" element={<TrainingPlan />} />
              <Route path="/survey" element={<Survey />} />
              <Route path="/sorovnoma" element={<Survey />} />
              <Route path="/portfolio" element={<Portfolio />} />
              <Route path="/teachers" element={<Teachers />} />
              <Route path="/photo-gallery" element={<PhotoGallery />} />
              <Route path="/art-gallery" element={<ArtGallery />} />
              <Route path="/scientific-potential" element={<ScientificPotential />} />
              <Route path="/admin" element={<DjangoAdminRedirect />} />
              <Route path="/api/admin" element={<DjangoAdminRedirect />} />
              <Route path="/login" element={<DjangoAdminRedirect />} />
              <Route path="*" element={
                <div className="flex flex-col items-center justify-center py-20">
                  <h2 className="text-4xl font-bold text-blue-900 mb-4">404</h2>
                  <p className="text-gray-500">{t('layout.not_found_message')}</p>
                </div>
              } />
            </Routes>
          </React.Suspense>
        </Layout>
      </AppProvider>
    </HashRouter>
  );
};

export default App;
