[panduan_demo_presentasi_dosen.md](https://github.com/user-attachments/files/36340580/panduan_demo_presentasi_dosen.md)
# 🎓 Panduan Presentasi & Demo Aplikasi (UAS PBO)

Dokumen ini disusun sebagai panduan bagi seluruh anggota kelompok saat mempresentasikan dan mendemonstrasikan aplikasi **Sistem Penjualan Kambing Qurban - Berkah Farm** di hadapan dosen pengampu (**Intan Nur Farida, M.Kom.**).

> **Catatan Penting UAS:** Seluruh anggota kelompok wajib memahami alur kerja aplikasi dan struktur kodenya karena penilaian demo dilakukan secara individu meskipun pengerjaan aplikasi dilakukan berkelompok.

---

## 1. Pembukaan & Penjelasan Latar Belakang Aplikasi

Saat memulai presentasi, jelaskan identitas aplikasi secara singkat dan jelas:

* **Judul Aplikasi:** *Aplikasi Jual Beli Kambing Qurban Berkah Farm*
* **Permasalahan yang Diselesaikan:** Pada momen Idul Adha, pencatatan stok hewan qurban (jenis, bobot, harga) dan status ketersediaannya sering kali tercampur jika masih dicatat secara manual, sehingga berisiko terjadi penjualan ganda pada hewan yang sama. Selain itu, penjual membutuhkan rekapitulasi omzet bulanan dan bukti transaksi digital yang praktis.
* **Teknologi yang Digunakan:**
  * Bahasa Pemrograman: **Python 3** (dengan paradigma OOP).
  * Library GUI: **Tkinter & ttk** (berjalan native di sistem operasi Linux).
  * Database: **MySQL** (`mysql-connector-python`).
  * Fitur Tambahan (Bonus): **QR Code Generator** (`qrcode` & `Pillow`).

---

## 2. Skenario Demo Langsung (Urutan Langkah di Depan Dosen)

Jalankan aplikasi dari terminal (`python qurbanuas.py`), lalu demonstrasikan fitur secara berurutan dari Tab 1 hingga Tab 3:

### Langkah 1: Demo Form Input Data Kambing (Tab 1)
1. Tunjukkan komponen GUI wajib yang ada di form ini: `Label`, `Entry` (Kode, Bobot, Harga), `ComboBox` (Jenis & Status), `RadioButton` (Jantan/Betina), dan `Button` (Simpan, Edit, Hapus, Reset).
2. **Demo `INSERT` (Simpan):** Masukkan satu data kambing baru (misal: Kode `KMB10`, Jenis `Etawa`, Kelamin `Jantan`, Bobot `35`, Harga `3500000`, Status `Tersedia`), lalu klik **Simpan**. Tunjukkan data langsung masuk ke tabel kanan dan tersimpan di MySQL.
3. **Demo `UPDATE` (Edit):** Klik salah satu baris di tabel, ubah harganya atau bobotnya, lalu klik **Edit**.
4. **Demo `DELETE` (Hapus):** Pilih data uji coba lain, klik **Hapus**, dan konfirmasi dialog penghapusan.

### Langkah 2: Demo Form Transaksi Penjualan (Tab 2)
1. Pindah ke tab **2. Form Transaksi Penjualan**.
2. Jelaskan bahwa daftar pada *ComboBox* **Pilih Kambing Tersedia** hanya memunculkan kambing yang berstatus `Tersedia` (`WHERE status='Tersedia'`).
3. Isi **Nama Shohibul Qurban** dan **No. WhatsApp**, pilih kambing yang baru diinput tadi (`KMB10`), tunjukkan bahwa harga otomatis muncul, lalu klik **Proses Transaksi & Buat QR**.
4. **Poin Penting untuk Dijelaskan:** Kembali sebentar ke **Tab 1** dan tunjukkan kepada dosen bahwa status `KMB10` otomatis berubah dari `Tersedia` menjadi `Terjual` (efek dari query `UPDATE` otomatis saat transaksi berhasil).

### Langkah 3: Demo Form Laporan & Dual-Mode QR Code (Tab 3)
1. Pindah ke tab **3. Form Laporan & QR Code**.
2. **Demo QR Per Transaksi:** Klik baris transaksi yang baru saja dibuat pada tabel laporan. Tunjukkan bahwa panel kanan langsung menampilkan **Mode: QR Per Transaksi** berisi kuitansi digital pembeli tersebut.
3. **Demo Rekap & QR Per Bulan:** Pilih Bulan dan Tahun pada bagian **Filter Rekap Bulanan**, lalu klik **Filter Bulan Ini**. Tunjukkan bahwa:
   * Tabel otomatis menyaring transaksi pada bulan tersebut.
   * Ringkasan di bawah tabel menghitung **jumlah ekor terjual** dan **total omzet bulan tersebut**.
   * Panel kanan otomatis berganti menjadi **Mode: QR Rekap Bulanan** yang memuat ringkasan penjualan sebulan.

---

## 3. Kamus Penjelasan Kode (Jika Dosen Bertanya Teknis)

Gunakan poin-poin berikut jika dosen meminta penjelasan bagian kode tertentu:

| Bagian / Nama Fungsi | Penjelasan Singkat Saat Ditanya Dosen |
| :--- | :--- |
| **`class AplikasiQurban`** | Kelas utama yang membungkus seluruh tampilan GUI, variabel state, dan fungsi database dalam satu objek (konsep *Encapsulation*). |
| **`def __init__(self, root)`** | *Constructor* yang pertama kali dijalankan saat program dibuka. Berfungsi membuat jendela utama, header, dan 3 tab navigasi (`ttk.Notebook`). |
| **`def get_db(self)`** | Metode khusus untuk membuka koneksi ke database MySQL `db_qurban_berkah`. Dipanggil setiap kali aplikasi melakukan operasi SQL. |
| **`self.tree_kambing` / `self.tree_laporan`** | Widget `ttk.Treeview` yang berfungsi menampilkan hasil query `SELECT` dari database MySQL dalam bentuk tabel baris dan kolom. |
| **`.bind("<ButtonRelease-1>", ...)`** | *Event handling* di Tkinter. Saat pengguna mengklik kiri pada baris tabel, Python otomatis menjalankan fungsi `pilih_kambing` (di Tab 1) atau `generate_qr_transaksi` (di Tab 3). |
| **`def proses_transaksi(self)`** | Menjalankan 2 perintah SQL berurutan: `INSERT` ke tabel `transaksi` untuk mencatat pembelian, dan `UPDATE` ke tabel `kambing` untuk mengubah status menjadi `Terjual`. |
| **`MONTH(tanggal)` & `YEAR(tanggal)`** | Fungsi bawaan SQL pada `filter_laporan_bulanan()` untuk mengekstrak bulan dan tahun dari kolom `tanggal` sehingga rekap bulanan akurat. |
| **`qrcode.make()` & `ImageTk.PhotoImage()`** | `qrcode.make()` mengubah teks struk/rekap menjadi objek gambar QR, sedangkan `ImageTk.PhotoImage()` mengonversi gambar tersebut agar bisa dirender di dalam widget `tk.Label` Tkinter. |

---

## 4. Antisipasi Pertanyaan Dosen Saat Demo

1. **Tanya:** *"Mengapa menggunakan database relasional (2 tabel)?"*
   * **Jawab:** *"Agar data master kambing dan data transaksi terpisah secara normalisasi, Bu. Tabel `transaksi` terhubung dengan tabel `kambing` melalui Foreign Key `kode_kambing`, sehingga riwayat transaksi tetap rapi dan stok kambing bisa otomatis berubah menjadi 'Terjual' saat dibeli."*
2. **Tanya:** *"Bagaimana jika user menginput huruf pada kolom bobot atau harga?"*
   * **Jawab:** *"Di dalam fungsi `simpan_kambing()` dan `edit_kambing()`, kami sudah menambahkan validasi `.isdigit()`. Jika input bukan angka bulat, program akan memunculkan pesan peringatan (`messagebox.showwarning`) sehingga aplikasi tidak mengalami error atau crash."*
3. **Tanya:** *"Apa perbedaan kedua QR Code yang ada di Form Laporan?"*
   * **Jawab:** *"Yang pertama adalah QR Per Transaksi yang muncul saat baris tabel diklik, fungsinya sebagai bukti kuitansi digital untuk masing-masing pembeli. Yang kedua adalah QR Rekap Bulanan yang merangkum total kambing terjual dan total pendapatan dalam satu bulan untuk laporan pemilik peternakan."*
