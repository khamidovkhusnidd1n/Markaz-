import React from 'react';
import { BrowserRouter, Routes, Route, useLocation, useNavigate } from 'react-router-dom';
import { AppProvider } from './context/AppContext';
import { Layout } from './components/Layout';
import { useTranslation } from 'react-i18next';
import './i18n';

// Static page imports guarantee synchronous (<1ms) route switching with zero chunk-load freezes
import Home from './pages/Home';
import AboutPage from './pages/AboutPage';
import Courses from './pages/Courses';
import CourseDetail from './pages/CourseDetail';
import Journal from './pages/Journal';
import Students from './pages/Students';
import OpenData from './pages/OpenData';
import NewsList from './pages/NewsList';
import NewsDetail from './pages/NewsDetail';
import VirtualQabulxona from './pages/VirtualQabulxona';
import Departments from './pages/Departments';
import DepartmentPage from './pages/DepartmentPage';
import Library from './pages/Library';
import TrainingPlan from './pages/TrainingPlan';
import Portfolio from './pages/Portfolio';
import AntiCorruption from './pages/AntiCorruption';
import Survey from './pages/Survey';
import Teachers from './pages/Teachers';
import PhotoGallery from './pages/PhotoGallery';
import ArtGallery from './pages/ArtGallery';
import ScientificPotential from './pages/ScientificPotential';

const DjangoAdminRedirect: React.FC = () => {
  const { t } = useTranslation();
  React.useEffect(() => {
    const path = window.location.pathname;
    if (path.startsWith('/admin')) {
      window.location.href = `/api${path}${window.location.search}`;
    } else {
      window.location.href = '/api/admin/';
    }
  }, []);
  return (
    <div className="flex flex-col items-center justify-center min-h-[50vh] gap-3">
      <div className="animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-blue-900"></div>
      <p className="text-slate-600 font-medium">{t('common.redirecting_admin')}</p>
    </div>
  );
};

const LegacyHashRedirect: React.FC = () => {
  const navigate = useNavigate();
  React.useEffect(() => {
    if (typeof window !== 'undefined' && window.location.hash.startsWith('#/')) {
      navigate(window.location.hash.slice(1), { replace: true });
    }
  }, [navigate]);
  return null;
};

const ScrollToTopOnNavigate: React.FC = () => {
  const { pathname, search } = useLocation();
  React.useEffect(() => {
    if (!search.includes('section=')) {
      window.scrollTo({ top: 0, left: 0, behavior: 'auto' });
    }
  }, [pathname, search]);
  return null;
};

const App: React.FC = () => {
  const { t } = useTranslation();
  return (
    <BrowserRouter>
      <LegacyHashRedirect />
      <AppProvider>
        <ScrollToTopOnNavigate />
        <Layout>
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
            <Route path="/admin/*" element={<DjangoAdminRedirect />} />
            <Route path="/api/admin" element={<DjangoAdminRedirect />} />
            <Route path="/login" element={<DjangoAdminRedirect />} />
            <Route path="*" element={
              <div className="flex flex-col items-center justify-center py-20">
                <h2 className="text-4xl font-bold text-blue-900 mb-4">404</h2>
                <p className="text-gray-500">{t('layout.not_found_message')}</p>
              </div>
            } />
          </Routes>
        </Layout>
      </AppProvider>
    </BrowserRouter>
  );
};

export default App;
