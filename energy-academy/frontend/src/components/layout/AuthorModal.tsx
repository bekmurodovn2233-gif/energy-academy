import React, { useEffect } from 'react';
import { Camera, Mail, Phone, Send, X } from 'lucide-react';
import { useI18n } from '../../i18n/I18nContext';
import type { Language } from '../../i18n/types';

interface AuthorModalProps {
  open: boolean;
  onClose: () => void;
}

interface AuthorContent {
  name: string;
  roles: string;
  copyright: string;
  stats: Array<{ value: string; label: string }>;
  educationTitle: string;
  educationBody: string;
  achievementsTitle: string;
  achievements: Array<{ bold: string; rest: string }>;
  certsTitle: string;
  certs: Array<{ bold: string; rest: string }>;
  aiTitle: string;
  aiBody: string;
  contactTitle: string;
  emailLabel: string;
}

const AUTHOR_CONTENT: Record<Language, AuthorContent> = {
  uz: {
    name: 'Bekmurodov Nurmuhammad Abdurahim o‘g‘li',
    roles: 'Energetika muhandisi • Energiya auditori • Quyosh energetikasi muhandisi • AI integratsiyasi',
    copyright: '© 2027 • Energy Engineering Academy platformasi',
    stats: [
      { value: '85+', label: 'Energiya auditi' },
      { value: '30 kVt', label: 'Quyosh FES tajribasi' },
      { value: '9 ta', label: 'Ilmiy ish va loyiha' },
      { value: '1 ta', label: 'DGU Patenti' },
    ],
    educationTitle: 'TA’LIM',
    educationBody:
      'Islom Karimov nomidagi Toshkent davlat texnika universiteti, Energetika muhandisligi fakulteti (“Termodinamika va energetika auditi” kafedrasi).',
    achievementsTitle: 'ASOSIY YUTUQLAR VA AMALIY TAJRIBA',
    achievements: [
      { bold: '85+ turar-joy binosi', rest: ' — amaliy energiya auditi va samaradorlik tahlili.' },
      { bold: '30 kVt quyosh FES', rest: ' — o‘rnatish va texnik xizmat ko‘rsatish tajribasi.' },
      { bold: '9 ta ilmiy ish va loyiha', rest: ' — quyosh fotoelektrik stansiyalari va energetika yo‘nalishida mualliflik ishlari.' },
      { bold: '1 ta DGU patenti', rest: ' — rasmiy ro‘yxatdan o‘tgan intellektual mulk egasi.' },
    ],
    certsTitle: 'SERTIFIKATLAR VA MALAKA OSHIRISH',
    certs: [
      { bold: 'Bino-inshootlar energiya auditori (48 soat)', rest: ' — Energiya samaradorligi milliy agentligi.' },
      { bold: 'Sanoat korxonalari energiya auditori (144 soat)', rest: ' — Energiya samaradorligi milliy agentligi.' },
      { bold: 'Solar PV Specialist', rest: ' — Quyosh panellarini o‘rnatish va texnik xizmat ko‘rsatish kursi (Zoir Kenjayev).' },
      { bold: 'Prompt Engineering', rest: ' — Five Million AI Leaders xalqaro dasturi.' },
    ],
    aiTitle: 'SUN’IY INTELLEKT VA MUHANDISLIK',
    aiBody:
      'Muhandislik hisob-kitoblarini avtomatlashtirish hamda energetika tizimlarini sun’iy intellekt (AI) bilan integratsiya qilish bo‘yicha amaliy tajriba.',
    contactTitle: 'TAKLIF VA LOYIHALAR UCHUN',
    emailLabel: 'Email yozish',
  },
  ru: {
    name: 'Бекмуродов Нурмухаммад Абдурахим угли',
    roles: 'Инженер-энергетик • Энергоаудитор • Инженер солнечной энергетики • Интеграция ИИ',
    copyright: '© 2027 • Платформа Energy Engineering Academy',
    stats: [
      { value: '85+', label: 'Энергоаудитов' },
      { value: '30 кВт', label: 'Опыт по СЭС' },
      { value: '9', label: 'Научных работ' },
      { value: '1', label: 'Патент DGU' },
    ],
    educationTitle: 'ОБРАЗОВАНИЕ',
    educationBody:
      'Ташкентский государственный технический университет имени Ислама Каримова, факультет энергетического машиностроения (кафедра «Термодинамика и энергоаудит»).',
    achievementsTitle: 'ОСНОВНЫЕ ДОСТИЖЕНИЯ И ПРАКТИЧЕСКИЙ ОПЫТ',
    achievements: [
      { bold: '85+ жилых зданий', rest: ' — практический энергоаудит и анализ энергоэффективности.' },
      { bold: '30 кВт солнечные ФЭС', rest: ' — опыт монтажа и технического обслуживания.' },
      { bold: '9 научных работ и проектов', rest: ' — авторские исследования по солнечным ФЭС и энергетике.' },
      { bold: '1 патент DGU', rest: ' — официально зарегистрированный объект интеллектуальной собственности.' },
    ],
    certsTitle: 'СЕРТИФИКАТЫ И ПОВЫШЕНИЕ КВАЛИФИКАЦИИ',
    certs: [
      { bold: 'Энергоаудитор зданий и сооружений (48 ч)', rest: ' — Национальное агентство по энергоэффективности.' },
      { bold: 'Энергоаудитор промышленных предприятий (144 ч)', rest: ' — Национальное агентство по энергоэффективности.' },
      { bold: 'Solar PV Specialist', rest: ' — курс монтажа и обслуживания солнечных панелей (Зоир Кенжаев).' },
      { bold: 'Prompt Engineering', rest: ' — международная программа Five Million AI Leaders.' },
    ],
    aiTitle: 'ИСКУССТВЕННЫЙ ИНТЕЛЛЕКТ И ИНЖЕНЕРИЯ',
    aiBody:
      'Практический опыт автоматизации инженерных расчетов и интеграции энергетических систем с искусственным интеллектом (ИИ).',
    contactTitle: 'ДЛЯ ПРЕДЛОЖЕНИЙ И ПРОЕКТОВ',
    emailLabel: 'Написать на Email',
  },
  en: {
    name: 'Bekmurodov Nurmuhammad Abdurahim o‘g‘li',
    roles: 'Energy Engineer • Certified Energy Auditor • Solar PV Engineer • AI Integration',
    copyright: '© 2027 • Energy Engineering Academy Platform',
    stats: [
      { value: '85+', label: 'Energy Audits' },
      { value: '30 kW', label: 'Solar PV Experience' },
      { value: '9', label: 'Research & Projects' },
      { value: '1', label: 'DGU Patent' },
    ],
    educationTitle: 'EDUCATION',
    educationBody:
      'Tashkent State Technical University named after Islam Karimov, Faculty of Energy Engineering (Department of Thermodynamics and Energy Auditing).',
    achievementsTitle: 'KEY ACHIEVEMENTS & PRACTICAL EXPERIENCE',
    achievements: [
      { bold: '85+ residential buildings', rest: ' — hands-on energy auditing and efficiency analysis.' },
      { bold: '30 kW solar PV systems', rest: ' — installation and technical maintenance experience.' },
      { bold: '9 scientific works & projects', rest: ' — authored research in solar PV and energy engineering.' },
      { bold: '1 DGU software patent', rest: ' — officially registered intellectual property holder.' },
    ],
    certsTitle: 'CERTIFICATIONS & TRAINING',
    certs: [
      { bold: 'Building Energy Auditor (48h)', rest: ' — National Agency for Energy Efficiency.' },
      { bold: 'Industrial Energy Auditor (144h)', rest: ' — National Agency for Energy Efficiency.' },
      { bold: 'Solar PV Specialist', rest: ' — Solar PV installation and maintenance course (Zoir Kenjayev).' },
      { bold: 'Prompt Engineering', rest: ' — Five Million AI Leaders international program.' },
    ],
    aiTitle: 'ARTIFICIAL INTELLIGENCE & ENGINEERING',
    aiBody:
      'Practical experience automating engineering calculations and integrating energy systems with artificial intelligence (AI).',
    contactTitle: 'FOR PROPOSALS & PROJECTS',
    emailLabel: 'Send Email',
  },
};

