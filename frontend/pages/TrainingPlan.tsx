import React, { useState, useEffect } from 'react';
import { useLocation, Link } from 'react-router-dom';
import { ArrowLeft, Info, Search, Eye, FileText, ChevronDown, ChevronRight, Calendar } from 'lucide-react';
import DocumentViewer from '../components/DocumentViewer';
import { useApp } from '../context/AppContext';
import { useTranslation } from 'react-i18next';
import { formatDate } from '../services/dateUtils';
import { backend } from '../services/backend';
import { TrainingPlanItem } from '../types';
import { toNewUzbekAlphabet } from '../utils';
import { TRAINING_PLAN_SCHEDULE, TrainingPlanScheduleTrainee, TrainingPlanScheduleYear } from '../data/trainingPlanSchedule';

interface DirectionGroup {
  directionKey: string;
  courseNameUz: string;
  items: TrainingPlanScheduleTrainee[];
}

function groupTraineesByDirection(trainees: TrainingPlanScheduleTrainee[]): DirectionGroup[] {
  const groups: DirectionGroup[] = [];
  const indexByKey = new Map<string, number>();

  for (const trainee of trainees) {
    const existingIndex = indexByKey.get(trainee.directionKey);
    if (existingIndex === undefined) {
      indexByKey.set(trainee.directionKey, groups.length);
      groups.push({
        directionKey: trainee.directionKey,
        courseNameUz: trainee.courseNameUz,
        items: [trainee],
      });
    } else {
      groups[existingIndex].items.push(trainee);
    }
  }

  return groups;
}

const STATUS_STYLE_MAP: Record<string, { bg: string; text: string; border: string; icon: string }> = {
  completed: {
    bg: 'bg-emerald-50',
    text: 'text-emerald-700',
    border: 'border-emerald-200',
    icon: '✓',
  },
  moved: {
    bg: 'bg-amber-50',
    text: 'text-amber-800',
    border: 'border-amber-200',
    icon: '↻',
  },
  moved_in: {
    bg: 'bg-emerald-100',
    text: 'text-emerald-800',
    border: 'border-emerald-300',
    icon: '✓',
  },
  excused_absent: {
    bg: 'bg-orange-50',
    text: 'text-orange-800',
    border: 'border-orange-200',
    icon: '!',
  },
  unexcused_absent: {
    bg: 'bg-rose-50',
    text: 'text-rose-700',
    border: 'border-rose-200',
    icon: '✕',
  },
  planned: {
    bg: 'bg-slate-100',
    text: 'text-slate-700',
    border: 'border-slate-200',
    icon: '•',
  },
};

