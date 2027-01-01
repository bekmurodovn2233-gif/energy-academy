import type { LabType } from '../../api/labs';
import type { Language } from '../../i18n/types';

export interface GalleryPhotoItem {
  id: string;
  src: string;
  specBadge: string;
  title: Record<Language, string>;
  description: Record<Language, string>;
}

export const GALLERY_UI_COPY: Record<
  Language,
  {
    sectionTitle: string;
    sectionSubtitle: string;
    zoomHint: string;
    closeLabel: string;
    prevLabel: string;
    nextLabel: string;
  }
> = {
  uz: {
    sectionTitle: 'Real obyekt va uskunalar galereyasi',
    sectionSubtitle:
      'Haqiqiy sanoat energetika obyektlarining muhandislik fotosuratlari — to‘liq ekranda ko‘rish uchun rasmga bosing',
    zoomHint: 'Kattalashtirish',
    closeLabel: 'Yopish',
    prevLabel: 'Oldingi rasm',
    nextLabel: 'Keyingi rasm',
  },
  ru: {
    sectionTitle: 'Галерея реальных объектов и оборудования',
    sectionSubtitle:
      'Инженерные фотографии реальных промышленных энергообъектов — нажмите на фото для просмотра на весь экран',
    zoomHint: 'Увеличить',
    closeLabel: 'Закрыть',
    prevLabel: 'Предыдущее фото',
    nextLabel: 'Следующее фото',
  },
  en: {
    sectionTitle: 'Real Plant & Equipment Photo Gallery',
    sectionSubtitle:
      'Engineering photographs of real utility-scale energy facilities — click any photo to inspect full screen',
    zoomHint: 'Inspect',
    closeLabel: 'Close',
    prevLabel: 'Previous photo',
    nextLabel: 'Next photo',
  },
};

