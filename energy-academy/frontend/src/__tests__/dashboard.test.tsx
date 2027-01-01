import React from 'react';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { AppProviders, AppRoutes } from '../App';
import { authApi, type User } from '../api/auth';
import { apiClient, setTokens } from '../api/client';
import { EngineeringChartCard } from '../components/ui/EngineeringChartCard';
import { ErrorBoundary } from '../components/ui/ErrorBoundary';
import { LoadingSkeleton } from '../components/ui/LoadingSkeleton';
import { Modal } from '../components/ui/Modal';
import { ModuleTabs } from '../components/ui/ModuleTabs';
import { WebGLErrorBoundary } from '../components/ui/WebGLErrorBoundary';
import { THEME_STORAGE_KEY } from '../context/ThemeContext';

const mockStudent: User = {
  id: '22222222-2222-2222-2222-222222222222',
  username: 'aziza_karimova',
  email: 'student@energyacademy.uz',
  full_name: 'Aziza Karimova',
  role: 'student',
  preferred_lang: 'uz',
  created_at: '2026-02-01T12:00:00Z',
};

function renderAppAt(initialEntries: string[]) {
  return render(
    <AppProviders>
      <MemoryRouter initialEntries={initialEntries}>
        <AppRoutes />
      </MemoryRouter>
    </AppProviders>
  );
}

