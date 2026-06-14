# Sistem Pakar Diagnosa Kerusakan Motor Matic

Sistem pakar berbasis **Forward Chaining + Certainty Factor** untuk mendiagnosa kerusakan motor matic dari gejala yang dipilih pengguna.

- **Frontend** — React 19 + TypeScript + Tailwind CSS v4 + shadcn/ui
- **Backend** — FastAPI + Python 3.11+

---

## Prasyarat

Pastikan tools berikut sudah terinstall:

| Tool | Versi minimal |
|------|--------------|
| Node.js | 20+ |
| pnpm | 9+ |
| Python | 3.11+ |

---

## Setup Backend

```bash
cd backend

# Buat virtual environment
python -m venv .venv

# Aktifkan virtual environment
# Linux / macOS:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Salin file environment
cp .env.example .env
```

---

## Setup Frontend

```bash
cd frontend

# Install dependencies
pnpm install

# Install shadcn components yang dibutuhkan
npx shadcn add button checkbox label badge card separator slider

# Salin file environment
cp .env.example .env
```

---

## Menjalankan Aplikasi

Jalankan backend dan frontend di dua terminal terpisah.

**Terminal 1 — Backend:**

```bash
cd backend
source .venv/bin/activate   # Windows: .venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 — Frontend:**

```bash
cd frontend
pnpm dev
```

Akses aplikasi:

| Layanan | URL |
|---------|-----|
| Frontend | http://localhost:5173 |
| API Docs (Swagger) | http://localhost:8000/docs |
| Health Check | http://localhost:8000/health |

---

## Struktur Monorepo

```
expert-system-motor/
├── frontend/       # React + TypeScript
├── backend/        # FastAPI + Python
└── README.md
```