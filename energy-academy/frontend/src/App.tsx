import React, { Suspense, lazy } from 'react';
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';
import { AppLayout } from './components/layout/AppLayout';
import { ToastProvider } from './components/ui/ToastProvider';
import { AuthProvider, RequireAuth } from './context/AuthContext';
import { ThemeProvider } from './context/ThemeContext';
import { I18nProvider } from './i18n/I18nContext';
import { DashboardPage } from './pages/DashboardPage';
import { HomePage } from './pages/HomePage';
import { LoginPage } from './pages/LoginPage';
import { ProfilePage } from './pages/ProfilePage';
import { RegisterPage } from './pages/RegisterPage';

// Route-level code splitting for heavy Three.js, Recharts, Research & Admin modules
const ThermalModulePage = lazy(() => import('./modules/thermal'));
const SolarModulePage = lazy(() => import('./modules/solar'));
const ElectricalModulePage = lazy(() => import('./modules/electrical'));
const AuditModulePage = lazy(() => import('./modules/audit'));
const Lab3DPage = lazy(() => import('./modules/lab3d'));
const AiTutorPage = lazy(() => import('./modules/ai_tutor'));
const ResearchCenterPage = lazy(() => import('./modules/research_center'));
const AdminDashboardPage = lazy(() => import('./pages/AdminDashboardPage'));
const VerifyCertificatePage = lazy(() => import('./pages/VerifyCertificatePage'));
const LeaderboardPage = lazy(() => import('./pages/LeaderboardPage'));

const RouteLoader: React.FC = () => (
  <div className="flex min-h-[40vh] items-center justify-center">
    <div className="flex items-center gap-3 rounded-2xl border border-slate-800 bg-slate-900/70 px-5 py-3 text-sm text-slate-300">
      <span className="h-2.5 w-2.5 animate-ping rounded-full bg-amber-400" />
      Modul yuklanmoqda...
    </div>
  </div>
);

export const AppRoutes: React.FC = () => {
  return (
    <AppLayout>
      <Suspense fallback={<RouteLoader />}>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />

          <Route
            path="/dashboard"
            element={
              <RequireAuth>
                <DashboardPage />
              </RequireAuth>
            }
          />
          <Route
            path="/profile"
            element={
              <RequireAuth>
                <ProfilePage />
              </RequireAuth>
            }
          />
          <Route
            path="/admin"
            element={
              <RequireAuth>
                <AdminDashboardPage />
              </RequireAuth>
            }
          />

          <Route path="/modules/thermal" element={<ThermalModulePage />} />
          <Route path="/modules/solar" element={<SolarModulePage />} />
          <Route path="/modules/electrical" element={<ElectricalModulePage />} />
          <Route path="/modules/audit" element={<AuditModulePage />} />
          <Route path="/lab3d" element={<Lab3DPage />} />
          <Route path="/ai-tutor" element={<AiTutorPage />} />
          <Route path="/research-center" element={<ResearchCenterPage />} />
          <Route path="/verify" element={<VerifyCertificatePage />} />
          <Route path="/verify/:serial" element={<VerifyCertificatePage />} />
          <Route path="/leaderboard" element={<LeaderboardPage />} />

          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Suspense>
    </AppLayout>
  );
};

export const AppProviders: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  return (
    <ThemeProvider>
      <I18nProvider>
        <ToastProvider>
          <AuthProvider>{children}</AuthProvider>
        </ToastProvider>
      </I18nProvider>
    </ThemeProvider>
  );
};

export const App: React.FC = () => {
  return (
    <AppProviders>
      <BrowserRouter>
        <AppRoutes />
      </BrowserRouter>
    </AppProviders>
  );
};

export default App;
