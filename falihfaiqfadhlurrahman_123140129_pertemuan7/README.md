# Catalog API — RESTful API Manajemen Kategori & Produk

Backend RESTful API berbasis Pyramid Framework, SQLAlchemy ORM, Alembic, Marshmallow, dan PostgreSQL dengan arsitektur berlapis (*Models*, *Schemas*, *Services*, dan *Views*).

## Identitas
* **Nama:** Falih Faiq Fadhlurrahman
* **NIM:** 123140129
* **Kelas:** Pengembangan Aplikasi Web RB

## Deskripsi Relasi 2 Model

Aplikasi ini menerapkan relasi **One-to-Many** antara model **`Category`** (tabel `categories`) dan **`Product`** (tabel `products`):
* **Parent (`Category`):** Satu kategori dapat memiliki banyak produk melalui atribut `products = relationship('Product', back_populates='category')`.
* **Child (`Product`):** Setiap produk terhubung ke satu kategori induk melalui kolom `category_id` (`Integer`, `ForeignKey('categories.id', ondelete='RESTRICT')`) dan atribut `category = relationship('Category', back_populates='products')`.
* **Aturan Bisnis (Service Layer):** Penghapusan kategori menggunakan mekanisme *soft delete* (`is_active = False`) dan ditolak apabila masih terdapat produk aktif yang berelasi dengan kategori tersebut.

## Langkah Instalasi & Konfigurasi `.env`

### 1. Persiapan Virtual Environment & Instalasi Dependensi
Masuk ke direktori root proyek, aktifkan virtual environment, lalu instal paket yang dibutuhkan:
```powershell
.\venv\Scripts\Activate.ps1
cd catalog_api
pip install --upgrade pip setuptools
pip install -e ".[testing]"
pip install "psycopg[binary]" python-dotenv "marshmallow>=3.19.0,<4.0.0" pyramid_tm pyramid_retry zope.sqlalchemy
```

### 2. Pembuatan Database PostgreSQL & Konfigurasi `.env`
Buat database baru bernama `catalog_api_db` di PostgreSQL (`psql` atau pgAdmin 4) dan berikan hak akses ke `pyramid_user`:
```sql
CREATE DATABASE catalog_api_db;
GRANT ALL PRIVILEGES ON DATABASE catalog_api_db TO pyramid_user;
GRANT ALL ON SCHEMA public TO pyramid_user;
```

Buat file `.env` di dalam folder `catalog_api/` (sejajar dengan `development.ini`) dengan isi berikut:
```ini
DB_DRIVER=postgresql+psycopg
DB_USER=pyramid_user
DB_PASSWORD=666
DB_HOST=localhost
DB_PORT=5432
DB_NAME=catalog_api_db

APP_SECRET=supersecretkey_pertemuan7
DEBUG=true
```

## Perintah Migrasi Alembic & Seeding Data

Pastikan terminal berada di folder `catalog_api/` dengan `(venv)` aktif, lalu jalankan perintah migrasi dan pengisian data awal:
```powershell
# 1. Generate file migrasi skema tabel categories & products
alembic -c development.ini revision --autogenerate -m "Create categories and products tables"

# 2. Terapkan migrasi ke database PostgreSQL
alembic -c development.ini upgrade head

# 3. Masukkan data seeding awal
python -m catalog_api.scripts.initialize_db
```

---

## Cara Menjalankan Server (`pserve`)

Jalankan server pengembangan Waitress dari folder `catalog_api/`:
```powershell
pserve development.ini --reload
```
Server REST API dapat diakses melalui `http://localhost:6543`. Tekan `Ctrl + C` pada terminal untuk menghentikan server.

---

## Cara Menjalankan Unit Test (`pytest`)

Pengujian otomatis menggunakan `pytest` dan `webtest` berjalan secara terisolasi pada database SQLite *in-memory* (`:memory:`) sehingga tidak memengaruhi data di PostgreSQL:
```powershell
pytest -v
```

---

## Daftar Endpoint REST API

| Resource | Method | Endpoint | Status Sukses | Deskripsi |
| :--- | :--- | :--- | :--- | :--- |
| **Root** | `GET` | `/` | `200 OK` | Cek status layanan API |
| **Categories** | `GET` | `/api/v1/categories` | `200 OK` | Mengambil semua kategori aktif |
| **Categories** | `GET` | `/api/v1/categories/{id}` | `200 OK` | Mengambil detail kategori berdasarkan ID |
| **Categories** | `POST` | `/api/v1/categories` | `201 Created` | Membuat kategori baru |
| **Categories** | `PUT` | `/api/v1/categories/{id}` | `200 OK` | Memperbarui data kategori |
| **Categories** | `DELETE` | `/api/v1/categories/{id}` | `204 No Content` | *Soft delete* kategori |
| **Products** | `GET` | `/api/v1/products` | `200 OK` | Mengambil semua produk aktif (mendukung filter `?category_id=`) |
| **Products** | `GET` | `/api/v1/products/{id}` | `200 OK` | Mengambil detail produk beserta objek kategori relasinya |
| **Products** | `POST` | `/api/v1/products` | `201 Created` | Membuat produk baru yang terhubung ke `category_id` |
| **Products** | `PUT` | `/api/v1/products/{id}` | `200 OK` | Memperbarui data produk secara parsial |
| **Products** | `DELETE` | `/api/v1/products/{id}` | `204 No Content` | *Soft delete* produk |

---

## Contoh Pengujian Manual (`curl.exe`)

```powershell
# Categories
curl.exe -X GET http://localhost:6543/api/v1/categories
curl.exe --% -X POST http://localhost:6543/api/v1/categories -H "Content-Type: application/json" -d "{\"name\": \"Monitor\", \"description\": \"Monitor IPS & Gaming\"}"
curl.exe --% -X PUT http://localhost:6543/api/v1/categories/1 -H "Content-Type: application/json" -d "{\"description\": \"Laptop, PC, dan Gadget\"}"

# Products
curl.exe -X GET http://localhost:6543/api/v1/products
curl.exe --% -X POST http://localhost:6543/api/v1/products -H "Content-Type: application/json" -d "{\"name\": \"Monitor 27 Inch 144Hz\", \"description\": \"Panel IPS QHD\", \"price\": 3400000, \"sku\": \"MON-3001\", \"stock\": 8, \"category_id\": 3}"
curl.exe --% -X PUT http://localhost:6543/api/v1/products/1 -H "Content-Type: application/json" -d "{\"price\": 17900000, \"stock\": 9}"
curl.exe -X DELETE http://localhost:6543/api/v1/products/3
```