import {build} from 'esbuild';
import {execFileSync} from 'node:child_process';
const context = {departments: [{id: 1, name: 'Test department', description: '', detail_text: '', department_tasks: [], images: [], videos: []}], courses: [{id: '1', title: 'Test course', type: 'retraining', description: ''}], news: [], pdPlans: [], documents: [], aboutContent: {}, loading: false};
const result = await build({write: false, bundle: true, platform: 'node', format: 'cjs', define: {'import.meta.env': '{}'}, jsx: 'automatic', stdin: {
  resolveDir: process.cwd(), loader: 'tsx', contents: `
import React from 'react';
import {renderToString} from 'react-dom/server';
import {MemoryRouter} from 'react-router-dom';
import assert from 'node:assert/strict';
import Departments from './pages/Departments';
import Courses from './pages/Courses';
import Students from './pages/Students';
import TrainingPlan from './pages/TrainingPlan';
for (const Component of [Departments, Courses, Students, TrainingPlan]) {
  const html = renderToString(<MemoryRouter><Component /></MemoryRouter>);
  assert.ok(html.length > 100);
}
console.log('Departments, courses, certificate and training plan page render checks passed.');
`}, plugins: [{name: 'fixtures', setup(b) {
  b.onResolve({filter: /context\/AppContext$/}, () => ({path: 'context', namespace: 'fixtures'}));
  b.onResolve({filter: /^react-i18next$/}, () => ({path: 'translation', namespace: 'fixtures'}));
  b.onResolve({filter: /services\/backend$/}, () => ({path: 'backend', namespace: 'fixtures'}));
  b.onLoad({filter: /.*/, namespace: 'fixtures'}, ({path}) => ({contents:
    path === 'context' ? 'export const useApp = () => (' + JSON.stringify(context) + ');' :
    path === 'backend' ? 'export const BackendAPI = { searchTrainingPlan: async () => [], getTrainingPlanSchedule: async () => [] }; export const backend = BackendAPI;' :
    'export const useTranslation = () => ({t: key => key, i18n: {language: "uz"}});'
  }));
}}]});
process.stdout.write(execFileSync(process.execPath, ['--input-type=commonjs'], {input: result.outputFiles[0].text, encoding: 'utf8'}));
