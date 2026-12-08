# Praktikum 6 — RESTful API Manajemen Matakuliah

## Identitas Praktikan

- Nama: Cornelius Adhi Prasetya
- NIM: 124140052
- Kelas Praktikum: RA

## Deskripsi

Aplikasi RESTful API berbasis Pyramid, SQLAlchemy, Alembic, dan PostgreSQL untuk mengelola data mahasiswa dan matakuliah. API menyediakan operasi CRUD berbasis JSON pada `/api/mahasiswa` dan `/api/matakuliah`. Nilai `sks` dan `semester` wajib berupa integer positif.

## Instalasi dan menjalankan

1. Siapkan PostgreSQL dan buat database `pyramid_mahasiswa`. Sesuaikan kredensial di `development.ini` bila berbeda.
2. Buat dan aktifkan virtual environment, lalu pasang aplikasi:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -e .
   pip install waitress
   ```

3. Jalankan migrasi dan isi data awal:

   ```powershell
   alembic -c development.ini upgrade head
   initialize_db development.ini
   ```

4. Jalankan server:

   ```powershell
   pserve development.ini
   ```

Server tersedia di `http://localhost:6543`.

## Endpoint

| Metode | URL | Fungsi |
| --- | --- | --- |
| GET | `/api/mahasiswa` | Daftar mahasiswa |
| GET | `/api/mahasiswa/{id}` | Detail mahasiswa |
| POST | `/api/mahasiswa` | Tambah mahasiswa (`nim`, `nama`, `jurusan`) |
| PUT | `/api/mahasiswa/{id}` | Ganti data mahasiswa |
| DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa |
| GET | `/api/matakuliah` | Daftar matakuliah |
| GET | `/api/matakuliah/{id}` | Detail matakuliah |
| POST | `/api/matakuliah` | Tambah matakuliah (`kode_mk`, `nama_mk`, `sks`, `semester`) |
| PUT | `/api/matakuliah/{id}` | Ganti data matakuliah |
| DELETE | `/api/matakuliah/{id}` | Hapus matakuliah |

## Contoh uji cURL

Contoh berikut menggunakan PowerShell dan server lokal. Simpan tangkapan layar hasil sukses untuk setiap endpoint di `screenshots/`, lalu tautkan atau sematkan gambar di bagian bukti.

```powershell
# Di PowerShell, --% menjaga kutipan JSON agar diterima curl.exe dengan benar.
# Mahasiswa: list, detail, create, update, delete
curl.exe http://localhost:6543/api/mahasiswa
curl.exe http://localhost:6543/api/mahasiswa/1
curl.exe --% -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nim\":\"124140053\",\"nama\":\"Nama Uji\",\"jurusan\":\"Teknik Informatika\"}"
curl.exe --% -X PUT http://localhost:6543/api/mahasiswa/ID_MAHASISWA_BARU -H "Content-Type: application/json" -d "{\"nim\":\"124140053\",\"nama\":\"Nama Uji Ubah\",\"jurusan\":\"Teknik Informatika\"}"
curl.exe -X DELETE http://localhost:6543/api/mahasiswa/ID_MAHASISWA_BARU

# Matakuliah: list, detail, create, update, delete
curl.exe http://localhost:6543/api/matakuliah
curl.exe http://localhost:6543/api/matakuliah/1
curl.exe --% -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF9999\",\"nama_mk\":\"Matakuliah Uji\",\"sks\":3,\"semester\":5}"
curl.exe --% -X PUT http://localhost:6543/api/matakuliah/ID_MK_BARU -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF9999\",\"nama_mk\":\"Matakuliah Uji Ubah\",\"sks\":4,\"semester\":6}"
curl.exe -X DELETE http://localhost:6543/api/matakuliah/ID_MK_BARU
```

Ganti `ID_MAHASISWA_BARU` dan `ID_MK_BARU` dengan nilai `id` yang dikembalikan oleh masing-masing permintaan POST.

Permintaan POST matakuliah dengan field wajib yang hilang atau `sks`/`semester` bernilai bukan integer positif akan mendapat HTTP 400. ID yang tidak ditemukan mendapat HTTP 404. `kode_mk` dan NIM duplikat mendapat HTTP 409.

## Bukti pengujian

Pengujian CRUD dilakukan terhadap server lokal menggunakan cURL di PowerShell. Ringkasan berikut memuat method, endpoint, status HTTP, dan respons hasil permintaan API, termasuk validasi HTTP 400 dan respons HTTP 404.

### Mahasiswa

![Bukti uji endpoint CRUD Mahasiswa](screenshots/mahasiswa-api-tests.png)

### Matakuliah

![Bukti uji endpoint CRUD Matakuliah](screenshots/matakuliah-api-tests.png)

Folder `venv/`, database lokal, bytecode Python, dan cache diabaikan oleh `.gitignore`.
