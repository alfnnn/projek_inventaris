# Sistem Manajemen Inventaris Kantor

## 📌 Informasi Proyek
- **Nama Mahasiswa**: [Abdul fuad n]
- **NIM**: [230103043]
- **Mata Kuliah**: Pemrograman Python
- **Dosen**: Arvian Sofyan Majid
- **Prodi/Kelas**: Teknik Informatika 23A2

## 📖 Deskripsi
Aplikasi web berbasis Flask untuk mengelola inventaris barang di gudang komputer/kantor. Aplikasi ini mengimplementasikan operasi CRUD (Create, Read, Update, Delete) untuk manajemen data barang.

## 🎯 Fitur Utama
1. **Create (Tambah)** - Menambahkan barang baru ke database
2. **Read (Lihat)** - Menampilkan semua data barang dengan statistik
3. **Update (Edit)** - Mengubah data barang yang sudah ada
4. **Delete (Hapus)** - Menghapus data barang dari database

## 🛠️ Teknologi yang Digunakan
- **Backend**: Python 3.x, Flask
- **Database**: SQLite dengan SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5, Bootstrap Icons
- **Template Engine**: Jinja2

## 📁 Struktur Proyek
```
projek_inventaris/
│
├── app.py                 # File utama aplikasi Flask
├── inventaris.db          # Database SQLite
├── README.md              # Dokumentasi proyek
│
├── static/
│   └── style.css          # File CSS custom (Cyberpunk theme)
│
├── templates/
│   ├── base.html          # Template dasar
│   ├── index.html         # Halaman utama (daftar barang)
│   ├── tambah.html        # Form tambah barang
│   └── edit.html          # Form edit barang
│
└── venv/                  # Virtual environment (tidak dikumpulkan)
```

## 🚀 Cara Menjalankan Aplikasi

### 1. Persiapan Environment
```bash
# Buat virtual environment
python -m venv venv

# Aktivasi virtual environment
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install flask flask-sqlalchemy
```

### 3. Jalankan Aplikasi
```bash
python app.py
```

### 4. Akses Aplikasi
Buka browser dan akses: `http://127.0.0.1:5000`

## 💾 Model Database

### Tabel: Barang
| Field        | Type         | Deskripsi                    |
|--------------|--------------|------------------------------|
| id           | Integer      | Primary key (auto increment) |
| nama_barang  | String(100)  | Nama barang                  |
| kategori     | String(50)   | Kategori barang              |
| jumlah       | Integer      | Jumlah stok                  |
| status       | String(50)   | Status kondisi barang        |

### Status Kondisi:
- **Baik** - Kondisi normal, siap digunakan
- **Rusak Ringan** - Perlu perbaikan ringan
- **Rusak Berat** - Tidak dapat digunakan

## 🎨 Tampilan Aplikasi
Aplikasi menggunakan tema **Modern Cyberpunk** dengan:
- Warna gelap yang nyaman untuk mata
- Animasi smooth dan subtle
- Design responsive untuk berbagai ukuran layar
- Icons dan visual elements yang informatif

## 📊 Fitur Tambahan
- **Dashboard Statistics** - Menampilkan total items, quantity, dan categories
- **Flash Messages** - Notifikasi sukses/error untuk setiap aksi
- **Responsive Design** - Dapat diakses dari desktop, tablet, dan mobile
- **Search & Filter** - Mudah mencari dan memfilter data (dapat dikembangkan)
- **Real-time Status** - Menampilkan status online dan tanggal

## 🔐 Keamanan
- Flash message untuk feedback user
- Error handling dengan try-except
- Form validation
- SQL Injection protection (menggunakan SQLAlchemy ORM)

## 📝 Catatan Pengembangan
Proyek ini dibuat sebagai tugas Ujian Akhir Semester untuk mata kuliah Pemrograman Python dengan fokus pada:
- Pemahaman konsep CRUD
- Implementasi Flask framework
- Database management dengan SQLAlchemy
- Template rendering dengan Jinja2
- Styling dan UX design

## 🎓 Kesimpulan
Aplikasi ini berhasil mengimplementasikan sistem manajemen inventaris dengan operasi CRUD lengkap, menggunakan Flask sebagai framework, SQLite sebagai database, dan tampilan modern yang user-friendly.

---
**© 2025 Inventaris Gudang Komputer - Modern Edition**
