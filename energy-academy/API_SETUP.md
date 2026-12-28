# Energy Engineering Academy v2 — Ishga tushirish va sozlash qo'llanmasi

Ushbu qo'llanma platformani lokal kompyuterda, Docker Compose orqali yoki bulutli serverda (VPS / Cloud Run) to'liq ishga tushirish uchun mo'ljallangan.

## 1. Muhit o'zgaruvchilarini sozlash (`.env`)

Loyiha ildiz papkasida `.env.example` faylidan nusxa oling:

```bash
cp .env.example .env
```

`.env` faylida quyidagi asosiy qiymatlarni kiriting:

- **`FOUNDER_USERNAME`**: Asoschi (Founder) admin loginingiz (masalan: `founder`)
- **`FOUNDER_PASSWORD`**: Asoschi admin parolingiz (kamida 12 ta belgili kuchli parol)
- **`JWT_SECRET_KEY`**: Ishlab chiqarish (production) uchun 64 belgili tasodifiy kalit (`openssl rand -hex 32`)
- **`GEMINI_API_KEY`**: AI Muhandis Yordamchi va 7-agentli AI Tadqiqot Markazi uchun Google AI Studio API kaliti (https://aistudio.google.com/apikey)
- **`GEMINI_MODEL`**: Standart qiymat `gemini-2.5-flash`
- **`OPENALEX_EMAIL`**: (Ixtiyoriy) OpenAlex "Polite Pool" tezlashtirilgan qidiruvi uchun elektron pochta

## 2. 12 ta rasmiy ochiq kitobni (PDF) 1 ta buyruq bilan yuklab olish

Barcha 12 ta qonuniy ochiq manbali darslik (US DOE, MIT OCW, OpenStax, Sandia/EPRI, IRENA) katalogi `backend/app/db/open_books_catalog.py` faylida integratsiya qilingan. PDF fayllarni lokal `open_books/` papkasiga yuklab olish uchun quyidagi buyruqni bajaring:

```bash
python3 scripts/download_open_books.py
```

Bu buyruq barcha 12 ta PDF kitobni parallel ravishda rasmiy domenlardan yuklab oladi va `manifest.json` faylini yaratadi.

Kitoblarni parchalab `pgvector` bilimlar bazasiga avtomatik indekslash uchun (Docker ishga tushgach):

```bash
docker compose exec backend python3 /app/scripts/ingest_open_books.py
```

Tezkor oflayn indekslash (Gemini API chaqirmasdan lokal 384-o'lchamli vektorlar bilan) uchun `--local-embeddings` bayrog'ini qo'shing.

## 3. Docker Compose orqali to'liq ishga tushirish

```bash
docker compose up --build -d
```

Ma'lumotlar bazasi migratsiyalarini (shu jumladan `003_username_and_admin_analytics` migratsiyasini) qo'llash:

```bash
docker compose exec backend alembic upgrade head
```

Tizim ishga tushgach:
- **Frontend (Foydalanuvchi interfeysi):** http://localhost:5173
- **Founder Admin Paneli (faqat admin uchun):** http://localhost:5173/admin
- **Backend API hujjatlari (Swagger):** http://localhost:8000/docs

## 4. Founder (Asoschi) kirishi va xavfsizlik

1. Backend birinchi marta ishga tushganda `.env` ichidagi `FOUNDER_USERNAME` va `FOUNDER_PASSWORD` asosida `role = "admin"` hisobini avtomatik yaratadi.
2. Oddiy foydalanuvchilar `/register` sahifasida faqat **Ism-sharif + Login + Parol** orqali ro'yxatdan o'tadi (elektron pochta va pasport/ID talab qilinmaydi). Parollar Argon2id algoritmi bilan xeshlanib PostgreSQL bazasiga saqlanadi.
3. `/admin` sahifasi hamda `/api/v1/admin/*` API nuqtalari qat'iy RBAC (`require_roles("admin")`) bilan himoyalangan — oddiy talaba yoki muhandis hisoblari bu bo'limni ko'ra olmaydi va HTTP 403 javob oladi.
4. Founder panelida jami foydalanuvchilar, onlayn (15 daqiqa), faol (24 soat / 7 kun), nofaol (>7 kun), kursdan o'tgan/o'tmaganlar, 3D laboratoriya sessiyalari, foydalanuvchini bloklash/faollashtirish, parolni tiklash va CSV eksport mavjud.

## 5. Production (Serverga chiqarish) tavsiyalari

- `ENVIRONMENT=production` qilib belgilang (bu holda standart `JWT_SECRET_KEY` ishlatishga ruxsat berilmaydi).
- PostgreSQL 16 + `pgvector` kengaytmasini yoqing (Neon, Supabase yoki o'zingizning VPS).
- Nginx yoki Caddy orqali HTTPS (Let's Encrypt SSL) ulang va `CORS_ORIGINS` ni o'z domeningizga moslang.
