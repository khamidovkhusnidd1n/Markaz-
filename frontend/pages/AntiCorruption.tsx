import React, { useState, useMemo } from 'react';
import { Link } from 'react-router-dom';
import { 
  ShieldAlert, 
  FileText, 
  PhoneCall, 
  AlertTriangle, 
  CheckCircle2, 
  Send, 
  Download, 
  ExternalLink, 
  Search, 
  Filter, 
  Mail, 
  MessageSquare, 
  UserCheck, 
  Clock, 
  Phone, 
  Scale, 
  Eye, 
  ArrowRight,
  ShieldCheck,
  BookOpen,
  X,
  ImageOff,
  Calendar,
  Images,
  ChevronLeft,
  ChevronRight,
  Megaphone,
  ArrowLeft
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { useTranslation } from 'react-i18next';
import { sanitizeHtml, stripHtml } from '../utils';
import { AntiCorruptionPost } from '../types';
import { BackendAPI } from '../services/backend';
import { ImageModal } from '../components/ImageModal';
import DocumentViewer from '../components/DocumentViewer';

export const AntiCorruption: React.FC = () => {
  const { t, i18n } = useTranslation();
  const { antiCorruption } = useApp();
  const lang = (i18n.language || 'uz').substring(0, 2);

  const [activeTab, setActiveTab] = useState<'overview' | 'posts' | 'documents' | 'contact'>('overview');
  const [selectedCategory, setSelectedCategory] = useState<string>('all');
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [postSearchQuery, setPostSearchQuery] = useState<string>('');
  const [activeDocUrl, setActiveDocUrl] = useState<string | null>(null);
  const [activeInternalDoc, setActiveInternalDoc] = useState<any | null>(null);
  const [selectedPost, setSelectedPost] = useState<AntiCorruptionPost | null>(null);
  const [currentModalImgIdx, setCurrentModalImgIdx] = useState<number>(0);
  const [zoomedImage, setZoomedImage] = useState<string | null>(null);

  // Helper to get localized field
  const getLoc = (obj: any, field: string): string => {
    if (!obj) return '';
    if (lang === 'ru' && obj[`${field}_ru`]) return obj[`${field}_ru`];
    if (lang === 'en' && obj[`${field}_en`]) return obj[`${field}_en`];
    return obj[field] || '';
  };

  const getDocTextContent = (doc: any): string => {
    if (!doc) return '';
    const directContent = getLoc(doc, 'content') || doc.content;
    if (directContent && directContent.trim()) return directContent;
    return getLoc(doc, 'description') || doc.description || '';
  };

  const downloadInternalDocAsWord = (doc: any) => {
    const title = getLoc(doc, 'title') || doc.title || 'Hujjat';
    const body = getDocTextContent(doc);
    if (!body) return;
    const escapedHtml = body
      .split(/\r?\n/)
      .map((line) => {
        const trimmed = line.trim();
        if (!trimmed) return '<p style="margin:6pt 0;">&nbsp;</p>';
        const isAllCaps = trimmed.length > 6 && trimmed === trimmed.toUpperCase() && /[A-ZÖĞŞÇА-Я]/.test(trimmed);
        const isHeading =
          !trimmed.startsWith('•') &&
          !/^\d+\.\s+[a-zöğşçа-я]/.test(trimmed) &&
          trimmed.length < 95 &&
          !/[.;]$/.test(trimmed);
        if (isAllCaps) {
          return `<p style="text-align:center;font-weight:bold;font-size:13pt;margin:10pt 0 6pt;">${trimmed}</p>`;
        }
        if (isHeading) {
          return `<p style="font-weight:bold;font-size:12pt;color:#1e3a8a;margin:12pt 0 4pt;">${trimmed}</p>`;
        }
        return `<p style="text-align:justify;font-size:12pt;line-height:1.35;margin:4pt 0;">${trimmed}</p>`;
      })
      .join('');
    const htmlDoc = `<!DOCTYPE html><html><head><meta charset="utf-8"><title>${title}</title></head><body style="font-family:'Times New Roman',serif;padding:24pt;">${escapedHtml}</body></html>`;
    const blob = new Blob(['\ufeff', htmlDoc], { type: 'application/msword;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${title.replace(/[^\w\u0400-\u04FFÖöĞğŞşÇç\s-]/g, '').trim().replace(/\s+/g, '_') || 'Hujjat'}.doc`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  const renderFormattedDocText = (rawText: string) => {
    const lines = rawText.split(/\r?\n/);
    return lines.map((line, idx) => {
      const trimmed = line.trim();
      if (!trimmed) return <div key={idx} className="h-2.5" />;
      const isAllCaps = trimmed.length > 6 && trimmed === trimmed.toUpperCase() && /[A-ZÖĞŞÇА-Я]/.test(trimmed);
      const isSectionTitle =
        !isAllCaps &&
        !trimmed.startsWith('•') &&
        !/^\d+\.\s+[A-ZÖĞŞÇА-Яa-zöğşçа-я]{15,}/.test(trimmed) &&
        trimmed.length < 95 &&
        !/[.;]$/.test(trimmed);
      if (isAllCaps) {
        return (
          <h4 key={idx} className="text-center font-extrabold text-slate-900 text-sm sm:text-base tracking-wide uppercase py-1">
            {trimmed}
          </h4>
        );
      }
      if (isSectionTitle) {
        return (
          <h5 key={idx} className="font-bold text-blue-950 text-base sm:text-lg pt-4 pb-1 border-b border-slate-100">
            {trimmed}
          </h5>
        );
      }
      if (trimmed.startsWith('•')) {
        return (
          <div key={idx} className="flex items-start gap-2.5 pl-2 py-0.5 text-slate-700">
            <span className="text-blue-800 font-bold mt-0.5">•</span>
            <span>{trimmed.replace(/^•\s*/, '')}</span>
          </div>
        );
      }
      return (
        <p key={idx} className="text-slate-700 leading-relaxed py-1 text-justify">
          {trimmed}
        </p>
      );
    });
  };

  const content = antiCorruption?.content;
  const rawDocuments = antiCorruption?.documents || [];
  const rawPosts = antiCorruption?.posts || [];

  // Helper to collect all images for a post
  const getPostAllImages = (post: AntiCorruptionPost | null): string[] => {
    if (!post) return [];
    const imgs: string[] = [];
    const main = post.image_url || post.image;
    if (main) imgs.push(main);
    if (post.images && post.images.length > 0) {
      post.images.forEach(img => {
        const u = img.image_url || img.image;
        if (u && !imgs.includes(u)) imgs.push(u);
      });
    }
    return imgs;
  };

  const handleOpenPost = (post: AntiCorruptionPost) => {
    setSelectedPost(post);
    setCurrentModalImgIdx(0);
    const storageKey = `viewed_ac_post_${post.id}`;
    if (!sessionStorage.getItem(storageKey)) {
      sessionStorage.setItem(storageKey, '1');
      BackendAPI.incrementAntiCorruptionPostView(post.id)
        .then((res) => {
          const newViews = typeof res?.views_count === 'number' ? res.views_count : (post.views_count || 0) + 1;
          post.views_count = newViews;
          setSelectedPost((prev) => (prev && prev.id === post.id ? { ...prev, views_count: newViews } : prev));
        })
        .catch(() => {});
    }
  };

  // Filtered posts
  const filteredPosts = useMemo(() => {
    return rawPosts.filter(post => {
      if (postSearchQuery.trim()) {
        const query = postSearchQuery.toLowerCase();
        const title = (getLoc(post, 'title') || post.title || '').toLowerCase();
        const body = (getLoc(post, 'content') || post.content || '').toLowerCase();
        return title.includes(query) || body.includes(query);
      }
      return true;
    });
  }, [rawPosts, postSearchQuery, lang]);

  // Filtered documents
  const filteredDocuments = useMemo(() => {
    return rawDocuments.filter(doc => {
      if (selectedCategory !== 'all' && doc.category !== selectedCategory) {
        return false;
      }
      if (searchQuery.trim()) {
        const query = searchQuery.toLowerCase();
        const title = (getLoc(doc, 'title') || doc.title || '').toLowerCase();
        const desc = (getLoc(doc, 'description') || doc.description || '').toLowerCase();
        const num = (doc.document_number || '').toLowerCase();
        return title.includes(query) || desc.includes(query) || num.includes(query);
      }
      return true;
    });
  }, [rawDocuments, selectedCategory, searchQuery, lang]);

  const categories = [
    { id: 'all', label: lang === 'ru' ? 'Все документы' : lang === 'en' ? 'All Documents' : 'Barça hujjatlar' },
    { id: 'law', label: lang === 'ru' ? 'Законодательство' : lang === 'en' ? 'Laws & Decrees' : 'Qonun hujjatlari' },
    { id: 'internal', label: lang === 'ru' ? 'Внутренние акты' : lang === 'en' ? 'Internal Regulations' : 'Ichki nizomlar' },
    { id: 'report', label: lang === 'ru' ? 'Отчёты' : lang === 'en' ? 'Reports' : 'Hisobotlar' },
    { id: 'memo', label: lang === 'ru' ? 'Памятки' : lang === 'en' ? 'Guidelines & Memos' : 'Eslatmalar' },
  ];

  const pageTitle = getLoc(content, 'title') || (lang === 'ru' ? 'Противодействие коррупции' : lang === 'en' ? 'Anti-Corruption Compliance' : 'Korrupsiyaga qarşi kuraş');
  
  // Official Center Contacts (guaranteed accurate, overrides any legacy placeholders)
  const OFFICIAL_PHONE = '+998 77 363 38 36';
  const OFFICIAL_EMAIL = 'uzbahuzuridagimarkaz@gmail.com';
  const OFFICIAL_BOT = 'https://t.me/uzbamalakamakebot';

  const rawPhone = content?.hotline_phone || '';
  const hotline = (rawPhone && !rawPhone.includes('273-00-59') && !rawPhone.includes('(71)')) ? rawPhone : OFFICIAL_PHONE;

  const agencyHotline = content?.agency_hotline || '1253';

  const rawEmail = content?.email || '';
  const email = (rawEmail && !rawEmail.includes('edu.uz') && !rawEmail.includes('umail.uz')) ? rawEmail : OFFICIAL_EMAIL;

  const rawBot = content?.telegram_bot || '';
  const telegramBot = (rawBot && rawBot.startsWith('https://t.me/')) ? rawBot : OFFICIAL_BOT;

  const rawOfficerPhone = content?.officer_phone || '';
  const officerPhone = (rawOfficerPhone && !rawOfficerPhone.includes('273-00-59') && !rawOfficerPhone.includes('(71)')) ? rawOfficerPhone : OFFICIAL_PHONE;

  return (
    <div className="min-h-screen bg-slate-50">
      {/* Hero Section */}
      <div className="bg-gradient-to-r from-slate-900 via-blue-950 to-blue-900 text-white py-14">
        <div className="container mx-auto px-4 sm:px-6">
          <Link to="/" className="inline-flex items-center gap-2 text-blue-200 hover:text-white mb-5 transition-colors text-sm font-medium">
            <ArrowLeft size={16} /> {t('departments.back', 'Bosh sahifaga qaytish')}
          </Link>
          <span className="text-xs font-bold text-amber-400 uppercase tracking-widest mb-2 block">
            {lang === 'ru' ? 'Комплаенс-контроль и прозрачность' : lang === 'en' ? 'Compliance Control & Transparency' : 'Komplayens-nazorat va oçiqlik'}
          </span>
          <h1 className="text-3xl md:text-4xl font-extrabold tracking-tight mb-3">
            {pageTitle}
          </h1>
          <p className="text-slate-300 text-base md:text-lg leading-relaxed max-w-3xl">
            {lang === 'ru'
              ? 'Система мер по предупреждению и противодействию коррупции в Центре переподготовки и повышения квалификации при Академии художеств Узбекистана.'
              : lang === 'en'
              ? 'System of comprehensive measures for the prevention and combat of corruption at the Center under the Academy of Arts of Uzbekistan.'
              : 'Özbekiston Badiiy akademiyasi huzuridagi Markazda korrupsiyaviy holatlarning oldini oliş va qonun ustuvorligini ta’minlaş böyiça ma’lumotlar.'}
          </p>
        </div>
      </div>

      {/* Navigation Tabs */}
      <div className="sticky top-0 z-20 bg-white border-b border-slate-200">
        <div className="container mx-auto px-4 sm:px-6">
          <div className="flex items-center gap-2 overflow-x-auto py-3 no-scrollbar">
            <button
              onClick={() => setActiveTab('overview')}
              className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all shrink-0 flex items-center gap-2 ${
                activeTab === 'overview'
                  ? 'bg-blue-900 text-white shadow-xs'
                  : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'
              }`}
            >
              <Scale size={16} />
              <span>{lang === 'ru' ? 'Политика и принципы' : lang === 'en' ? 'Policy & Goals' : 'Siyosat va tamoyillar'}</span>
            </button>

            <button
              onClick={() => setActiveTab('posts')}
              className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all shrink-0 flex items-center gap-2 ${
                activeTab === 'posts'
                  ? 'bg-blue-900 text-white shadow-xs'
                  : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'
              }`}
            >
              <Megaphone size={16} />
              <span>{lang === 'ru' ? 'Мероприятия и дела' : lang === 'en' ? 'Events & Activities' : 'Tadbirlar va amaliy işlar'}</span>
              <span className={`text-xs px-2 py-0.5 rounded-full ${activeTab === 'posts' ? 'bg-blue-800 text-white' : 'bg-slate-200 text-slate-700'}`}>
                {rawPosts.length}
              </span>
            </button>

            <button
              onClick={() => setActiveTab('documents')}
              className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all shrink-0 flex items-center gap-2 ${
                activeTab === 'documents'
                  ? 'bg-blue-900 text-white shadow-xs'
                  : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'
              }`}
            >
              <FileText size={16} />
              <span>{lang === 'ru' ? 'Нормативные документы' : lang === 'en' ? 'Regulations & Laws' : 'Me’yoriy hujjatlar'}</span>
              <span className={`text-xs px-2 py-0.5 rounded-full ${activeTab === 'documents' ? 'bg-blue-800 text-white' : 'bg-slate-200 text-slate-700'}`}>
                {rawDocuments.length}
              </span>
            </button>

            <button
              onClick={() => setActiveTab('contact')}
              className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all shrink-0 flex items-center gap-2 ${
                activeTab === 'contact'
                  ? 'bg-blue-900 text-white shadow-xs'
                  : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'
              }`}
            >
              <PhoneCall size={16} />
              <span>{lang === 'ru' ? 'Каналы связи и доверия' : lang === 'en' ? 'Reporting Channels' : 'Aloqa va işonç kanallari'}</span>
            </button>
          </div>
        </div>
      </div>

      {/* Main Content Area */}
      <div className="container mx-auto px-4 sm:px-6 py-10">
        {/* TAB 1: OVERVIEW & POLICY */}
        {activeTab === 'overview' && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* Left 2 Columns: Policy & Goals */}
            <div className="lg:col-span-2 bg-white rounded-2xl p-6 sm:p-8 border border-slate-200 shadow-xs">
              <h2 className="text-xl sm:text-2xl font-bold text-slate-900 mb-6 border-l-4 border-blue-800 pl-4">
                {lang === 'ru' ? 'Антикоррупционная политика Центра' : lang === 'en' ? 'Center Anti-Corruption Policy' : 'Markazning korrupsiyaga qarşi siyosati'}
              </h2>

              <div 
                className="prose prose-slate max-w-none text-slate-700 leading-relaxed text-base [&>p]:mb-4"
                dangerouslySetInnerHTML={{ 
                  __html: sanitizeHtml(getLoc(content, 'intro_text') || (content?.intro_text || '')) 
                }}
              />

              {/* Policy Goals */}
              {((content && getLoc(content, 'policy_goals')) || content?.policy_goals) && (
                <div className="mt-8 pt-6 border-t border-slate-100">
                  <h3 className="text-lg font-bold text-slate-900 mb-4">
                    {lang === 'ru' ? 'Основные задачи' : lang === 'en' ? 'Core Tasks' : 'Asosiy maqsad va vazifalar'}
                  </h3>
                  <div className="grid grid-cols-1 gap-3">
                    {(getLoc(content, 'policy_goals') || content?.policy_goals || '').split(/\r?\n/).filter(line => line.trim()).map((goal, idx) => (
                      <div key={idx} className="flex items-start gap-3.5 p-4 rounded-xl bg-slate-50 border border-slate-200/80 text-slate-700 text-sm sm:text-base font-medium">
                        <span className="w-7 h-7 rounded-lg bg-blue-900 text-white text-xs font-bold flex items-center justify-center shrink-0 mt-0.5">
                          {idx + 1}
                        </span>
                        <span className="leading-relaxed">{goal.replace(/^•\s*/, '')}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Featured Official Center Documents on Overview */}
              {rawDocuments.length > 0 && (
                <div className="mt-8 pt-6 border-t border-slate-100">
                  <div className="flex items-center justify-between gap-3 mb-4">
                    <h3 className="text-lg font-bold text-slate-900">
                      {lang === 'ru' ? 'Основные документы Центра' : lang === 'en' ? 'Core Documents of the Center' : 'Markazning asosiy me’yoriy hujjatlari'}
                    </h3>
                    <button
                      type="button"
                      onClick={() => setActiveTab('documents')}
                      className="text-xs font-bold text-blue-800 hover:underline flex items-center gap-1 cursor-pointer"
                    >
                      <span>{lang === 'ru' ? 'Все документы' : lang === 'en' ? 'All documents' : 'Barça hujjatlar'}</span>
                      <ArrowRight size={14} />
                    </button>
                  </div>
                  <div className="grid grid-cols-1 gap-3">
                    {rawDocuments.map((doc) => {
                      const docTitle = getLoc(doc, 'title') || doc.title;
                      const docDesc = getLoc(doc, 'description') || doc.description;
                      return (
                        <div
                          key={doc.id}
                          onClick={() => setActiveInternalDoc(doc)}
                          className="p-4 rounded-xl bg-slate-50 hover:bg-blue-50/50 border border-slate-200/90 hover:border-blue-300 transition-all cursor-pointer flex flex-col sm:flex-row sm:items-center justify-between gap-3 group"
                        >
                          <div className="space-y-1 min-w-0">
                            <div className="flex items-center gap-2">
                              <FileText size={16} className="text-blue-800 shrink-0" />
                              <h4 className="font-bold text-slate-900 group-hover:text-blue-800 text-sm sm:text-base leading-snug">
                                {docTitle}
                              </h4>
                            </div>
                            {docDesc && (
                              <p className="text-xs text-slate-600 line-clamp-2 pl-6 leading-relaxed">
                                {docDesc}
                              </p>
                            )}
                          </div>
                          <div className="flex items-center gap-2 shrink-0 pl-6 sm:pl-0">
                            <button
                              type="button"
                              onClick={(e) => {
                                e.stopPropagation();
                                setActiveInternalDoc(doc);
                              }}
                              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-blue-900 hover:bg-blue-800 text-white font-bold text-xs transition-colors cursor-pointer"
                            >
                              <BookOpen size={13} />
                              <span>{lang === 'ru' ? 'Читать' : lang === 'en' ? 'Read' : 'Öqiş'}</span>
                            </button>
                            <button
                              type="button"
                              onClick={(e) => {
                                e.stopPropagation();
                                downloadInternalDocAsWord(doc);
                              }}
                              className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg bg-white hover:bg-slate-100 text-slate-700 border border-slate-200 font-semibold text-xs transition-colors cursor-pointer"
                              title={t('common.download')}
                            >
                              <Download size={13} />
                            </button>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              )}
            </div>

            {/* Right Sidebar: Compliance Officer & Direct Contacts */}
            <div className="space-y-6">
              {content?.officer_name && (
                <div className="bg-white rounded-2xl p-6 border border-slate-200 shadow-xs">
                  <h3 className="text-base font-bold text-slate-900 mb-4 pb-3 border-b border-slate-100">
                    {lang === 'ru' ? 'Ответственная служба' : lang === 'en' ? 'Compliance Control' : 'Mas’ul tuzilma'}
                  </h3>

                  <div className="space-y-4">
                    {content.officer_photo_url && (
                      <img
                        src={content.officer_photo_url}
                        alt={getLoc(content, 'officer_name')}
                        className="w-24 h-28 object-cover rounded-xl border border-slate-200 shadow-xs"
                      />
                    )}
                    <div>
                      <p className="text-base font-bold text-slate-900">
                        {getLoc(content, 'officer_name') || content.officer_name}
                      </p>
                      <p className="text-xs sm:text-sm text-slate-600 mt-1 leading-relaxed">
                        {getLoc(content, 'officer_position') || content.officer_position}
                      </p>
                    </div>

                    <div className="pt-3 border-t border-slate-100 space-y-2.5 text-sm text-slate-700">
                      <div className="flex items-center gap-2.5">
                        <Phone size={15} className="text-blue-800 shrink-0" />
                        <a href={`tel:${officerPhone.replace(/[^0-9+]/g, '')}`} className="font-semibold hover:text-blue-800">
                          {officerPhone}
                        </a>
                      </div>
                      <div className="flex items-center gap-2.5">
                        <Clock size={15} className="text-blue-800 shrink-0" />
                        <span>
                          {(() => {
                            const hrs = content.reception_hours || 'Dushanba - Juma: 09:00 - 17:00';
                            if (hrs.toLowerCase().includes('dushanba')) {
                              if (lang === 'ru') return hrs.replace(/dushanba\s*-\s*juma/i, 'Понедельник - Пятница');
                              if (lang === 'en') return hrs.replace(/dushanba\s*-\s*juma/i, 'Monday - Friday');
                            }
                            return hrs;
                          })()}
                        </span>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* Quick Reporting Box */}
              <div className="bg-white rounded-2xl p-6 border border-slate-200 shadow-xs space-y-4">
                <h3 className="text-base font-bold text-slate-900 pb-3 border-b border-slate-100">
                  {lang === 'ru' ? 'Сообщить о правонарушении' : lang === 'en' ? 'Report a Violation' : 'Tezkor aloqa kanallari'}
                </h3>
                <div className="space-y-3 text-sm">
                  <div className="flex items-center justify-between py-1.5 border-b border-slate-100">
                    <span className="text-slate-500">{lang === 'ru' ? 'Телефон Центра:' : lang === 'en' ? 'Center Hotline:' : 'Işonç telefoni:'}</span>
                    <a href={`tel:${hotline.replace(/[^0-9+]/g, '')}`} className="font-bold text-slate-900 hover:text-blue-800">{hotline}</a>
                  </div>
                  <div className="flex items-center justify-between py-1.5 border-b border-slate-100">
                    <span className="text-slate-500">{lang === 'ru' ? 'Агентство (Колл-центр):' : lang === 'en' ? 'Agency Call Center:' : 'Agentlik qisqa raqami:'}</span>
                    <a href={`tel:${agencyHotline}`} className="font-bold text-slate-900 hover:text-blue-800">{agencyHotline}</a>
                  </div>
                  <div className="flex items-center justify-between py-1.5 border-b border-slate-100">
                    <span className="text-slate-500">Telegram bot:</span>
                    <a href={telegramBot} target="_blank" rel="noopener noreferrer" className="font-bold text-blue-700 hover:underline">@uzbamalakamakebot</a>
                  </div>
                  <div className="flex items-center justify-between py-1.5">
                    <span className="text-slate-500">Email:</span>
                    <a href={`mailto:${email}`} className="font-semibold text-slate-800 hover:text-blue-800 truncate max-w-[180px]">{email}</a>
                  </div>
                </div>
                <Link
                  to="/virtual-qabulxona/murojaat"
                  className="mt-2 w-full inline-flex items-center justify-center gap-2 py-2.5 px-4 rounded-xl bg-blue-900 hover:bg-blue-800 text-white font-bold text-xs sm:text-sm transition-colors"
                >
                  <Send size={15} />
                  <span>{lang === 'ru' ? 'Отправить обращение' : lang === 'en' ? 'Submit a Report' : 'Onlayn murojaat yuboriş'}</span>
                </Link>
              </div>
            </div>
          </div>
        )}

        {/* TAB 2: POSTS / ACTIVITIES */}
        {activeTab === 'posts' && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header / Search bar */}
            <div className="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs flex flex-col sm:flex-row gap-4 justify-between items-center">
              <div>
                <h3 className="text-base sm:text-lg font-bold text-slate-900 flex items-center gap-2">
                  <Megaphone className="text-blue-700" size={20} />
                  <span>{lang === 'ru' ? 'Антикоррупционные мероприятия и публикации' : lang === 'en' ? 'Anti-Corruption Events and Articles' : 'Tadbirlar, seminarlar va amaliy işlar'}</span>
                </h3>
                <p className="text-xs text-slate-500 mt-0.5">
                  {lang === 'ru' ? `Всего публикаций: ${rawPosts.length}` : lang === 'en' ? `Total posts: ${rawPosts.length}` : `Jami e'lon qilingan işlar: ${rawPosts.length} ta`}
                </p>
              </div>

              {/* Search Field */}
              <div className="relative w-full sm:w-72">
                <Search size={16} className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
                <input
                  type="text"
                  value={postSearchQuery}
                  onChange={e => setPostSearchQuery(e.target.value)}
                  placeholder={lang === 'ru' ? 'Поиск публикации...' : lang === 'en' ? 'Search posts...' : 'Postlarni qidiriş...'}
                  className="w-full pl-9 pr-4 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:outline-hidden focus:ring-2 focus:ring-blue-500/20 focus:border-blue-500 transition-all"
                />
              </div>
            </div>

            {/* Posts Cards Grid */}
            {filteredPosts.length === 0 ? (
              <div className="text-center py-16 bg-white rounded-2xl border border-slate-200">
                <Megaphone size={48} className="mx-auto text-slate-300 mb-3" />
                <h4 className="text-base font-bold text-slate-700">
                  {lang === 'ru' ? 'Публикации пока не добавлены' : lang === 'en' ? 'No posts yet' : 'Hozircha e’lon qilingan postlar mavjud emas'}
                </h4>
                <p className="text-xs text-slate-500 mt-1">
                  {lang === 'ru' ? 'Новые материалы появятся здесь по мере проведения мероприятий' : lang === 'en' ? 'New event reports will appear here soon' : 'Yangi tadbirlar va amaliy işlar bu yerda e’lon qilib boriladi'}
                </p>
              </div>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {filteredPosts.map(post => {
                  const title = getLoc(post, 'title') || post.title;
                  const postContent = getLoc(post, 'content') || post.content;
                  const allImgs = getPostAllImages(post);
                  const mainImg = allImgs[0];

                  return (
                    <div
                      key={post.id}
                      onClick={() => handleOpenPost(post)}
                      className="bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 flex flex-col justify-between overflow-hidden group cursor-pointer"
                    >
                      <div>
                        {/* Media Thumbnail */}
                        {mainImg ? (
                          <div className="relative aspect-[16/10] overflow-hidden bg-slate-100">
                            <img
                              src={mainImg}
                              alt={title}
                              className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                              loading="lazy"
                            />
                            <div className="absolute inset-0 bg-gradient-to-t from-slate-900/60 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity" />
                            {allImgs.length > 1 && (
                              <span className="absolute bottom-2.5 right-2.5 px-2 py-1 rounded-md bg-slate-900/75 backdrop-blur-xs text-white text-[11px] font-semibold flex items-center gap-1 shadow-xs">
                                <Images size={13} />
                                +{allImgs.length - 1}
                              </span>
                            )}
                          </div>
                        ) : (
                          <div className="relative aspect-[16/10] bg-slate-100/90 border-b border-slate-200/60 flex flex-col items-center justify-center text-slate-400 gap-1.5 p-4 select-none">
                            <ImageOff size={34} strokeWidth={1.5} className="text-slate-300" />
                            <span className="text-xs font-semibold text-slate-400">
                              {lang === 'ru' ? 'Фото не загружено' : lang === 'en' ? 'Image not uploaded' : 'Rasm yuklanmagan'}
                            </span>
                          </div>
                        )}

                        {/* Content Preview */}
                        <div className="p-5">
                          <div className="flex items-center justify-between text-xs text-slate-400 font-medium mb-2.5">
                            <span className="flex items-center gap-1.5 text-blue-700 bg-blue-50 px-2.5 py-1 rounded-md font-semibold border border-blue-100/60">
                              <Calendar size={13} />
                              {post.date || '2025'}
                            </span>
                            <span className="flex items-center gap-1 text-slate-400">
                              <Eye size={13} />
                              {post.views_count || 0}
                            </span>
                          </div>

                          <h4 className="text-base font-bold text-slate-900 group-hover:text-blue-700 transition-colors line-clamp-2 leading-snug">
                            {title}
                          </h4>

                          {postContent && (
                            <p className="mt-2 text-xs text-slate-600 line-clamp-3 leading-relaxed">
                              {stripHtml(postContent)}
                            </p>
                          )}
                        </div>
                      </div>

                      {/* Footer CTA */}
                      <div className="px-5 pb-5 pt-0">
                        <div className="pt-3 border-t border-slate-100 flex items-center justify-between">
                          <span className="text-xs font-bold text-blue-700 group-hover:text-blue-900 flex items-center gap-1.5 transition-colors">
                            <span>{lang === 'ru' ? 'Подробнее' : lang === 'en' ? 'Read more' : 'Batafsil öqiş'}</span>
                            <ArrowRight size={14} className="group-hover:translate-x-1 transition-transform" />
                          </span>
                        </div>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        )}

        {/* TAB 3: DOCUMENTS */}
        {activeTab === 'documents' && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Search and Filters Bar */}
            <div className="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs flex flex-col md:flex-row gap-4 justify-between items-center">
              {/* Category Pills */}
              <div className="flex flex-wrap gap-1.5 w-full md:w-auto">
                {categories.map(cat => (
                  <button
                    key={cat.id}
                    onClick={() => setSelectedCategory(cat.id)}
                    className={`px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                      selectedCategory === cat.id
                        ? 'bg-blue-900 text-white shadow-xs'
                        : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                    }`}
                  >
                    {cat.label}
                  </button>
                ))}
              </div>

              {/* Search Field */}
              <div className="relative w-full md:w-72">
                <Search size={16} className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
                <input
                  type="text"
                  value={searchQuery}
                  onChange={e => setSearchQuery(e.target.value)}
                  placeholder={lang === 'ru' ? 'Поиск документа...' : lang === 'en' ? 'Search document...' : 'Hujjatni qidiriş...'}
                  className="w-full pl-9 pr-4 py-2 text-sm bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:outline-hidden focus:ring-2 focus:ring-blue-500/20 focus:border-blue-500 transition-all"
                />
              </div>
            </div>

            {/* Document Cards List */}
            {filteredDocuments.length === 0 ? (
              <div className="text-center py-16 bg-white rounded-2xl border border-slate-200">
                <FileText size={48} className="mx-auto text-slate-300 mb-3" />
                <h4 className="text-base font-bold text-slate-700">
                  {lang === 'ru' ? 'Документы не найдены' : lang === 'en' ? 'No documents found' : 'Hujjatlar topilmadi'}
                </h4>
                <p className="text-xs text-slate-500 mt-1">
                  {lang === 'ru' ? 'Попробуйте изменить параметры поиска' : lang === 'en' ? 'Try adjusting your search criteria' : 'Qidiruv parametrlarini özgartirib köring'}
                </p>
              </div>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {filteredDocuments.map(doc => {
                  const title = getLoc(doc, 'title') || doc.title;
                  const desc = getLoc(doc, 'description') || doc.description;
                  const fileUrl = doc.file_url || doc.file;
                  const hasExternal = Boolean(doc.external_url);

                  const textContent = getDocTextContent(doc);
                  const isActualFile = Boolean(fileUrl && (fileUrl.split('?')[0].toLowerCase().endsWith('.pdf') || fileUrl.includes('/media/')));

                  return (
                    <div
                      key={doc.id}
                      className="bg-white rounded-2xl p-5 border border-slate-200/80 shadow-xs hover:shadow-md transition-all flex flex-col justify-between group"
                    >
                      <div
                        className="cursor-pointer"
                        onClick={() => {
                          if (hasExternal) {
                            window.open(doc.external_url, '_blank', 'noopener,noreferrer');
                          } else if (textContent) {
                            setActiveInternalDoc(doc);
                          } else if (isActualFile) {
                            setActiveDocUrl(fileUrl);
                          }
                        }}
                      >
                        <div className="flex items-start justify-between gap-3 mb-3">
                          <span className={`text-[11px] font-bold uppercase tracking-wider px-2.5 py-1 rounded-md ${
                            doc.category === 'law'
                              ? 'bg-blue-50 text-blue-700 border border-blue-200/50'
                              : doc.category === 'internal'
                              ? 'bg-emerald-50 text-emerald-700 border border-emerald-200/50'
                              : 'bg-amber-50 text-amber-700 border border-amber-200/50'
                          }`}>
                            {doc.document_number || (doc.category === 'law' ? (lang === 'ru' ? 'Закон' : lang === 'en' ? 'Law' : 'Qonun') : (lang === 'ru' ? 'Положение' : lang === 'en' ? 'Regulation' : 'Nizom'))}
                          </span>

                          <span className="text-xs text-slate-400 font-medium flex items-center gap-1">
                            <Clock size={12} />
                            {doc.date || '2025'}
                          </span>
                        </div>

                        <h4 className="text-base font-bold text-slate-900 group-hover:text-blue-700 transition-colors line-clamp-2 leading-snug">
                          {title}
                        </h4>

                        {desc && (
                          <p className="mt-2 text-xs text-slate-600 line-clamp-3 leading-relaxed">
                            {desc}
                          </p>
                        )}
                      </div>

                      {/* Action Buttons */}
                      <div className="mt-4 pt-3 border-t border-slate-100 flex flex-wrap items-center justify-between gap-2">
                        <div className="flex flex-wrap items-center gap-2">
                          {hasExternal && (
                            <a
                              href={doc.external_url}
                              target="_blank"
                              rel="noopener noreferrer"
                              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-blue-50 text-blue-800 hover:bg-blue-100 font-bold text-xs transition-colors border border-blue-200/60"
                              onClick={e => e.stopPropagation()}
                            >
                              <ExternalLink size={14} className="text-blue-600" />
                              <span>{lang === 'ru' ? 'Открыть на Lex.uz' : lang === 'en' ? 'Read on Lex.uz' : 'Lex.uz da töliq öqiş'}</span>
                            </a>
                          )}

                          {textContent && (
                            <button
                              type="button"
                              onClick={e => {
                                e.stopPropagation();
                                setActiveInternalDoc(doc);
                              }}
                              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-emerald-50 text-emerald-800 hover:bg-emerald-100 font-bold text-xs transition-colors border border-emerald-200/60 cursor-pointer"
                            >
                              <BookOpen size={14} className="text-emerald-600" />
                              <span>{lang === 'ru' ? 'Читать текст' : lang === 'en' ? 'Read document' : 'Hujjat matnini öqiş'}</span>
                            </button>
                          )}

                          {isActualFile && (
                            <button
                              type="button"
                              onClick={e => {
                                e.stopPropagation();
                                setActiveDocUrl(fileUrl);
                              }}
                              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold text-xs transition-colors cursor-pointer"
                            >
                              <Eye size={14} className="text-blue-600" />
                              <span>{lang === 'ru' ? 'Просмотр (PDF)' : lang === 'en' ? 'Preview (PDF)' : 'Köriş (PDF)'}</span>
                            </button>
                          )}
                        </div>

                        {isActualFile ? (
                          <a
                            href={fileUrl}
                            download
                            target="_blank"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-1 text-xs font-semibold text-slate-500 hover:text-slate-800 transition-colors ml-auto"
                            onClick={e => e.stopPropagation()}
                          >
                            <Download size={14} />
                            <span>{t('common.download')}</span>
                          </a>
                        ) : textContent ? (
                          <button
                            type="button"
                            onClick={e => {
                              e.stopPropagation();
                              downloadInternalDocAsWord(doc);
                            }}
                            className="inline-flex items-center gap-1 text-xs font-semibold text-slate-600 hover:text-blue-900 transition-colors ml-auto cursor-pointer"
                          >
                            <Download size={14} />
                            <span>{t('common.download')}</span>
                          </button>
                        ) : null}
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        )}

        {/* TAB 4: CONTACT & REPORTING */}
        {activeTab === 'contact' && (
          <div className="space-y-6">
            {/* Reporting Cards Grid */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              {/* Hotline 1 */}
              <div className="bg-white rounded-2xl p-6 border border-slate-200 shadow-xs flex flex-col justify-between">
                <div>
                  <div className="w-11 h-11 rounded-xl bg-blue-50 border border-blue-200/80 text-blue-800 flex items-center justify-center mb-4">
                    <PhoneCall size={22} />
                  </div>
                  <h4 className="text-base font-bold text-slate-900 mb-1">
                    {lang === 'ru' ? 'Горячая линия Центра' : lang === 'en' ? 'Center Hotline' : 'Markaz Işonç telefoni'}
                  </h4>
                  <p className="text-xs text-slate-500 mb-5">
                    {lang === 'ru' ? 'Прямой телефон доверия' : lang === 'en' ? 'Direct reporting line' : 'Töğridan-töğri işonç raqami (Duşanba - Juma, 09:00 - 17:00)'}
                  </p>
                </div>
                <a
                  href={`tel:${hotline.replace(/[^0-9+]/g, '')}`}
                  className="text-lg font-extrabold text-slate-900 hover:text-blue-800 transition-colors py-2.5 px-4 rounded-xl bg-slate-50 border border-slate-200 hover:border-blue-300 text-center"
                >
                  {hotline}
                </a>
              </div>

              {/* Agency Hotline 1253 */}
              <div className="bg-white rounded-2xl p-6 border border-slate-200 shadow-xs flex flex-col justify-between">
                <div>
                  <div className="w-11 h-11 rounded-xl bg-amber-50 border border-amber-200/80 text-amber-800 flex items-center justify-center mb-4">
                    <ShieldAlert size={22} />
                  </div>
                  <h4 className="text-base font-bold text-slate-900 mb-1">
                    {lang === 'ru' ? 'Call-центр Агентства' : lang === 'en' ? 'Agency Call Center' : 'Korrupsiyaga qarşi kuraşiş agentligi'}
                  </h4>
                  <p className="text-xs text-slate-500 mb-5">
                    {lang === 'ru' ? 'Республиканский колл-центр' : lang === 'en' ? 'Republican national call center' : 'Respublika yagona qisqa raqami (24/7)'}
                  </p>
                </div>
                <a
                  href={`tel:${agencyHotline}`}
                  className="text-lg font-extrabold text-slate-900 hover:text-blue-800 transition-colors py-2.5 px-4 rounded-xl bg-slate-50 border border-slate-200 hover:border-blue-300 text-center"
                >
                  {agencyHotline}
                </a>
              </div>

              {/* Online Form Button */}
              <div className="bg-white rounded-2xl p-6 border border-slate-200 shadow-xs flex flex-col justify-between">
                <div>
                  <div className="w-11 h-11 rounded-xl bg-slate-100 border border-slate-200 text-slate-800 flex items-center justify-center mb-4">
                    <MessageSquare size={22} />
                  </div>
                  <h4 className="text-base font-bold text-slate-900 mb-1">
                    {lang === 'ru' ? 'Онлайн обращение' : lang === 'en' ? 'Online Reporting' : 'Onlayn murojaat yuboriş'}
                  </h4>
                  <p className="text-xs text-slate-500 mb-5">
                    {lang === 'ru' ? 'Через виртуальную приёмную' : lang === 'en' ? 'Via Virtual Reception' : 'Virtual qabulxona orqali elektron murojaat'}
                  </p>
                </div>
                <Link
                  to="/virtual-qabulxona/murojaat"
                  className="inline-flex items-center justify-center gap-2 py-2.5 px-4 rounded-xl bg-blue-900 hover:bg-blue-800 text-white font-bold text-sm transition-colors"
                >
                  <span>{lang === 'ru' ? 'Отправить обращение' : lang === 'en' ? 'Submit a Report' : 'Murojaat yuboriş'}</span>
                  <ArrowRight size={16} />
                </Link>
              </div>
            </div>

            {/* Additional Contact Channels & Legal Guarantee Notice */}
            <div className="bg-white rounded-2xl p-6 sm:p-8 border border-slate-200 shadow-xs flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
              <div className="space-y-2">
                <h3 className="text-lg font-bold text-slate-900 border-l-4 border-blue-800 pl-3">
                  {lang === 'ru' ? 'Конфиденциальность гарантируется законом' : lang === 'en' ? 'Confidentiality Guaranteed by Law' : 'Murojaatchi shaxsi sir saqlanishi qonun bilan kafolatlanadi'}
                </h3>
                <p className="text-slate-600 text-sm max-w-2xl leading-relaxed">
                  {lang === 'ru'
                    ? 'В соответствии со статьей 28 Закона Республики Узбекистан «О противодействии коррупции», лицам, сообщившим о фактах коррупции, гарантируется правовая защита и конфиденциальность.'
                    : lang === 'en'
                    ? 'In accordance with Article 28 of the Law on Combating Corruption, individuals reporting corruption violations are guaranteed legal protection and confidentiality.'
                    : 'Özbekiston Respublikasining «Korrupsiyaga qarşi kuraşiş töğrisida»gi Qonuni 28-moddasiga muvofiq, korrupsiyaga oid huquqbuzarliklar töğrisida xabar bergan şaxslar davlat himoyasida böladi va ularning şaxsiga doir ma’lumotlar sir saqlanadi.'}
                </p>
              </div>

              <div className="flex flex-col sm:flex-row gap-3 w-full md:w-auto shrink-0">
                {telegramBot && (
                  <a
                    href={telegramBot}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-blue-900 hover:bg-blue-800 text-white font-bold text-xs sm:text-sm transition-colors"
                  >
                    <Send size={15} />
                    <span>Telegram Bot</span>
                  </a>
                )}

                <a
                  href={`mailto:${email}`}
                  className="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold text-xs sm:text-sm border border-slate-200 transition-colors"
                >
                  <Mail size={15} />
                  <span>{email}</span>
                </a>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Internal Document Full-Text Modal */}
      {activeInternalDoc && (
        <div
          className="fixed inset-0 z-[100] flex items-center justify-center p-2 sm:p-6 bg-slate-900/70 backdrop-blur-sm"
          onClick={() => setActiveInternalDoc(null)}
        >
          <div
            className="bg-white w-full max-w-4xl max-h-[92vh] rounded-2xl flex flex-col overflow-hidden shadow-2xl"
            onClick={e => e.stopPropagation()}
          >
            {/* Header */}
            <div className="flex justify-between items-center px-5 sm:px-6 py-4 border-b border-slate-200 bg-slate-50 shrink-0">
              <div className="min-w-0 pr-3">
                <div className="flex items-center gap-2 text-xs text-slate-500">
                  <span className="font-bold uppercase tracking-wider text-blue-800">
                    {activeInternalDoc.document_number || (lang === 'ru' ? 'Внутренний документ' : lang === 'en' ? 'Internal Document' : 'Içki hujjat')}
                  </span>
                  <span>•</span>
                  <span>{activeInternalDoc.date || '2025'}</span>
                </div>
                <h3 className="font-bold text-slate-900 text-base sm:text-lg truncate mt-0.5">
                  {getLoc(activeInternalDoc, 'title') || activeInternalDoc.title}
                </h3>
              </div>

              <button
                onClick={() => setActiveInternalDoc(null)}
                className="w-9 h-9 flex items-center justify-center rounded-lg bg-slate-200/70 text-slate-600 hover:bg-slate-300 hover:text-slate-900 transition-colors shrink-0 cursor-pointer"
                title={t('common.close')}
              >
                <X size={20} />
              </button>
            </div>

            {/* Modal Content - Scrollable Text */}
            <div className="flex-1 overflow-y-auto p-5 sm:p-8 bg-white text-slate-800">
              <div className="max-w-none text-sm sm:text-base space-y-0.5">
                {renderFormattedDocText(getDocTextContent(activeInternalDoc))}
              </div>
            </div>

            {/* Footer */}
            <div className="px-6 py-3.5 border-t border-slate-200 bg-slate-50 flex flex-wrap items-center justify-between gap-3 shrink-0 text-xs text-slate-600">
              <span>{lang === 'ru' ? 'Телефон доверия:' : lang === 'en' ? 'Hotline:' : 'Işonç telefoni:'} <strong className="text-slate-900">{hotline}</strong></span>
              <div className="flex items-center gap-2 ml-auto">
                <button
                  type="button"
                  onClick={() => downloadInternalDocAsWord(activeInternalDoc)}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-blue-900 hover:bg-blue-800 text-white font-bold text-sm transition-colors cursor-pointer"
                >
                  <Download size={15} />
                  <span>{t('common.download')}</span>
                </button>
                <button
                  onClick={() => setActiveInternalDoc(null)}
                  className="px-5 py-2 rounded-xl bg-slate-800 hover:bg-slate-900 text-white font-bold text-sm transition-colors cursor-pointer"
                >
                  {t('common.close')}
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Post Detail Modal */}
      {selectedPost && (
        <div
          className="fixed inset-0 z-[100] flex items-center justify-center p-2 sm:p-6 bg-slate-900/70 backdrop-blur-sm"
          onClick={() => setSelectedPost(null)}
        >
          <div
            className="bg-white w-full max-w-4xl max-h-[92vh] rounded-2xl flex flex-col overflow-hidden shadow-2xl"
            onClick={e => e.stopPropagation()}
          >
            {/* Header */}
            <div className="flex justify-between items-center px-5 sm:px-6 py-4 border-b border-slate-200 bg-slate-50 shrink-0">
              <div className="min-w-0 pr-3">
                <div className="flex items-center gap-2 text-xs text-slate-500">
                  <span className="flex items-center gap-1 font-semibold text-blue-800">
                    <Calendar size={13} />
                    {selectedPost.date || '2025'}
                  </span>
                  <span>•</span>
                  <span className="flex items-center gap-1">
                    <Eye size={13} />
                    {(selectedPost.views_count || 0) + 1} {lang === 'ru' ? 'просмотров' : lang === 'en' ? 'views' : 'körildi'}
                  </span>
                </div>
                <h3 className="font-bold text-slate-900 text-base sm:text-lg truncate mt-0.5">
                  {getLoc(selectedPost, 'title') || selectedPost.title}
                </h3>
              </div>

              <button
                onClick={() => setSelectedPost(null)}
                className="w-9 h-9 flex items-center justify-center rounded-lg bg-slate-200/70 text-slate-600 hover:bg-slate-300 hover:text-slate-900 transition-colors shrink-0 cursor-pointer"
                title={t('common.close')}
              >
                <X size={20} />
              </button>
            </div>

            {/* Modal Body */}
            <div className="flex-1 overflow-y-auto p-5 sm:p-8 space-y-6 bg-white text-slate-800">
              {/* Media Carousel / Gallery */}
              {(() => {
                const modalImages = getPostAllImages(selectedPost);
                if (modalImages.length === 0) return null;
                const activeImg = modalImages[currentModalImgIdx] || modalImages[0];

                return (
                  <div className="space-y-3">
                    <div className="relative rounded-2xl overflow-hidden bg-slate-950 flex items-center justify-center max-h-[460px] aspect-video sm:aspect-[16/10] w-full border border-slate-200 shadow-xs">
                      <img
                        src={activeImg}
                        alt={getLoc(selectedPost, 'title')}
                        className="max-w-full max-h-[460px] object-contain cursor-zoom-in transition-all duration-300"
                        onClick={() => setZoomedImage(activeImg)}
                      />
                      
                      {modalImages.length > 1 && (
                        <>
                          <button
                            onClick={e => {
                              e.stopPropagation();
                              setCurrentModalImgIdx(prev => (prev === 0 ? modalImages.length - 1 : prev - 1));
                            }}
                            className="absolute left-3 top-1/2 -translate-y-1/2 w-9 h-9 rounded-full bg-black/60 hover:bg-black/90 text-white flex items-center justify-center shadow-md transition-all cursor-pointer"
                          >
                            <ChevronLeft size={20} />
                          </button>
                          <button
                            onClick={e => {
                              e.stopPropagation();
                              setCurrentModalImgIdx(prev => (prev === modalImages.length - 1 ? 0 : prev + 1));
                            }}
                            className="absolute right-3 top-1/2 -translate-y-1/2 w-9 h-9 rounded-full bg-black/60 hover:bg-black/90 text-white flex items-center justify-center shadow-md transition-all cursor-pointer"
                          >
                            <ChevronRight size={20} />
                          </button>
                          <div className="absolute bottom-3 left-1/2 -translate-x-1/2 px-3 py-1 rounded-full bg-black/70 backdrop-blur-xs text-white text-xs font-semibold">
                            {currentModalImgIdx + 1} / {modalImages.length}
                          </div>
                        </>
                      )}
                    </div>

                    {/* Thumbnails row */}
                    {modalImages.length > 1 && (
                      <div className="flex gap-2 overflow-x-auto py-1 no-scrollbar">
                        {modalImages.map((imgUrl, i) => (
                          <button
                            key={i}
                            onClick={() => setCurrentModalImgIdx(i)}
                            className={`w-16 h-14 sm:w-20 sm:h-16 rounded-xl overflow-hidden shrink-0 border-2 transition-all ${
                              currentModalImgIdx === i ? 'border-blue-700 shadow-xs' : 'border-slate-200 opacity-70 hover:opacity-100'
                            }`}
                          >
                            <img src={imgUrl} alt="" className="w-full h-full object-cover" />
                          </button>
                        ))}
                      </div>
                    )}
                  </div>
                );
              })()}

              {/* Title */}
              <h2 className="text-xl sm:text-2xl font-bold text-slate-900 leading-snug">
                {getLoc(selectedPost, 'title') || selectedPost.title}
              </h2>

              {/* Body Content */}
              {(() => {
                const rawBody = getLoc(selectedPost, 'content') || selectedPost.content || '';
                const hasHtml = /<[a-z][\s\S]*>/i.test(rawBody);
                return hasHtml ? (
                  <div
                    className="prose prose-slate max-w-none text-sm sm:text-base leading-relaxed text-slate-700 [&>p]:mb-4"
                    dangerouslySetInnerHTML={{ __html: sanitizeHtml(rawBody) }}
                  />
                ) : (
                  <div className="prose prose-slate max-w-none text-sm sm:text-base leading-relaxed whitespace-pre-line text-slate-700">
                    {rawBody}
                  </div>
                );
              })()}
            </div>

            {/* Footer */}
            <div className="px-6 py-3.5 border-t border-slate-200 bg-slate-50 flex items-center justify-between shrink-0">
              <Link
                to="/virtual-qabulxona/murojaat"
                onClick={() => setSelectedPost(null)}
                className="inline-flex items-center gap-2 text-xs font-bold text-blue-800 hover:underline"
              >
                <Send size={14} />
                <span>{lang === 'ru' ? 'Отправить обращение' : lang === 'en' ? 'Submit a Report' : 'Murojaat yuboriş'}</span>
              </Link>

              <button
                onClick={() => setSelectedPost(null)}
                className="px-5 py-2 rounded-xl bg-slate-800 hover:bg-slate-900 text-white font-bold text-sm transition-colors cursor-pointer"
              >
                {t('common.close')}
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Image Zoom Modal */}
      <ImageModal
        images={zoomedImage ? [zoomedImage] : []}
        initialIndex={0}
        isOpen={Boolean(zoomedImage)}
        onClose={() => setZoomedImage(null)}
      />

      {/* PDF Document Viewer Modal */}
      {activeDocUrl && (
        <DocumentViewer
          url={activeDocUrl}
          onClose={() => setActiveDocUrl(null)}
        />
      )}
    </div>
  );
};

export default AntiCorruption;
