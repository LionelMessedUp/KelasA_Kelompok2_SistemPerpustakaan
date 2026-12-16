# Panduan Database MySQL Online (Gratis)

Aplikasi ini sekarang memakai MySQL melalui class `DatabaseStorage`
(`database_storage.py`). Kredensial dibaca dari file `.env`.

## 1. Pilih hosting MySQL gratis

Ketentuan tugas: **MySQL**, gratis, dan hanya perlu bertahan sampai presentasi (<= 1 bulan).

| Layanan | MySQL asli? | Remote access dari laptop? | Lama gratis | Catatan |
|---|---|---|---|---|
| **filess.io** | Ya | Ya | Tidak ada batas waktu (database di-pause setelah 30 hari tidak dipakai, tidak dihapus) | 2 database, 10 MB/database, 5 koneksi. Cukup untuk data buku. **Disarankan.** |
| **freedb.tech** | Ya (MySQL 8) | Ya, port 3306 | 30 hari (otomatis terhapus) | Cocok jika dibuat dekat hari presentasi. Wajib backup. |
| **freesqldatabase.com** | Ya | Ya | Situs lama, sebaiknya hanya untuk cadangan | Storage kecil (mulai 5 MB), phpMyAdmin tersedia |
| TiDB Cloud Starter | MySQL-compatible (bukan MySQL asli) | Ya, port 4000, TLS | Tanpa batas waktu | Hindari jika dosen benar-benar meminta MySQL asli |
| XAMPP / Laragon (lokal) | Ya | Lokal saja | Selamanya | Paling aman jika presentasi boleh memakai laptop sendiri tanpa internet |

Yang **tidak cocok**:
- **InfinityFree** — remote MySQL bukan fitur gratis (hanya bisa diakses dari hosting mereka, dan hosting mereka tidak mendukung Python).
- **Aiven free MySQL** — sudah dihentikan (tidak bisa membuat service baru sejak Nov 2026).
- **db4free.net** — sudah tidak melayani database.

## 2. Langkah daftar (contoh: filess.io)

1. Buka https://filess.io/free-mysql-hosting lalu daftar (tanpa kartu kredit).
2. Klik **Create database** -> pilih **MySQL** -> beri nama database.
3. Catat 5 nilai dari panel: `host`, `port`, `database name`, `user`, `password`.
4. Install dependency:
   ```bash
   pip install -r requirements.txt
   ```
5. Salin `.env.example` menjadi `.env`, lalu isi:
   ```
   DB_HOST=host-dari-panel
   DB_PORT=3306
   DB_USER=username-dari-panel
   DB_PASSWORD=password-dari-panel
   DB_NAME=nama-database-dari-panel
   ```
6. Uji koneksi:
   ```bash
   python cek_koneksi.py
   ```
   Jika muncul `[V] Koneksi database berhasil`, tabel `buku` otomatis sudah dibuat.
7. Jalankan aplikasi:
   ```bash
   python main.py
   ```

## 3. Struktur tabel (dibuat otomatis)

```sql
CREATE TABLE IF NOT EXISTS buku (
    kode_buku VARCHAR(50) PRIMARY KEY,
    judul VARCHAR(255) NOT NULL,
    penulis VARCHAR(255) NOT NULL,
    penerbit VARCHAR(255) NOT NULL,
    tahun_terbit INT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

Tabel juga bisa dibuat manual lewat phpMyAdmin/SQL editor hosting dengan query di atas.

## 4. Sebelum presentasi

- Jangan commit `.env` ke Git (sudah masuk `.gitignore`).
- Coba login dan `python cek_koneksi.py` dari laptop/koneksi yang akan dipakai presentasi.
- Jika memakai freedb.tech, catat tanggal kedaluwarsa (30 hari) dan siapkan file backup SQL.
- Data lama di `buku.txt` bisa diinput ulang lewat menu aplikasi atau lewat SQL editor hosting.
