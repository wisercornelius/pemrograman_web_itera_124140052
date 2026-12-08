# Praktikum 7 — REST API User dan Order

## Identitas Praktikan

- Nama: Cornelius Adhi Prasetya
- NIM: 124140052
- Kelas Praktikum: RA

## Deskripsi

REST API dengan Pyramid, SQLAlchemy, Marshmallow, Alembic, dan pytest. Model `User` memiliki banyak `Order`; setiap `Order` menyimpan `user_id` sebagai foreign key ke `users.id`. Relationship dua arah memakai `User.orders` dan `Order.user`. Menghapus user juga menghapus order miliknya.

## Instalasi dan konfigurasi

Gunakan Python 3.10 atau lebih baru. Buat dan aktifkan virtual environment, lalu pasang aplikasi dan dependensi pengujian:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -e ".[test]"
Copy-Item .env.example .env
```

Secara default proyek menggunakan SQLite dan membuat `app.db` di folder proyek. Atur `DATABASE_URL` dalam `.env` untuk mengganti database. Contoh PostgreSQL:

```dotenv
DATABASE_URL=postgresql+psycopg://user:password@localhost:5432/user_order
```

Pasang driver PostgreSQL yang sesuai bila memakai PostgreSQL, misalnya `pip install psycopg[binary]`.

## Migrasi database

```powershell
alembic -c development.ini upgrade head
```

Untuk membatalkan migrasi:

```powershell
alembic -c development.ini downgrade base
```

## Menjalankan server

```powershell
pserve development.ini
```

API tersedia di `http://localhost:6543`.

## Endpoint

| Metode | Endpoint | Keterangan |
| --- | --- | --- |
| GET | `/api/users` | Daftar user beserta order |
| POST | `/api/users` | Buat user (`name`, `email`) |
| GET | `/api/users/{id}` | Detail user beserta order |
| PUT | `/api/users/{id}` | Ganti data user (`name`, `email`) |
| DELETE | `/api/users/{id}` | Hapus user dan order miliknya |
| GET | `/api/orders` | Daftar order beserta user |
| POST | `/api/orders` | Buat order (`user_id`, `item`, `quantity`, `total`) |
| GET | `/api/orders/{id}` | Detail order beserta user |
| PUT | `/api/orders/{id}` | Ganti semua data order |
| DELETE | `/api/orders/{id}` | Hapus order |

Marshmallow memvalidasi input dan membentuk output. Email harus valid; nama dan item wajib diisi; jumlah harus positif dan total harus angka nonnegatif. Kesalahan validasi mengembalikan HTTP 400, resource tidak ditemukan HTTP 404, dan email duplikat HTTP 409.

Contoh membuat user dan order menggunakan PowerShell:

```powershell
Invoke-RestMethod -Method Post http://localhost:6543/api/users -ContentType 'application/json' -Body '{"name":"Ayu","email":"ayu@example.com"}'
Invoke-RestMethod -Method Post http://localhost:6543/api/orders -ContentType 'application/json' -Body '{"user_id":1,"item":"Buku","quantity":2,"total":"50000.00"}'
```

## Menjalankan pengujian

```powershell
pytest
```

Pengujian mencakup pembuatan dan pembacaan user, pembuatan order dengan relasi user, serta validasi input. `.gitignore` mengecualikan `venv/`, `.env`, `__pycache__/`, dan `node_modules/`.