describe('HomePage, DashboardPage, ThemeContext, Navigation & UI Design System', () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.restoreAllMocks();
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('renders HomePage with interactive mini-calculator and all 7 module cards including /research-center', async () => {
    const user = userEvent.setup();
    renderAppAt(['/']);

    expect(screen.getByTestId('home-quick-simulator')).toBeInTheDocument();

    // Verify all 7 module cards exist
    expect(screen.getByTestId('module-card-thermal')).toHaveAttribute('href', '/modules/thermal');
    expect(screen.getByTestId('module-card-solar')).toHaveAttribute('href', '/modules/solar');
    expect(screen.getByTestId('module-card-electrical')).toHaveAttribute(
      'href',
      '/modules/electrical'
    );
    expect(screen.getByTestId('module-card-audit')).toHaveAttribute('href', '/modules/audit');
    expect(screen.getByTestId('module-card-lab3d')).toHaveAttribute('href', '/lab3d');
    expect(screen.getByTestId('module-card-aiTutor')).toHaveAttribute('href', '/ai-tutor');
    expect(screen.getByTestId('module-card-researchCenter')).toHaveAttribute(
      'href',
      '/research-center'
    );

    // Adjust steam pressure in Thermal mode and verify live power KPI changes
    const initialPower = screen.getByTestId('sim-kpi-power').textContent;
    const pressureInput = screen.getByLabelText(/Bug‘ bosimi \(P₁\) numeric value/i);
    fireEvent.change(pressureInput, { target: { value: '22' } });
    const updatedPower = screen.getByTestId('sim-kpi-power').textContent;
    expect(updatedPower).not.toBe(initialPower);

    // Switch simulator to Solar PV mode
    await user.click(screen.getByTestId('sim-mode-solar'));
    expect(screen.getByTestId('sim-kpi-power')).toHaveTextContent('kW');
    expect(screen.getByTestId('sim-kpi-annual')).toHaveTextContent('MWh/yr');
  });

  it('toggles dark/light theme and switches languages from TopNavbar', async () => {
    const user = userEvent.setup();
    renderAppAt(['/']);

    // Default theme is dark
    expect(document.documentElement.getAttribute('data-theme')).toBe('dark');
    expect(document.documentElement.classList.contains('dark')).toBe(true);

    await user.click(screen.getByTestId('theme-toggle-btn'));
    expect(document.documentElement.getAttribute('data-theme')).toBe('light');
    expect(document.documentElement.classList.contains('dark')).toBe(false);
    expect(window.localStorage.getItem(THEME_STORAGE_KEY)).toBe('light');

    // Switch language via TopNavbar UZ | RU | EN buttons
    await user.click(screen.getByTestId('lang-btn-en'));
    expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent(
      'Interactive Academy for Next-Generation Energy Engineers'
    );
  });

  it('renders DashboardPage for authenticated user with live API metrics and navigates to /research-center', async () => {
    const user = userEvent.setup();
    setTokens('valid-token', 'valid-refresh');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(mockStudent);
    vi.spyOn(apiClient, 'get').mockImplementation(async (url: string) => {
      if (url === '/progress/summary') {
        return {
          data: {
            overall_pct: 65,
            completed_lessons: 13,
            total_lessons: 20,
            average_quiz_score: 88,
            calculations_count: 7,
            lab_sessions_count: 3,
          },
        };
      }
      if (url === '/calculators/history') {
        return {
          data: {
            items: [
              {
                id: 'c1',
                module_type: 'thermal',
                calculator_name: 'Rankine Cycle #1',
                created_at: '2026-03-01T10:00:00Z',
              },
            ],
          },
        };
      }
      if (url === '/labs/sessions') {
        return {
          data: {
            items: [
              {
                id: 'l1',
                lab_type: 'thermal_turbine',
                notes: 'High pressure test',
                created_at: '2026-03-02T10:00:00Z',
              },
            ],
          },
        };
      }
      return { data: {} };
    });

    renderAppAt(['/dashboard']);

    await waitFor(() => {
      expect(screen.getByText(/Xush kelibsiz, Aziza Karimova/i)).toBeInTheDocument();
      expect(screen.getByTestId('kpi-completed-lessons')).toHaveTextContent('13/20');
    });

    expect(screen.getByTestId('kpi-total-calcs')).toHaveTextContent('7');
    expect(screen.getByTestId('kpi-lab-sessions')).toHaveTextContent('3');
    expect(screen.getByTestId('kpi-quiz-score')).toHaveTextContent('88');
    expect(screen.getByText('Rankine Cycle #1')).toBeInTheDocument();
    expect(screen.getByText('thermal_turbine')).toBeInTheDocument();

    // Navigate to AI Research Center via Sidebar
    const researchLinks = screen.getAllByRole('link', { name: /AI Tadqiqot Markazi/i });
    await user.click(researchLinks[0]);
    await waitFor(() => {
      expect(screen.getByRole('heading', { name: 'AI Tadqiqot Markazi' })).toBeInTheDocument();
    });
  });

  it('renders reusable UI primitives: ModuleTabs, EngineeringChartCard, Modal, LoadingSkeleton, ErrorBoundary & WebGLErrorBoundary', async () => {
    const user = userEvent.setup();
    const onTabChange = vi.fn();
    const onCloseModal = vi.fn();

    const ThrowingChild: React.FC = () => {
      throw new Error('Simulated crash');
    };

    const consoleSpy = vi.spyOn(console, 'error').mockImplementation(() => {});

    render(
      <div>
        <ModuleTabs
          tabs={[
            { id: 'courses', label: 'Courses', badge: 4 },
            { id: 'calc', label: 'Calculator' },
          ]}
          activeTab="courses"
          onChange={onTabChange}
        />
        <EngineeringChartCard title="Sensitivity Curve" subtitle="η vs P">
          <div>Chart body</div>
        </EngineeringChartCard>
        <Modal isOpen title="Inspect Component" onClose={onCloseModal} footer={<button>OK</button>}>
          <p>Modal details</p>
        </Modal>
        <LoadingSkeleton lines={2} />
        <ErrorBoundary fallbackTitle="Boundary Caught">
          <ThrowingChild />
        </ErrorBoundary>
        <WebGLErrorBoundary fallbackTitle="WebGL Fallback Active">
          <ThrowingChild />
        </WebGLErrorBoundary>
      </div>
    );

    await user.click(screen.getByRole('tab', { name: 'Calculator' }));
    expect(onTabChange).toHaveBeenCalledWith('calc');

    expect(screen.getByText('Sensitivity Curve')).toBeInTheDocument();
    expect(screen.getByText('Modal details')).toBeInTheDocument();
    expect(screen.getByText('Boundary Caught')).toBeInTheDocument();
    expect(screen.getByTestId('webgl-fallback')).toHaveTextContent('WebGL Fallback Active');

    await user.click(screen.getByLabelText('Close modal'));
    expect(onCloseModal).toHaveBeenCalled();

    consoleSpy.mockRestore();
  });

  it('renders all 6 engineering module routes cleanly via AppRoutes', async () => {
    const moduleRoutes: Array<[string, string]> = [
      ['/modules/thermal', 'Issiqlik energetikasi'],
      ['/modules/solar', 'Quyosh energetikasi'],
      ['/modules/electrical', 'Elektr energetikasi'],
      ['/modules/audit', 'Energiya auditi'],
      ['/lab3d', 'Interaktiv 3D Laboratoriya'],
      ['/ai-tutor', 'AI Muhandislik Yordamchisi'],
    ];

    for (const [route, expectedHeading] of moduleRoutes) {
      const { unmount } = renderAppAt([route]);
      expect(
        await screen.findByRole('heading', { level: 1, name: expectedHeading }, { timeout: 4000 })
      ).toBeInTheDocument();
      unmount();
    }
  });
});
