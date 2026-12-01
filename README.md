# Environment Persiapan Tes Use Case Data Engineer - BPKD DKI Jakarta

Repository ini berisi konfigurasi **Docker Compose** dan **Dockerfile** yang siap digunakan untuk pengerjaan tes use case posisi **Data Engineer** di Badan Pengelolaan Keuangan Daerah (BPKD) Provinsi DKI Jakarta.

---

## 🛠️ Stack & Spesifikasi Komponen

1. **Python 3.12+** (`python:3.12-slim-bookworm`): Versi Python modern & efisien untuk ETL/ELT pipeline.
2. **`uv` Package Manager**: Manajer dependensi Python super cepat dari Astral (`uv add`, `uv run`, `uv pip`).
3. **Git**: Siap untuk verifikasi repositori code, commit history, dan version control.
4. **Docker CLI**: Terhubung ke Docker Daemon host via socket `/var/run/docker.sock` (Docker-out-of-Docker).
5. **PostgreSQL 17 Alpine** (`postgres:17-alpine`): Database OLTP relational terbaru dengan rilis Alpine yang ringan.

---

## 🚀 Cara Menjalankan Environment

### 1. Build & Jalankan Container
Jalankan perintah berikut di terminal root proyek:

```bash
docker compose up -d --build
```

### 2. Cek Status Container
```bash
docker compose ps
```
Pastikan service `postgres` berstatus `healthy` dan service `app` berstatus `running`.

### 3. Masuk ke Container Dev (`app`)
```bash
docker compose exec app bash
```

Di dalam container, Anda dapat langsung menguji komponen:
```bash
python3 --version
uv --version
git --version
docker --version
```

---

## 📦 Mengelola Dependensi Python dengan `uv`

Di dalam container `app`, gunakan `uv` untuk manajemen package secepat kilat:

```bash
# Menginstal paket data engineering (contoh: polars, psycopg2-binary, sqlalchemy, dbt-postgres)
uv add pandas polars psycopg2-binary sqlalchemy dbt-postgres

# Menjalankan script Python dalam lingkungan virtual uv
uv run test_db_connection.py
```

---

## 🗄️ Mengakses Database PostgreSQL 17

### Akses via CLI (`psql`) di dalam Container
```bash
docker compose exec postgres psql -U postgres -d bpkd_de_db
```

### Parameter Koneksi Database dari Host:
- **Host**: `localhost` (atau `postgres` jika dipanggil dari container `app`)
- **Port**: `5432`
- **Database**: `bpkd_de_db`
- **Username**: `postgres`
- **Password**: `postgres123`

---

## 📁 File Struktur Proyek

```text
.
├── docker-compose.yml       # Konfigurasi orchestra service app & postgres:17-alpine
├── Dockerfile               # Image build untuk container dev Data Engineer (Python 3.12, uv, Git, Docker)
├── env.example              # Template konfigurasi environment variable
├── test_db_connection.py    # Script validasi readiness environment & DB connection
└── README.md                # Dokumentasi & panduan penggunaan
```
