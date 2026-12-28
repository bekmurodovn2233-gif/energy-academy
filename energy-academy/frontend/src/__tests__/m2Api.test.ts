import { beforeEach, describe, expect, it, vi } from 'vitest';
import * as calculatorsApi from '../api/calculators';
import { apiClient } from '../api/client';
import * as coursesApi from '../api/courses';

describe('M2 API Clients — courses.ts & calculators.ts', () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  describe('courses.ts', () => {
    it('listCourses calls GET /courses with and without module_type', async () => {
      const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValue({ data: { items: [] } });

      await coursesApi.listCourses();
      expect(getSpy).toHaveBeenCalledWith('/courses', { params: undefined });

      await coursesApi.listCourses('thermal');
      expect(getSpy).toHaveBeenCalledWith('/courses', { params: { module_type: 'thermal' } });
    });

    it('getCourseDetail, getLessonDetail, completeLesson, submitLessonQuiz, getProgressSummary', async () => {
      const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValue({ data: { ok: true } });
      const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValue({ data: { ok: true } });

      await coursesApi.getCourseDetail('thermal-power-engineering');
      expect(getSpy).toHaveBeenCalledWith('/courses/thermal-power-engineering');

      await coursesApi.getLessonDetail('lesson-123');
      expect(getSpy).toHaveBeenCalledWith('/courses/lessons/lesson-123');

      await coursesApi.completeLesson('lesson-123');
      expect(postSpy).toHaveBeenCalledWith('/courses/lessons/lesson-123/complete', {
        completed: true,
      });

      await coursesApi.completeLesson('lesson-123', false);
      expect(postSpy).toHaveBeenCalledWith('/courses/lessons/lesson-123/complete', {
        completed: false,
      });

      await coursesApi.submitLessonQuiz('lesson-123', { q1: 0, q2: 2 });
      expect(postSpy).toHaveBeenCalledWith('/courses/lessons/lesson-123/quiz', {
        answers: { q1: 0, q2: 2 },
      });

      await coursesApi.getProgressSummary();
      expect(getSpy).toHaveBeenCalledWith('/progress/summary');
    });
  });

  describe('calculators.ts', () => {
    it('exercises all 4 calculator POST endpoints, solar regions, and history CRUD', async () => {
      const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValue({ data: { ok: true } });
      const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValue({ data: { ok: true } });
      const delSpy = vi.spyOn(apiClient, 'delete').mockResolvedValue({ data: undefined });

      await calculatorsApi.calculateThermal({
        steam_mass_flow_kg_s: 120,
        steam_pressure_mpa: 13,
        steam_temp_c: 540,
        condenser_pressure_kpa: 5,
        turbine_isentropic_eff: 0.86,
        mechanical_eff: 0.985,
        generator_eff: 0.985,
        boiler_eff: 0.91,
        pump_eff: 0.8,
        fuel_lhv_mj_kg: 35,
      });
      expect(postSpy).toHaveBeenCalledWith('/calculators/thermal', expect.any(Object));

      await calculatorsApi.calculateSolar({
        region: 'tashkent',
        daily_demand_kwh: 50,
        panel_wattage_wp: 550,
        panel_area_m2: 2.58,
        performance_ratio: 0.8,
        system_type: 'on_grid',
        capex_per_kwp_usd: 850,
        electricity_tariff_usd_kwh: 0.08,
        lifetime_years: 25,
        annual_degradation_pct: 0.5,
        grid_emission_factor_kg_co2_kwh: 0.48,
      });
      expect(postSpy).toHaveBeenCalledWith('/calculators/solar', expect.any(Object));

      await calculatorsApi.getSolarRegions();
      expect(getSpy).toHaveBeenCalledWith('/calculators/solar/regions');

      await calculatorsApi.calculateElectrical({
        active_power_kw: 150,
        voltage_kv: 0.4,
        power_factor: 0.82,
        target_power_factor: 0.95,
        line_length_km: 0.25,
        conductor_material: 'copper',
        max_voltage_drop_pct: 5,
      });
      expect(postSpy).toHaveBeenCalledWith('/calculators/electrical', expect.any(Object));

      await calculatorsApi.calculateAudit({
        wall_area_m2: 800,
        wall_u_value: 1.2,
        window_area_m2: 180,
        window_u_value: 2.8,
        roof_area_m2: 600,
        roof_u_value: 0.9,
        floor_area_m2: 600,
        floor_u_value: 0.7,
        indoor_temp_c: 20,
        outdoor_temp_c: -5,
        heating_degree_days: 2400,
        heated_floor_area_m2: 1200,
        annual_electricity_kwh: 180000,
        annual_heating_kwh: 240000,
        energy_tariff_usd_kwh: 0.07,
        emission_factor_kg_co2_kwh: 0.48,
        ecms: [{ ecm_type: 'led_lighting' }],
      });
      expect(postSpy).toHaveBeenCalledWith('/calculators/audit', expect.any(Object));

      await calculatorsApi.getCalculationHistory();
      expect(getSpy).toHaveBeenCalledWith('/calculators/history', { params: {} });

      await calculatorsApi.getCalculationHistory({ module_type: 'solar', limit: 10, offset: 5 });
      expect(getSpy).toHaveBeenCalledWith('/calculators/history', {
        params: { module_type: 'solar', limit: 10, offset: 5 },
      });

      await calculatorsApi.getCalculationHistoryById('calc-42');
      expect(getSpy).toHaveBeenCalledWith('/calculators/history/calc-42');

      await calculatorsApi.deleteCalculationHistory('calc-42');
      expect(delSpy).toHaveBeenCalledWith('/calculators/history/calc-42');
    });
  });
});