export const LAB_GALLERY_ITEMS: Record<LabType, GalleryPhotoItem[]> = {
  thermal_turbine: [
    {
      id: 'thermal-turbine-hall',
      src: '/lab3d/thermal/turbine-hall.jpg',
      specBadge: '3000 RPM • HP/IP/LP',
      title: {
        uz: 'Zamonaviy IES bug‘ turbinasi zali',
        ru: 'Машинный зал паровой турбины современной ТЭС',
        en: 'Modern TPP Steam Turbine Hall',
      },
      description: {
        uz: 'Yuqori, o‘rta va past bosimli bug‘ turbinasi silindrlari hamda sinxron turbogenerator o‘rnatilgan asosiy mashina zali.',
        ru: 'Главный машинный зал с цилиндрами высокого, среднего и низкого давления паровой турбины и синхронным турбогенератором.',
        en: 'Main turbine hall housing high-, intermediate-, and low-pressure steam turbine cylinders coupled to a synchronous turbogenerator.',
      },
    },
    {
      id: 'thermal-steam-boiler',
      src: '/lab3d/thermal/steam-boiler.jpg',
      specBadge: '13–24 MPa • 540 °C',
      title: {
        uz: 'Bug‘ qozoni va yuqori bosimli quvurlar',
        ru: 'Паровой котёл и высоконапорные паропроводы',
        en: 'Steam Boiler & High-Pressure Piping',
      },
      description: {
        uz: 'O‘ta qizdirilgan bug‘ hosil qiluvchi qozon agregati, issiqlik izolyatsiyali asosiy bug‘ magistrallari va boshqaruv klapanlari.',
        ru: 'Котлоагрегат генерации перегретого пара с теплоизолированными главными паропроводами и регулирующей арматурой.',
        en: 'Superheated steam boiler unit with thermally insulated main steam headers, bolted flanges, and actuated control valves.',
      },
    },
    {
      id: 'thermal-plant-overview',
      src: '/lab3d/thermal/thermal-plant.jpg',
      specBadge: 'Rankine Cycle • IES',
      title: {
        uz: 'Issiqlik elektr stansiyasi umumiy ko‘rinishi',
        ru: 'Общий вид тепловой электростанции (ТЭС)',
        en: 'Thermal Power Plant Overview',
      },
      description: {
        uz: 'Qozonxona korpusi, tutun quvurlari, kondensator sovutish gradirnyalari va tashqi elektr taqsimot majmuasi.',
        ru: 'Главный корпус котельной, дымовые трубы, градирни оборотного охлаждения конденсатора и открытое распредустройство.',
        en: 'Full thermal power station complex featuring boiler house, exhaust stacks, hyperbolic cooling towers, and switchyard.',
      },
    },
  ],
  solar_tracker: [
    {
      id: 'solar-farm-overview',
      src: '/lab3d/solar/solar-farm.jpg',
      specBadge: 'Utility-Scale PV • FES',
      title: {
        uz: 'Sanoat quyosh fotoelektr stansiyasi (FES)',
        ru: 'Промышленная солнечная фотоэлектрическая станция (СЭС)',
        en: 'Utility-Scale Solar PV Power Plant',
      },
      description: {
        uz: 'Katta maydondagi monokristall kremniyli quyosh modullari qatorlari va yuqori samarali sanoat generatsiya maydoni.',
        ru: 'Промышленное поле монокристаллических кремниевых фотоэлектрических модулей мегаваттного класса.',
        en: 'Megawatt-class photovoltaic generation field composed of aligned monocrystalline silicon PV module strings.',
      },
    },
    {
      id: 'solar-single-axis-tracker',
      src: '/lab3d/solar/solar-tracker.jpg',
      specBadge: 'Single-Axis ±55°',
      title: {
        uz: 'Bir o‘qli quyosh trekeri massivi',
        ru: 'Массив одноосевых солнечных трекеров',
        en: 'Single-Axis Solar Tracker Array',
      },
      description: {
        uz: 'Quyoshning kunlik harakatini sharqdan g‘arbga kuzatib boruvchi aylanuvchi val va reduktorli treker konstruksiyasi.',
        ru: 'Поворотная конструкция с торсионным валом и приводом слежения за движением солнца с востока на запад.',
        en: 'East-to-west diurnal sun-tracking torque-tube structure with slew drives that boosts daily solar harvest by 18–25%.',
      },
    },
    {
      id: 'solar-inverter-bess',
      src: '/lab3d/solar/inverter-bess.jpg',
      specBadge: 'DC/AC Inverter • BESS',
      title: {
        uz: 'Markaziy invertor va BESS stansiyasi',
        ru: 'Центральный инвертор и система накопления (BESS)',
        en: 'Central Inverter & BESS Station',
      },
      description: {
        uz: 'O‘zgarmas tokni tarmoq chastotasiga aylantiruvchi markaziy invertor bloki hamda konteynerli akkumulyator energiya saqlagichi.',
        ru: 'Центральный сетевой инвертор преобразования DC/AC и контейнерная аккумуляторная система накопления энергии.',
        en: 'Grid-tie central inverter skid paired with containerized Battery Energy Storage System (BESS) for dispatchable solar power.',
      },
    },
  ],
  substation_110kv: [
    {
      id: 'substation-110kv-yard',
      src: '/lab3d/substation/substation-110kv.jpg',
      specBadge: '110/10 kV • ORU',
      title: {
        uz: '110/10 kV elektr podstansiyasi',
        ru: 'Электрическая подстанция 110/10 кВ',
        en: '110/10 kV Electrical Substation',
      },
      description: {
        uz: 'Metall portallar, 110 kV yig‘ma shinalar, ajratkichlar va elegazli o‘chirgichlardan iborat ochiq taqsimot qurilmasi (ORU).',
        ru: 'Открытое распределительное устройство (ОРУ) с металлическими порталами, сборными шинами 110 кВ, разъединителями и элегазовыми выключателями.',
        en: 'Outdoor 110 kV switchyard featuring lattice steel gantries, three-phase busbars, disconnectors, and SF6 circuit breakers.',
      },
    },
    {
      id: 'substation-hv-insulators',
      src: '/lab3d/substation/hv-insulators.jpg',
      specBadge: '110 kV • Porcelain/Polymer',
      title: {
        uz: 'Yuqori kuchlanishli izolyator girlyandalari',
        ru: 'Высоковольтные гирлянды изоляторов',
        en: 'High-Voltage Insulator Strings',
      },
      description: {
        uz: '110 kV havo liniyalari va shinalarni tayanch portallardan ishonchli elektr izolyatsiya qiluvchi chinni va polimer girlyandalar.',
        ru: 'Подвесные фарфоровые и полимерные гирлянды изоляторов для надёжной изоляции токоведущих шин и линий 110 кВ.',
        en: 'Suspended multi-shed ceramic and polymer insulator strings isolating energized 110 kV conductors from grounded steel portals.',
      },
    },
    {
      id: 'substation-switchgear-kru',
      src: '/lab3d/substation/switchgear-kru.jpg',
      specBadge: '10 kV • KRU Switchgear',
      title: {
        uz: 'Taqsimot elektr stansiyasi (10 kV KRU)',
        ru: 'Распределительное устройство 10 кВ (КРУ)',
        en: '10 kV Distribution Switchgear (KRU)',
      },
      description: {
        uz: 'Vakuumli o‘chirgichlar, releli himoya shkaflari va iste’molchi fiderlarini boshqaruvchi yopiq komplekt taqsimot qurilmasi.',
        ru: 'Комплектное распределительное устройство с вакуумными выключателями, релейной защитой и отходящими фидерами 10 кВ.',
        en: 'Metal-clad indoor 10 kV switchgear lineup housing vacuum circuit breakers, protection relays, and outgoing distribution feeders.',
      },
    },
    {
      id: 'substation-power-transformer',
      src: '/lab3d/substation/power-transformer.jpg',
      specBadge: '40 MVA • ONAF',
      title: {
        uz: '110/10 kV kuch transformatori',
        ru: 'Силовой трансформатор 110/10 кВ',
        en: '110/10 kV Power Transformer',
      },
      description: {
        uz: 'Yog‘li kengaytirgich baki, Buxgols gaz relesi, 110 kV kirish izolyatorlari va ONAF sovutish radiatorli 40 MVA kuch transformatori.',
        ru: 'Силовой масляный трансформатор 40 МВА с расширительным баком, газовым реле Бухгольца, вводами 110 кВ и радиаторами ONAF.',
        en: '40 MVA oil-immersed power transformer equipped with conservator tank, Buchholz gas relay, 110 kV bushings, and ONAF radiator fans.',
      },
    },
  ],
};
