# 🐐 Sistem Penjualan Kambing Qurban - Berkah Farm

Aplikasi desktop berbasis Python GUI (`Tkinter`) dan database `MySQL` yang dirancang untuk mengelola stok hewan qurban, mencatat transaksi penjualan, menyaring laporan bulanan, serta menghasilkan bukti pembayaran dan rekapitulasi omzet dalam bentuk **QR Code**.

Proyek ini disusun untuk memenuhi tugas **Final Project Mata Kuliah Pemrograman Berorientasi Objek (PBO)**.

## 📋 Daftar Isi

1. [Penerapan Konsep PBO (OOP)](#1-penerapan-konsep-pbo-oop)
2. [Fitur Utama & Kesesuaian Ketentuan](#2-fitur-utama--kesesuaian-ketentuan)
3. [Struktur Database MySQL](#3-struktur-database-mysql)
4. [Penjelasan Fungsi & Alur Kerja Kode](#4-penjelasan-fungsi--alur-kerja-kode)
5. [Instalasi & Cara Menjalankan (Linux)](#5-instalasi--cara-menjalankan-linux)

## 1. Penerapan Konsep PBO (OOP)

Kode program dibangun menggunakan paradigma **Pemrograman Berorientasi Objek** dengan struktur sebagai berikut:

* **Class (`AplikasiQurban`):** Seluruh komponen antarmuka (GUI), koneksi database, state rekapitulasi, dan logika bisnis dibungkus di dalam satu kelas utama `AplikasiQurban`.
* **Constructor (`__init__`):** Menginisialisasi jendela utama (`root`), mengatur ukuran layar (`1020x650`) dan judul aplikasi, membuat navigasi tab (`ttk.Notebook`), serta memanggil metode setup untuk ketiga form.
* **Encapsulation & State Management:** Atribut widget dan data sementara (seperti `self.entry_kode`, `self.tree_laporan`, `self.data_rekap_saat_ini`, dan `self.qr_img`) disimpan sebagai atribut instance (`self`) agar dapat saling bertukar data antar-tab secara sinkron.
* **Modularity (Methods):** Setiap proses bisnis dipisahkan ke dalam metode spesifik (seperti `simpan_kambing()`, `proses_transaksi()`, `filter_laporan_bulanan()`, `generate_qr_transaksi()`, dan `generate_qr_rekap_bulanan()`).

## 2. Fitur Utama & Kesesuaian Ketentuan

Aplikasi ini telah memenuhi seluruh spesifikasi proyek yang ditentukan:

* **3 Form Utama (Navigasi Tab):**
  1. **Form Input Data Kambing:** Mengelola data master stok hewan qurban.
  2. **Form Transaksi Penjualan:** Mencatat pembelian oleh *Shohibul Qurban*.
  3. **Form Laporan & QR Code:** Menampilkan rekapitulasi penjualan keseluruhan maupun per bulan beserta generator QR Code.
* **Komponen GUI Lengkap:** Menggunakan `Tk` (Window), `Label`, `Entry`, `Radiobutton` (pilihan kelamin), `ttk.Combobox` (pilihan jenis, status, stok kambing, serta filter bulan/tahun), `Button`, serta `ttk.Treeview` (tabel data).
* **Operasi CRUD Database:** Mendukung perintah SQL `INSERT`, `SELECT`, `UPDATE`, dan `DELETE` secara *real-time*.
* **Fitur Bonus (Dual-Mode QR Code Generator):**
  1. **QR Code Per Transaksi:** Mencetak kuitansi digital per pembeli saat baris tabel diklik.
  2. **QR Code Rekap Bulanan:** Mencetak ringkasan jumlah kambing terjual dan total omzet pada bulan & tahun terpilih.

## 3. Struktur Database MySQL

Aplikasi terhubung ke database lokal bernama **`db_qurban_berkah`** yang terdiri dari dua tabel berelasi:

### A. Tabel `kambing` (Data Master)

| Nama Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `kode_kambing` | `VARCHAR(10)` | **Primary Key**, kode unik kambing (misal: `KMB01`) |
| `jenis` | `VARCHAR(50)` | Jenis kambing (Etawa, Jawa Randu, Kacang, Boer, Gibas) |
| `kelamin` | `VARCHAR(15)` | Jenis kelamin (`Jantan` / `Betina`) |
| `bobot` | `INT` | Berat badan kambing dalam satuan kilogram |
| `harga` | `INT` | Harga jual kambing dalam Rupiah |
| `status` | `VARCHAR(20)` | Ketersediaan stok (`Tersedia` / `Terjual`) |

### B. Tabel `transaksi` (Data Penjualan)

| Nama Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `id_transaksi` | `INT` | **Primary Key** (`AUTO_INCREMENT`) |
| `tanggal` | `DATE` | Tanggal pencatatan transaksi otomatis |
| `nama_pembeli` | `VARCHAR(100)` | Nama pembeli / *Shohibul Qurban* |
| `no_hp` | `VARCHAR(20)` | Nomor telepon/WhatsApp pembeli |
| `kode_kambing` | `VARCHAR(10)` | **Foreign Key** yang merujuk ke `kambing(kode_kambing)` |
| `total_bayar` | `INT` | Nominal pembayaran sesuai harga kambing |

## 4. Penjelasan Fungsi & Alur Kerja Kode

### A. Koneksi Database
* **`get_db(self)`**: Membuka sesi koneksi ke server MySQL lokal menggunakan kredensial user khusus aplikasi (`tama_qurban`) dan mengembalikan objek koneksi untuk dieksekusi oleh `cursor`.

### B. Modul Form 1: Input & Manajemen Stok (`tab_input`)
* **`setup_form_input(self)`**: Membangun tata letak panel kiri (form input) dan panel kanan (tabel `Treeview`).
* **`load_data_kambing(self)`**: Menjalankan query `SELECT * FROM kambing` untuk menyegarkan tampilan tabel setiap kali ada perubahan data.
* **`simpan_kambing(self)`**: Memvalidasi input (memastikan field tidak kosong dan bobot/harga berupa angka bulat dengan `.isdigit()`), lalu mengeksekusi perintah `INSERT` ke database.
* **`edit_kambing(self)`**: Memperbarui data kambing yang dipilih berdasarkan `kode_kambing` menggunakan perintah `UPDATE`.
* **`hapus_kambing(self)`**: Menampilkan dialog konfirmasi (`messagebox.askyesno`), lalu menghapus baris data dari database dengan perintah `DELETE`.
* **`pilih_kambing(self, event)`**: *Event listener* saat pengguna mengklik baris di tabel; secara otomatis menyalin isi baris tersebut ke dalam kotak input agar mudah diedit.

### C. Modul Form 2: Transaksi Penjualan (`tab_transaksi`)
* **`update_combo_kambing_tersedia(self)`**: Memfilter data dari database dengan klausa `WHERE status='Tersedia'` agar kambing yang sudah laku tidak muncul lagi di daftar pilihan pembeli.
* **`tampilkan_detail_harga(self, event)`**: Memecah string pilihan dari `Combobox` untuk menampilkan nominal harga secara otomatis pada label total bayar.
* **`proses_transaksi(self)`**: Menjalankan dua operasi database dalam satu siklus transaksi:
  1. `INSERT INTO transaksi` untuk menyimpan riwayat pembeli.
  2. `UPDATE kambing SET status='Terjual'` untuk mengunci stok kambing yang dibeli.

### D. Modul Form 3: Laporan & Dual-Mode QR Code (`tab_laporan`)
* **`load_data_laporan(self)`**: Mengambil seluruh catatan dari tabel `transaksi` (`ORDER BY tanggal DESC`), menghitung jumlah ekor terjual serta total pendapatan keseluruhan, dan menyimpannya ke `self.data_rekap_saat_ini`.
* **`filter_laporan_bulanan(self)`**: Menyaring data transaksi berdasarkan bulan dan tahun yang dipilih menggunakan fungsi SQL `MONTH(tanggal)` dan `YEAR(tanggal)`, menghitung total ekor & omzet bulan tersebut, lalu otomatis merender QR Code rekap bulanan.
* **`generate_qr_transaksi(self, event)`**: *Event listener* saat baris tabel diklik. Menyusun string bukti transaksi individual dan merendernya menjadi gambar QR Code berukuran `200x200` piksel.
* **`generate_qr_rekap_bulanan(self)`**: Membaca state `self.data_rekap_saat_ini` dan merender QR Code ringkasan penjualan bulanan (periode, jumlah terjual, dan total omzet).

## 5. Instalasi & Cara Menjalankan (Linux)

1. **Instalasi Paket Sistem & Library Python:**
   ```bash
   sudo apt update && sudo apt install -y python3-tk mysql-server
   pip install mysql-connector-python qrcode[pil] pillow
   ```

2. **Konfigurasi Database & User MySQL:**
   ```sql
   CREATE DATABASE IF NOT EXISTS db_qurban_berkah;
   CREATE USER IF NOT EXISTS 'tama_qurban'@'localhost' IDENTIFIED BY 'qurban123';
   GRANT ALL PRIVILEGES ON db_qurban_berkah.* TO 'tama_qurban'@'localhost';
   FLUSH PRIVILEGES;
   ```

3. **Menjalankan Aplikasi:**
   ```bash
   python3 qurbanuas.py
   ```