export const AuthorModal: React.FC<AuthorModalProps> = ({ open, onClose }) => {
  const { lang } = useI18n();
  const c = AUTHOR_CONTENT[lang] ?? AUTHOR_CONTENT.uz;

  useEffect(() => {
    if (!open) return;
    const handleKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', handleKey);
    return () => window.removeEventListener('keydown', handleKey);
  }, [open, onClose]);

  if (!open) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/80 p-3 backdrop-blur-sm sm:p-6"
      onClick={onClose}
      role="dialog"
      aria-modal="true"
      aria-label={c.name}
    >
      <div
        className="relative max-h-[92vh] w-full max-w-3xl overflow-y-auto rounded-2xl border border-sky-400/40 bg-[#071124] p-5 text-slate-100 shadow-2xl shadow-sky-950/60 sm:p-8"
        onClick={(e) => e.stopPropagation()}
      >
        <button
          type="button"
          onClick={onClose}
          aria-label="Close"
          className="absolute right-4 top-4 rounded-lg border border-slate-700/80 bg-slate-800/70 p-2 text-slate-300 transition hover:border-sky-400/60 hover:text-white"
        >
          <X className="h-4 w-4" />
        </button>

        {/* Portrait & Identity */}
        <div className="flex flex-col items-center pt-4 text-center sm:pt-2">
          <div className="mb-4 aspect-[3/4] w-36 overflow-hidden rounded-2xl border-2 border-sky-400/75 bg-slate-900 shadow-lg shadow-sky-500/20 ring-2 ring-sky-400/20 sm:w-40">
            <img
              src="/author-nurmuhammad.jpg"
              alt={c.name}
              className="h-full w-full object-cover object-top"
            />
          </div>

          <h2 className="w-full px-4 text-center text-xl font-bold leading-snug tracking-tight text-white break-words sm:text-2xl">
            {c.name}
          </h2>
          <p className="mt-1.5 px-4 text-center text-sm font-medium text-sky-400 break-words">
            {c.roles}
          </p>
          <p className="mt-1 px-4 text-center text-xs text-slate-400">
            {c.copyright}
          </p>
        </div>

        {/* 4 KPI Cards */}
        <div className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-4">
          {c.stats.map((stat) => (
            <div
              key={stat.label}
              className="rounded-xl border border-slate-700/70 bg-slate-900/70 px-3 py-3 text-center"
            >
              <div className="text-xl font-bold text-emerald-400">{stat.value}</div>
              <div className="mt-0.5 text-xs text-slate-300">{stat.label}</div>
            </div>
          ))}
        </div>

        {/* Structured Bio Sections */}
        <div className="mt-6 space-y-5 text-sm leading-relaxed text-slate-200">
          <div>
            <h3 className="text-xs font-bold uppercase tracking-wider text-sky-400">
              {c.educationTitle}
            </h3>
            <p className="mt-1.5 text-slate-200">{c.educationBody}</p>
          </div>

          <div>
            <h3 className="text-xs font-bold uppercase tracking-wider text-sky-400">
              {c.achievementsTitle}
            </h3>
            <ul className="mt-1.5 list-disc space-y-1 pl-5 text-slate-200">
              {c.achievements.map((item) => (
                <li key={item.bold}>
                  <strong className="text-white">{item.bold}</strong>
                  {item.rest}
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="text-xs font-bold uppercase tracking-wider text-sky-400">
              {c.certsTitle}
            </h3>
            <ul className="mt-1.5 list-disc space-y-1 pl-5 text-slate-200">
              {c.certs.map((item) => (
                <li key={item.bold}>
                  <strong className="text-white">{item.bold}</strong>
                  {item.rest}
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="text-xs font-bold uppercase tracking-wider text-sky-400">
              {c.aiTitle}
            </h3>
            <p className="mt-1.5 text-slate-200">{c.aiBody}</p>
          </div>

          {/* Contact Buttons */}
          <div>
            <h3 className="text-xs font-bold uppercase tracking-wider text-sky-400">
              {c.contactTitle}
            </h3>
            <div className="mt-2.5 grid grid-cols-1 gap-2.5 sm:grid-cols-2 lg:grid-cols-4">
              <a
                href="tel:+998972445447"
                className="flex items-center justify-center gap-2 rounded-xl bg-emerald-600 px-3 py-2.5 text-xs font-semibold text-white transition hover:bg-emerald-500"
              >
                <Phone className="h-4 w-4 shrink-0" />
                <span>+998 97 244 54 47</span>
              </a>
              <a
                href="https://t.me/bekmurodovv_n"
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center justify-center gap-2 rounded-xl bg-sky-600 px-3 py-2.5 text-xs font-semibold text-white transition hover:bg-sky-500"
              >
                <Send className="h-4 w-4 shrink-0" />
                <span>Telegram: @bekmurodovv_n</span>
              </a>
              <a
                href="https://instagram.com/bekmurodovv.n"
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-pink-500 to-orange-500 px-3 py-2.5 text-xs font-semibold text-white transition hover:opacity-90"
              >
                <Camera className="h-4 w-4 shrink-0" />
                <span>Instagram: @bekmurodovv.n</span>
              </a>
              <a
                href="mailto:nurmuhammadbekmurodov8@gmail.com"
                className="flex items-center justify-center gap-2 rounded-xl bg-indigo-600 px-3 py-2.5 text-xs font-semibold text-white transition hover:bg-indigo-500"
              >
                <Mail className="h-4 w-4 shrink-0" />
                <span>{c.emailLabel}</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
