# Energy Academy — 0 so'm bilan internetga chiqarish (3 ta sodda qadam)

Domen va pullik server sotib olish shart emas. Barcha texnik sozlamalar loyiha ichiga tayyor qilib qo'yilgan.

## 1-qadam: Loyihani GitHub'ga yuklang (2 daqiqa)
1. `github.com` da bepul hisob oching va `energy-academy` nomli yangi repozitoriy yarating.
2. Ushbu ZIP arxiv ichidagi barcha fayllarni o'sha repozitoriyga yuklang.

## 2-qadam: Bepul baza va serverni yoqing (3 daqiqa)
1. **Baza (`neon.tech`):** Google hisobingiz bilan kiring → *New Project* → berilgan `postgresql://...` ulanish manzilini nusxalab oling (`postgresql+asyncpg://` boshlanishi bilan ishlatiladi).
2. **Backend (`render.com`):** Google/GitHub bilan kiring → *New → Blueprint* → GitHub'dagi `energy-academy` loyihangizni tanlang.
   - `render.yaml` hamma narsani avtomatik sozlaydi.
   - Sizdan faqat `DATABASE_URL` (Neon manzili), `FOUNDER_PASSWORD` (o'zingiz xohlagan admin paroli), `CORS_ORIGINS` (keyingi qadamda olinadigan sayt manzili) va ixtiyoriy `GEMINI_API_KEY` so'raladi.
   - Tayyor bo'lgach sizga bepul backend havolasi chiqadi (masalan: `https://energy-academy-api.onrender.com`).

## 3-qadam: Bepul sayt manzilini oching (2 daqiqa)
1. **Sayt (`vercel.com`):** GitHub bilan kiring → *Add New Project* → `energy-academy` ni tanlang.
2. *Root Directory* qismida `frontend` papkasini belgilang.
3. *Environment Variables* bo'limida 1 ta qator qo'shing:
   - Nomi: `VITE_API_BASE_URL`
   - Qiymati: `https://energy-academy-api.onrender.com/api/v1` (2-qadamdagi havolangiz + `/api/v1`)
4. **Deploy** tugmasini bosing — 1 daqiqada sizga bepul jonli sayt havolasi (masalan: `https://energy-academy.vercel.app`) tayyor bo'ladi!

## Kirish
- Oddiy foydalanuvchilar saytga kirib o'zi xohlagan **Login + Parol** bilan ro'yxatdan o'tadi.
- Siz `founder` logini va o'zingiz qo'ygan parol bilan kirib, `/admin` sahifasida hamma foydalanuvchilar, faollik va natijalarni ko'rib turasiz.