function renderTraineeStatus(
  t: (key: string, opts?: any) => string,
  opts: {
    attendanceStatus?: string;
    statusLabel?: string;
    statusNote?: string;
    certificateNumber?: string;
    movedToYear?: number | null;
    movedToMonth?: string;
    movedFromYear?: number | null;
    movedFromMonth?: string;
  },
) {
  const code = opts.attendanceStatus && STATUS_STYLE_MAP[opts.attendanceStatus] ? opts.attendanceStatus : 'planned';
  const style = STATUS_STYLE_MAP[code];

  let label = opts.statusLabel || t('training_plan.status_planned');
  if (code === 'planned') {
    label = t('training_plan.status_planned');
  } else if (code === 'completed') {
    label = opts.certificateNumber
      ? t('training_plan.status_completed_cert', { cert: opts.certificateNumber })
      : t('training_plan.status_completed');
  } else if (code === 'moved') {
    label = opts.movedToMonth
      ? t('training_plan.status_moved_to', {
          year: opts.movedToYear || '',
          month: t(`training_plan.months.${opts.movedToMonth}`, opts.movedToMonth),
        })
      : t('training_plan.status_moved');
  } else if (code === 'moved_in') {
    label = opts.movedFromMonth
      ? t('training_plan.status_moved_from', {
          year: opts.movedFromYear || '',
          month: t(`training_plan.months.${opts.movedFromMonth}`, opts.movedFromMonth),
        })
      : t('training_plan.status_moved_in');
  } else if (code === 'excused_absent') {
    label = t('training_plan.status_excused_absent');
  } else if (code === 'unexcused_absent') {
    label = t('training_plan.status_unexcused_absent');
  }

  return (
    <div className="space-y-1">
      <span
        className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 text-xs font-semibold ${style.bg} ${style.text} ${style.border}`}
      >
        <span aria-hidden="true">{style.icon}</span>
        <span>{label}</span>
      </span>
      {opts.statusNote && (
        <p className="text-xs text-slate-600 leading-snug">
          <span className="font-semibold text-slate-700">{t('training_plan.note_label')}:</span> {opts.statusNote}
        </p>
      )}
    </div>
  );
}

const CALENDAR_MONTHS = [
  { key: 'yanvar', num: '01', fallback: 'Yanvar' },
  { key: 'fevral', num: '02', fallback: 'Fevral' },
  { key: 'mart', num: '03', fallback: 'Mart' },
  { key: 'aprel', num: '04', fallback: 'Aprel' },
  { key: 'may', num: '05', fallback: 'May' },
  { key: 'iyun', num: '06', fallback: 'Iyun' },
  { key: 'iyul', num: '07', fallback: 'Iyul' },
  { key: 'avgust', num: '08', fallback: 'Avgust' },
  { key: 'sentabr', num: '09', fallback: 'Sentabr' },
  { key: 'oktabr', num: '10', fallback: 'Oktabr' },
  { key: 'noyabr', num: '11', fallback: 'Noyabr' },
  { key: 'dekabr', num: '12', fallback: 'Dekabr' },
];

const UZ_REGIONS = [
  { value: "Barçasi", key: "all" },
  { value: "Toshkent shahri", key: "tashkent_city" },
  { value: "Toshkent viloyati", key: "tashkent_region" },
  { value: "Sirdaryo viloyati", key: "sirdaryo" },
  { value: "Jizzax viloyati", key: "jizzakh" },
  { value: "Samarqand viloyati", key: "samarkand" },
  { value: "Qashqadaryo viloyati", key: "kashkadarya" },
  { value: "Surxondaryo viloyati", key: "surkhandarya" },
  { value: "Buxoro viloyati", key: "bukhara" },
  { value: "Navoiy viloyati", key: "navoi" },
  { value: "Xorazm viloyati", key: "khorezm" },
  { value: "Andijon viloyati", key: "andijan" },
  { value: "Namangan viloyati", key: "namangan" },
  { value: "Farğona viloyati", key: "fergana" },
  { value: "Qoraqalpoğiston Respublikasi", key: "karakalpakstan" }
];

const TrainingPlan: React.FC = () => {
  const { t, i18n } = useTranslation();
  const { documents, aboutContent, trainingPlanRecords } = useApp();
  const location = useLocation();

  const regDocs = documents.filter((doc) => doc.category === 'regulatory');

  // PD Plans search state (UZCERT & OWASP Top 10 PII Protection)
  const [searchTerm, setSearchTerm] = useState('');
  const [searchRegion, setSearchRegion] = useState('Barçasi');
  const [pdSearchResults, setPdSearchResults] = useState<TrainingPlanItem[]>([]);
  const [hasSearched, setHasSearched] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [searchError, setSearchError] = useState<string | null>(null);
  const [viewDoc, setViewDoc] = useState<string | null>(null);
  const [expandedYear, setExpandedYear] = useState<string | null>(null);
  const [expandedMonth, setExpandedMonth] = useState<string | null>(null);
  const [expandedDirection, setExpandedDirection] = useState<string | null>(null);
  const [scheduleData, setScheduleData] = useState<TrainingPlanScheduleYear[]>(TRAINING_PLAN_SCHEDULE);

  useEffect(() => {
    let active = true;
    backend.getTrainingPlanSchedule().then((data) => {
      if (active && Array.isArray(data) && data.length > 0) {
        setScheduleData(data);
      }
    }).catch(() => {});
    return () => {
      active = false;
    };
  }, []);

  const executeSearch = async (term: string, region: string) => {
    const trimmed = term.trim();
    if (trimmed.length < 3) {
      setSearchError(t('training_plan.min_chars', "Qidiruv uçun kamida 3 ta belgi kiriting"));
      setPdSearchResults([]);
      setHasSearched(true);
      return;
    }
    setSearchError(null);
    setIsLoading(true);
    setHasSearched(true);
    try {
      const results = await backend.searchTrainingPlan(trimmed, region);
      setPdSearchResults(results);
    } catch (err: any) {
      console.error(err);
      setSearchError(err?.message || t('common.error', "Xatolik yuz berdi"));
      setPdSearchResults([]);
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    const params = new URLSearchParams(location.search);
    const query = params.get('q');
    if (query && query.trim().length >= 3) {
      setSearchTerm(query);
      executeSearch(query, searchRegion);
    }
  }, [location.search]);

  const handlePdSearch = (e: React.FormEvent) => {
    e.preventDefault();
    executeSearch(searchTerm, searchRegion);
  };

  return (
    <div className="min-h-screen bg-slate-50">
      <div className="bg-gradient-to-r from-slate-900 via-blue-950 to-blue-900 text-white py-14">
        <div className="container mx-auto px-4 sm:px-6">
          <Link to="/" className="inline-flex items-center gap-2 text-blue-200 hover:text-white mb-5 transition-colors text-sm font-medium">
            <ArrowLeft size={16} /> {t('training_plan.back')}
          </Link>
          <h1 className="text-3xl md:text-4xl font-extrabold tracking-tight mb-2">{t('training_plan.title')}</h1>
          <p className="text-slate-300 text-base md:text-lg">{t('training_plan.subtitle')}</p>
        </div>
      </div>

      <div className="container mx-auto px-4 sm:px-6 py-10">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2 space-y-8">
            {/* PD Plans Search Section */}
            <section className="rounded-2xl bg-white p-4 sm:p-6 md:p-8 shadow-xs border border-slate-200">
              <h2 className="mb-5 sm:mb-6 flex items-center gap-2.5 text-lg sm:text-2xl font-bold text-slate-900">
                <Search className="text-blue-700" size={22} /> {t('training_plan.search_title')}
              </h2>
              <form onSubmit={handlePdSearch} className="mb-8 flex flex-col gap-3 sm:flex-row">
                <input
                  type="text"
                  placeholder={t('training_plan.search_placeholder')}
                  className="flex-grow rounded-xl border border-slate-300 px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/20 focus:border-blue-600"
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                />
                <select
                  value={searchRegion}
                  onChange={(e) => setSearchRegion(e.target.value)}
                  className="rounded-xl border border-slate-300 px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/20 focus:border-blue-600"
                >
                  {UZ_REGIONS.map(region => (
                    <option key={region.value} value={region.value}>
                      {t(`training_plan.regions.${region.key}`, region.value)}
                    </option>
                  ))}
                </select>
                <button type="submit" disabled={isLoading} className="rounded-xl bg-blue-800 px-8 py-3 text-sm font-bold text-white transition-colors hover:bg-blue-900 whitespace-nowrap disabled:opacity-50">
                  {isLoading ? t('common.loading', 'Yuklanmoqda...') : t('training_plan.search_btn')}
                </button>
              </form>
              {searchError && (
                <div className="mb-6 p-4 rounded-xl bg-amber-50 border border-amber-200 text-amber-800 text-sm">
                  {searchError}
                </div>
              )}

              {hasSearched && (
                <div>
                  {pdSearchResults.length > 0 ? (
                    <>
                      {/* Mobile cards */}
                      <div className="space-y-3 md:hidden">
                        {pdSearchResults.map((item) => {
                          const foundReg = UZ_REGIONS.find(r => toNewUzbekAlphabet(r.value) === toNewUzbekAlphabet(item.region));
                          const regLabel = foundReg ? t(`training_plan.regions.${foundReg.key}`, item.region) : (item.region || '-');
                          return (
                            <div key={item.id} className="rounded-xl border border-slate-200 bg-slate-50/70 p-4 space-y-2">
                              <div className="font-bold text-slate-900 text-base">{item.fullName}</div>
                              <div className="text-xs text-slate-600">{item.workplace}</div>
                              <div className="flex flex-wrap gap-2 text-xs">
                                <span className="rounded-md bg-white border border-slate-200 px-2 py-0.5 text-slate-700">{regLabel}</span>
                                <span className="rounded-md bg-blue-50 border border-blue-200 px-2 py-0.5 text-blue-800 font-medium">{item.courseName}</span>
                                <span className="rounded-md bg-white border border-slate-200 px-2 py-0.5 text-slate-600">{item.lastTrainingDate.replace(' 00:00:00', '') || '-'}</span>
                              </div>
                              <div className="pt-1">
                                {renderTraineeStatus(t, {
                                  attendanceStatus: item.attendanceStatus,
                                  statusLabel: item.statusLabel || item.status,
                                  statusNote: item.statusNote,
                                  certificateNumber: item.certificateNumber,
                                  movedToYear: item.movedToYear,
                                  movedToMonth: item.movedToMonth,
                                })}
                              </div>
                            </div>
                          );
                        })}
                      </div>

                      {/* Desktop table */}
                      <div className="hidden md:block overflow-x-auto">
                        <table className="w-full text-left text-sm">
                          <thead className="bg-gray-50 uppercase text-gray-500 rounded-t-xl">
                            <tr>
                              <th className="border-b px-4 py-3">{t('training_plan.col_name')}</th>
                              <th className="border-b px-4 py-3">{t('training_plan.col_region')}</th>
                              <th className="border-b px-4 py-3">{t('training_plan.col_workplace')}</th>
                              <th className="border-b px-4 py-3">{t('training_plan.col_course')}</th>
                              <th className="border-b px-4 py-3">{t('training_plan.col_duration')}</th>
                              <th className="border-b px-4 py-3">{t('training_plan.col_status')}</th>
                            </tr>
                          </thead>
                          <tbody className="divide-y">
                            {pdSearchResults.map((item) => (
                              <tr key={item.id} className="transition-colors hover:bg-emerald-50">
                                <td className="px-4 py-4 font-medium text-gray-900">{item.fullName}</td>
                                <td className="px-4 py-4 text-gray-600">
                                  {(() => {
                                    const foundReg = UZ_REGIONS.find(r => toNewUzbekAlphabet(r.value) === toNewUzbekAlphabet(item.region));
                                    return foundReg ? t(`training_plan.regions.${foundReg.key}`, item.region) : (item.region || '-');
                                  })()}
                                </td>
                                <td className="px-4 py-4 text-gray-600">{item.workplace}</td>
                                <td className="px-4 py-4 text-gray-600">{item.courseName}</td>
                                <td className="px-4 py-4 text-gray-600">
                                  {item.lastTrainingDate.replace(' 00:00:00', '') || '-'}
                                </td>
                                <td className="px-4 py-4">
                                  {renderTraineeStatus(t, {
                                    attendanceStatus: item.attendanceStatus,
                                    statusLabel: item.statusLabel || item.status,
                                    statusNote: item.statusNote,
                                    certificateNumber: item.certificateNumber,
                                    movedToYear: item.movedToYear,
                                    movedToMonth: item.movedToMonth,
                                  })}
                                </td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    </>
                  ) : (
                    <div className="rounded-xl bg-gray-50 py-10 text-center text-gray-500">
                      {t('training_plan.no_results')}
                    </div>
                  )}
                </div>
              )}
            </section>

            <section className="rounded-2xl border border-slate-200 bg-white p-4 sm:p-6 md:p-8 shadow-sm">
              <h2 className="mb-6 flex items-center gap-2.5 text-xl sm:text-2xl font-bold text-blue-900">
                <Calendar className="text-blue-700" size={22} /> {t('training_plan.schedule_title')}
              </h2>
              <div className="space-y-4">
                {scheduleData.map((yearItem) => {
                  const isYearOpen = expandedYear === yearItem.year;
                  const monthMap = new Map(yearItem.months.map((m) => [m.key, m]));
                  const activeMonthKey =
                    expandedMonth && expandedMonth.startsWith(`${yearItem.year}-`)
                      ? expandedMonth.slice(yearItem.year.length + 1)
                      : null;
                  const selectedMonthObj = activeMonthKey ? monthMap.get(activeMonthKey) || null : null;
                  const selectedMonthGroups = selectedMonthObj
                    ? groupTraineesByDirection(selectedMonthObj.trainees)
                    : [];

                  return (
                    <div
                      key={yearItem.year}
                      className={`rounded-2xl border transition-all ${
                        isYearOpen
                          ? 'border-blue-200 bg-slate-50/70'
                          : 'border-slate-200 bg-slate-50/50 hover:border-blue-300 hover:bg-white shadow-sm'
                      }`}
                    >
                      <button
                        type="button"
                        aria-expanded={isYearOpen}
                        onClick={() => {
                          setExpandedYear(isYearOpen ? null : yearItem.year);
                          setExpandedMonth(null);
                          setExpandedDirection(null);
                        }}
                        className="flex w-full flex-wrap items-center justify-between gap-3 p-4 sm:p-5 text-left"
                      >
                        <span className="flex items-center gap-3">
                          <span
                            className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-xl border transition-colors ${
                              isYearOpen
                                ? 'border-blue-800 bg-blue-800 text-white'
                                : 'border-slate-200 bg-white text-blue-800'
                            }`}
                          >
                            {isYearOpen ? <ChevronDown size={18} /> : <ChevronRight size={18} />}
                          </span>
                          <span className="text-base sm:text-lg font-bold text-slate-900">
                            {t('training_plan.year_item', { year: yearItem.year })}
                          </span>
                        </span>
                        <span className="flex items-center gap-2">
                          <span className="rounded-lg border border-slate-200 bg-white px-3 py-1 text-xs sm:text-sm font-semibold text-slate-700">
                            {t('training_plan.months_count', { count: yearItem.months.length })}
                          </span>
                          <span className="rounded-lg border border-blue-200 bg-blue-50 px-3 py-1 text-xs sm:text-sm font-bold text-blue-800">
                            {t('training_plan.trainees_count', { count: yearItem.totalCount })}
                          </span>
                        </span>
                      </button>

                      {isYearOpen && (
                        <div className="px-4 pb-5 sm:px-5 sm:pb-6 pt-1 space-y-5">
                          {/* 12-Month Calendar Grid */}
                          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
                            {CALENDAR_MONTHS.map((calMonth) => {
                              const monthData = monthMap.get(calMonth.key);
                              const hasCourses = Boolean(monthData && monthData.trainees.length > 0);
                              const monthCompositeKey = `${yearItem.year}-${calMonth.key}`;
                              const isMonthSelected = expandedMonth === monthCompositeKey;
                              const dirCount = monthData ? groupTraineesByDirection(monthData.trainees).length : 0;

                              return (
                                <button
                                  key={calMonth.key}
                                  type="button"
                                  disabled={!hasCourses}
                                  aria-expanded={hasCourses ? isMonthSelected : undefined}
                                  onClick={() => {
                                    if (!hasCourses) return;
                                    setExpandedMonth(isMonthSelected ? null : monthCompositeKey);
                                    setExpandedDirection(null);
                                  }}
                                  className={`group flex flex-col overflow-hidden rounded-xl border text-left transition-all ${
                                    !hasCourses
                                      ? 'cursor-default border-dashed border-slate-200 bg-slate-100/70 opacity-70'
                                      : isMonthSelected
                                      ? 'border-blue-600 bg-white shadow-md ring-2 ring-blue-500/20'
                                      : 'border-slate-200 bg-white shadow-sm hover:border-blue-400 hover:shadow'
                                  }`}
                                >
                                  <div
                                    className={`flex items-center justify-between px-3 py-2 border-b text-xs font-bold uppercase tracking-wide ${
                                      !hasCourses
                                        ? 'border-slate-200 bg-slate-100 text-slate-400'
                                        : isMonthSelected
                                        ? 'border-blue-700 bg-blue-800 text-white'
                                        : 'border-slate-100 bg-slate-50 text-blue-900 group-hover:bg-blue-50'
                                    }`}
                                  >
                                    <span className="truncate">
                                      {t(`training_plan.months.${calMonth.key}`, calMonth.fallback)}
                                    </span>
                                    <span
                                      className={`text-[11px] font-semibold ${
                                        !hasCourses
                                          ? 'text-slate-400'
                                          : isMonthSelected
                                          ? 'text-blue-100'
                                          : 'text-slate-400'
                                      }`}
                                    >
                                      {calMonth.num}
                                    </span>
                                  </div>
                                  <div className="p-3 flex flex-col justify-between gap-1.5 flex-grow">
                                    {hasCourses && monthData ? (
                                      <>
                                        <span className="text-sm sm:text-base font-extrabold text-slate-900">
                                          {t('training_plan.trainees_count', { count: monthData.trainees.length })}
                                        </span>
                                        <span className="text-xs font-medium text-blue-700">
                                          {t('training_plan.directions_count', { count: dirCount })}
                                        </span>
                                      </>
                                    ) : (
                                      <span className="text-xs font-medium text-slate-400 py-1">
                                        {t('training_plan.no_courses_month')}
                                      </span>
                                    )}
                                  </div>
                                </button>
                              );
                            })}
                          </div>

                          {/* Level 3 (Directions) -> Level 4 (Trainee List) for Selected Month */}
                          {selectedMonthObj && (
                            <div className="rounded-2xl border border-blue-200 bg-white p-4 sm:p-5 shadow-sm space-y-3">
                              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3">
                                <div>
                                  <h3 className="text-base sm:text-lg font-bold text-blue-900">
                                    {yearItem.year} · {t(`training_plan.months.${selectedMonthObj.key}`, selectedMonthObj.labelUz)}
                                  </h3>
                                  <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
                                    {t('training_plan.select_direction_hint')}
                                  </p>
                                </div>
                                <span className="rounded-full bg-blue-50 border border-blue-200 px-3 py-1 text-xs sm:text-sm font-bold text-blue-800">
                                  {t('training_plan.directions_count', { count: selectedMonthGroups.length })} · {t('training_plan.trainees_count', { count: selectedMonthObj.trainees.length })}
                                </span>
                              </div>

                              <div className="space-y-2.5">
                                {selectedMonthGroups.map((group) => {
                                  const dirCompositeKey = `${yearItem.year}-${selectedMonthObj.key}-${group.directionKey}`;
                                  const isDirOpen = expandedDirection === dirCompositeKey;
                                  const dirLabel = group.directionKey.startsWith('custom:')
                                    ? group.courseNameUz
                                    : t(`training_plan.directions.${group.directionKey}`, group.courseNameUz);
                                  const regularItems = group.items.filter((item) => !item.isMovedIn);
                                  const movedInItems = group.items.filter((item) => item.isMovedIn);

                                  return (
                                    <div
                                      key={group.directionKey}
                                      className={`rounded-xl border transition-all ${
                                        isDirOpen
                                          ? 'border-blue-300 bg-slate-50/80 shadow-sm'
                                          : 'border-slate-200 bg-slate-50/40 hover:border-blue-300 hover:bg-white'
                                      }`}
                                    >
                                      <button
                                        type="button"
                                        aria-expanded={isDirOpen}
                                        onClick={() => setExpandedDirection(isDirOpen ? null : dirCompositeKey)}
                                        className="flex w-full items-center justify-between gap-3 px-4 py-3 text-left"
                                      >
                                        <span className="flex items-center gap-2.5 min-w-0">
                                          <span
                                            className={`flex h-7 w-7 shrink-0 items-center justify-center rounded-lg transition-colors ${
                                              isDirOpen ? 'bg-blue-700 text-white' : 'bg-white border border-slate-200 text-blue-700'
                                            }`}
                                          >
                                            {isDirOpen ? <ChevronDown size={15} /> : <ChevronRight size={15} />}
                                          </span>
                                          <span className="text-sm sm:text-base font-bold text-slate-900 truncate">
                                            {dirLabel}
                                          </span>
                                        </span>
                                        <span className="flex items-center gap-1.5 shrink-0">
                                          {movedInItems.length > 0 && (
                                            <span className="rounded-lg border border-emerald-300 bg-emerald-50 px-2 py-1 text-xs font-bold text-emerald-700">
                                              {t('training_plan.moved_badge', { count: movedInItems.length })}
                                            </span>
                                          )}
                                          <span className="rounded-lg border border-blue-200 bg-blue-50 px-2.5 py-1 text-xs font-semibold text-blue-800">
                                            {t('training_plan.trainees_count', { count: regularItems.length })}
                                          </span>
                                        </span>
                                      </button>

                                      {isDirOpen && (
                                        <div className="border-t border-slate-200 p-3 sm:p-4 space-y-2.5">
                                          {regularItems.map((trainee, idx) => {
                                            const isMovedOut = Boolean(trainee.isMovedOut || trainee.attendanceStatus === 'moved');
                                            return (
                                              <div
                                                key={trainee.id}
                                                className={`flex flex-col sm:flex-row sm:items-start justify-between gap-2.5 sm:gap-4 rounded-xl border px-3.5 sm:px-4 py-3 transition-colors ${
                                                  isMovedOut
                                                    ? 'border-slate-200 bg-slate-100/80 opacity-60'
                                                    : 'border-slate-200 bg-white shadow-sm hover:border-blue-200'
                                                }`}
                                              >
                                                <div className="flex items-start gap-3 min-w-0">
                                                  <span className="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-slate-100 text-xs font-bold text-slate-700">
                                                    {idx + 1}
                                                  </span>
                                                  <div className="min-w-0 flex-1">
                                                    <p className={`text-sm sm:text-base font-bold leading-snug ${isMovedOut ? 'text-slate-600' : 'text-slate-900'}`}>
                                                      {trainee.fullName}
                                                    </p>
                                                    <p className="mt-0.5 text-xs sm:text-sm text-slate-600 leading-relaxed">
                                                      {trainee.workplace}
                                                    </p>
                                                    <div className="mt-2">
                                                      {renderTraineeStatus(t, {
                                                        attendanceStatus: trainee.attendanceStatus,
                                                        statusLabel: trainee.statusLabel,
                                                        statusNote: trainee.statusNote,
                                                        certificateNumber: trainee.certificateNumber,
                                                        movedToYear: trainee.movedToYear,
                                                        movedToMonth: trainee.movedToMonth,
                                                      })}
                                                    </div>
                                                  </div>
                                                </div>
                                                <div className="shrink-0 pl-10 sm:pl-0">
                                                  <span className="inline-flex items-center rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1 text-xs font-medium text-slate-700">
                                                    {trainee.regionKey
                                                      ? t(`training_plan.regions.${trainee.regionKey}`, trainee.regionUz)
                                                      : (trainee.regionUz || '-')}
                                                  </span>
                                                </div>
                                              </div>
                                            );
                                          })}

                                          {movedInItems.length > 0 && (
                                            <div className="mt-3 pt-3.5 border-t border-emerald-200/80 space-y-2.5">
                                              <div className="flex items-center justify-between gap-2">
                                                <span className="inline-flex items-center gap-2 text-xs sm:text-sm font-bold text-emerald-800">
                                                  <span className="h-2 w-2 rounded-full bg-emerald-600" />
                                                  {t('training_plan.moved_in_section')}
                                                </span>
                                                <span className="rounded-full border border-emerald-300 bg-emerald-100 px-2.5 py-0.5 text-xs font-bold text-emerald-800">
                                                  {t('training_plan.trainees_count', { count: movedInItems.length })}
                                                </span>
                                              </div>
                                              {movedInItems.map((trainee, idx) => (
                                                <div
                                                  key={trainee.id}
                                                  className="flex flex-col sm:flex-row sm:items-start justify-between gap-2.5 sm:gap-4 rounded-xl border border-emerald-300 bg-emerald-50/75 px-3.5 sm:px-4 py-3 shadow-sm transition-colors hover:border-emerald-400"
                                                >
                                                  <div className="flex items-start gap-3 min-w-0">
                                                    <span className="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-emerald-600 text-xs font-bold text-white">
                                                      {idx + 1}
                                                    </span>
                                                    <div className="min-w-0 flex-1">
                                                      <p className="text-sm sm:text-base font-bold text-emerald-950 leading-snug">
                                                        {trainee.fullName}
                                                      </p>
                                                      <p className="mt-0.5 text-xs sm:text-sm text-emerald-800/80 leading-relaxed">
                                                        {trainee.workplace}
                                                      </p>
                                                      <div className="mt-2">
                                                        {renderTraineeStatus(t, {
                                                          attendanceStatus: 'moved_in',
                                                          statusLabel: trainee.statusLabel,
                                                          statusNote: trainee.statusNote,
                                                          movedFromYear: trainee.movedFromYear,
                                                          movedFromMonth: trainee.movedFromMonth,
                                                        })}
                                                      </div>
                                                    </div>
                                                  </div>
                                                  <div className="shrink-0 pl-10 sm:pl-0">
                                                    <span className="inline-flex items-center rounded-lg border border-emerald-200 bg-white px-2.5 py-1 text-xs font-medium text-emerald-800">
                                                      {trainee.regionKey
                                                        ? t(`training_plan.regions.${trainee.regionKey}`, trainee.regionUz)
                                                        : (trainee.regionUz || '-')}
                                                    </span>
                                                  </div>
                                                </div>
                                              ))}
                                            </div>
                                          )}
                                        </div>
                                      )}
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            </section>

            <section className="rounded-2xl border bg-white p-8 shadow-sm">
              <h2 className="mb-6 text-2xl font-bold text-blue-900">{t('students.regulatory_title')}</h2>
              <div className="space-y-4">
                {regDocs.length > 0 ? regDocs.map((doc) => (
                  <div key={doc.id} className="group flex items-center justify-between rounded-xl border bg-gray-50 p-4 transition-all hover:border-blue-300">
                    <div className="flex items-center gap-4">
                      {doc.coverImageUrl ? (
                        <img src={doc.coverImageUrl} alt={doc.title} className="h-16 w-12 rounded object-cover" />
                      ) : (
                        <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-blue-50 text-blue-700 border border-blue-200/60">
                          <FileText size={20} />
                        </div>
                      )}
                      <div>
                        <h4 className="font-bold text-gray-900">{doc.title}</h4>
                        <p className="text-xs text-gray-500">{formatDate(doc.date, i18n.language)} {t('students.uploaded_suffix')}</p>
                      </div>
                    </div>
                    <button onClick={() => setViewDoc(doc.fileUrl)} className="text-blue-600 hover:text-blue-800" title={t('common.view')}><Eye size={20} /></button>
                  </div>
                )) : (
                  <div className="rounded-xl border-2 border-dashed py-10 text-center text-gray-500">
                    {t('students.no_regulatory')}
                  </div>
                )}
              </div>
            </section>
          </div>

          <div className="space-y-8">
            <div className="sticky top-24 rounded-2xl border border-amber-100 bg-amber-50 p-6">
              <h3 className="mb-6 flex items-center gap-2 text-xl font-bold text-amber-900">
                <Info className="text-amber-600" /> {t('students.notes_title')}
              </h3>
              <p className="whitespace-pre-wrap text-sm leading-relaxed text-amber-900">
                {aboutContent.studentNotes || t('students.notes_fallback')}
              </p>
            </div>
          </div>
        </div>
      </div>
      {viewDoc && <DocumentViewer url={viewDoc} onClose={() => setViewDoc(null)} />}
    </div>
  );
};

export default TrainingPlan;
