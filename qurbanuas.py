import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import date
import qrcode
from PIL import Image, ImageTk

class AplikasiQurban:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Jual Beli Kambing Qurban Berkah Farm")
        self.root.geometry("950x620")
        self.root.configure(bg="#f4f6f9")

        # Header
        header = tk.Label(root, text="SISTEM PENJUALAN KAMBING QURBAN - BERKAH FARM", 
                          font=("Arial", 16, "bold"), bg="#2e7d32", fg="white", pady=12)
        header.pack(fill=tk.X)

        # Notebook (Tab untuk 3 Form utama)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.tab_input = tk.Frame(self.notebook, bg="#ffffff")
        self.tab_transaksi = tk.Frame(self.notebook, bg="#ffffff")
        self.tab_laporan = tk.Frame(self.notebook, bg="#ffffff")

        self.notebook.add(self.tab_input, text="  1. Form Input Data Kambing  ")
        self.notebook.add(self.tab_transaksi, text="  2. Form Transaksi Penjualan  ")
        self.notebook.add(self.tab_laporan, text="  3. Form Laporan & QR Code  ")

        self.setup_form_input()
        self.setup_form_transaksi()
        self.setup_form_laporan()

    def get_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="tama_qurban",
            password="qurban123",
            database="db_qurban_berkah"
        )

    # =========================================================================
    # FORM 1: FORM INPUT DATA KAMBING (CRUD)
    # =========================================================================
    def setup_form_input(self):
        frame_form = tk.LabelFrame(self.tab_input, text="Kelola Stok Kambing", font=("Arial", 11, "bold"), bg="#ffffff", padx=15, pady=15)
        frame_form.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        # Kode Kambing
        tk.Label(frame_form, text="Kode Kambing:", bg="#ffffff").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_kode = tk.Entry(frame_form, width=25)
        self.entry_kode.grid(row=0, column=1, pady=5)

        # Jenis Kambing (ComboBox)
        tk.Label(frame_form, text="Jenis Kambing:", bg="#ffffff").grid(row=1, column=0, sticky="w", pady=5)
        self.combo_jenis = ttk.Combobox(frame_form, values=["Etawa", "Jawa Randu", "Kacang", "Boer", "Gibas"], state="readonly", width=22)
        self.combo_jenis.grid(row=1, column=1, pady=5)
        self.combo_jenis.current(0)

        # Jenis Kelamin (RadioButton)
        tk.Label(frame_form, text="Kelamin:", bg="#ffffff").grid(row=2, column=0, sticky="w", pady=5)
        self.var_kelamin = tk.StringVar(value="Jantan")
        frame_rb = tk.Frame(frame_form, bg="#ffffff")
        frame_rb.grid(row=2, column=1, sticky="w", pady=5)
        tk.Radiobutton(frame_rb, text="Jantan", variable=self.var_kelamin, value="Jantan", bg="#ffffff").pack(side=tk.LEFT)
        tk.Radiobutton(frame_rb, text="Betina", variable=self.var_kelamin, value="Betina", bg="#ffffff").pack(side=tk.LEFT)

        # Bobot
        tk.Label(frame_form, text="Bobot (kg):", bg="#ffffff").grid(row=3, column=0, sticky="w", pady=5)
        self.entry_bobot = tk.Entry(frame_form, width=25)
        self.entry_bobot.grid(row=3, column=1, pady=5)

        # Harga
        tk.Label(frame_form, text="Harga (Rp):", bg="#ffffff").grid(row=4, column=0, sticky="w", pady=5)
        self.entry_harga = tk.Entry(frame_form, width=25)
        self.entry_harga.grid(row=4, column=1, pady=5)

        # Status (ComboBox)
        tk.Label(frame_form, text="Status:", bg="#ffffff").grid(row=5, column=0, sticky="w", pady=5)
        self.combo_status = ttk.Combobox(frame_form, values=["Tersedia", "Terjual"], state="readonly", width=22)
        self.combo_status.grid(row=5, column=1, pady=5)
        self.combo_status.current(0)

        # Tombol Aksi (PushButton)
        frame_btn = tk.Frame(frame_form, bg="#ffffff")
        frame_btn.grid(row=6, column=0, columnspan=2, pady=15)

        tk.Button(frame_btn, text="Simpan", bg="#2e7d32", fg="white", width=9, command=self.simpan_kambing).grid(row=0, column=0, padx=3)
        tk.Button(frame_btn, text="Edit", bg="#f57c00", fg="white", width=9, command=self.edit_kambing).grid(row=0, column=1, padx=3)
        tk.Button(frame_btn, text="Hapus", bg="#c62828", fg="white", width=9, command=self.hapus_kambing).grid(row=0, column=2, padx=3)
        tk.Button(frame_btn, text="Reset", bg="#616161", fg="white", width=9, command=self.reset_form_kambing).grid(row=1, column=1, pady=5)

        # Tabel Data Kambing
        frame_tabel = tk.Frame(self.tab_input, bg="#ffffff")
        frame_tabel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        cols = ("Kode", "Jenis", "Kelamin", "Bobot", "Harga", "Status")
        self.tree_kambing = ttk.Treeview(frame_tabel, columns=cols, show="headings")
        for col in cols:
            self.tree_kambing.heading(col, text=col)
            self.tree_kambing.column(col, width=85, anchor="center")
        self.tree_kambing.pack(fill=tk.BOTH, expand=True)
        self.tree_kambing.bind("<ButtonRelease-1>", self.pilih_kambing)

        self.load_data_kambing()

    def load_data_kambing(self):
        for item in self.tree_kambing.get_children():
            self.tree_kambing.delete(item)
        try:
            db = self.get_db()
            cursor = db.cursor()
            cursor.execute("SELECT * FROM kambing")
            for row in cursor.fetchall():
                self.tree_kambing.insert("", tk.END, values=row)
            db.close()
        except Exception as e:
            messagebox.showerror("Error Database", f"Gagal memuat data kambing:\n{e}")

    def simpan_kambing(self):
        kode = self.entry_kode.get().strip()
        jenis = self.combo_jenis.get()
        kelamin = self.var_kelamin.get()
        bobot = self.entry_bobot.get().strip()
        harga = self.entry_harga.get().strip()
        status = self.combo_status.get()

        if not kode or not bobot or not harga:
            messagebox.showwarning("Peringatan", "Semua field wajib diisi!")
            return

        if not bobot.isdigit() or not harga.isdigit():
            messagebox.showwarning("Peringatan", "Bobot dan Harga harus berupa angka bulat tanpa titik/koma!")
            return

        try:
            db = self.get_db()
            cursor = db.cursor()
            sql = "INSERT INTO kambing VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (kode, jenis, kelamin, int(bobot), int(harga), status))
            db.commit()
            db.close()
            messagebox.showinfo("Sukses", "Data kambing berhasil disimpan!")
            self.load_data_kambing()
            self.update_combo_kambing_tersedia()
            self.reset_form_kambing()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menyimpan: {e}")

    def edit_kambing(self):
        kode = self.entry_kode.get().strip()
        bobot = self.entry_bobot.get().strip()
        harga = self.entry_harga.get().strip()

        if not kode:
            messagebox.showwarning("Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        if not bobot.isdigit() or not harga.isdigit():
            messagebox.showwarning("Peringatan", "Bobot dan Harga harus berupa angka bulat tanpa titik/koma!")
            return

        try:
            db = self.get_db()
            cursor = db.cursor()
            sql = "UPDATE kambing SET jenis=%s, kelamin=%s, bobot=%s, harga=%s, status=%s WHERE kode_kambing=%s"
            cursor.execute(sql, (self.combo_jenis.get(), self.var_kelamin.get(), int(bobot), int(harga), self.combo_status.get(), kode))
            db.commit()
            db.close()
            messagebox.showinfo("Sukses", "Data kambing berhasil diperbarui!")
            self.load_data_kambing()
            self.update_combo_kambing_tersedia()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal mengedit: {e}")

    def hapus_kambing(self):
        kode = self.entry_kode.get().strip()
        if not kode:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin dihapus!")
            return
        if messagebox.askyesno("Konfirmasi", f"Hapus data kambing {kode}?"):
            try:
                db = self.get_db()
                cursor = db.cursor()
                cursor.execute("DELETE FROM kambing WHERE kode_kambing=%s", (kode,))
                db.commit()
                db.close()
                self.load_data_kambing()
                self.update_combo_kambing_tersedia()
                self.reset_form_kambing()
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus: {e}")

    def pilih_kambing(self, event):
        selected = self.tree_kambing.focus()
        values = self.tree_kambing.item(selected, "values")
        if values:
            self.reset_form_kambing()
            self.entry_kode.insert(0, values[0])
            self.combo_jenis.set(values[1])
            self.var_kelamin.set(values[2])
            self.entry_bobot.insert(0, values[3])
            self.entry_harga.insert(0, values[4])
            self.combo_status.set(values[5])

    def reset_form_kambing(self):
        self.entry_kode.delete(0, tk.END)
        self.combo_jenis.current(0)
        self.var_kelamin.set("Jantan")
        self.entry_bobot.delete(0, tk.END)
        self.entry_harga.delete(0, tk.END)
        self.combo_status.current(0)

    # =========================================================================
    # FORM 2: FORM TRANSAKSI PENJUALAN
    # =========================================================================
    def setup_form_transaksi(self):
        frame_trx = tk.LabelFrame(self.tab_transaksi, text="Input Transaksi Pembelian Qurban", font=("Arial", 11, "bold"), bg="#ffffff", padx=20, pady=20)
        frame_trx.pack(pady=20, padx=20, fill=tk.X)

        tk.Label(frame_trx, text="Nama Shohibul Qurban (Pembeli):", bg="#ffffff").grid(row=0, column=0, sticky="w", pady=8)
        self.entry_pembeli = tk.Entry(frame_trx, width=35)
        self.entry_pembeli.grid(row=0, column=1, pady=8, padx=10)

        tk.Label(frame_trx, text="No. WhatsApp / HP:", bg="#ffffff").grid(row=1, column=0, sticky="w", pady=8)
        self.entry_hp = tk.Entry(frame_trx, width=35)
        self.entry_hp.grid(row=1, column=1, pady=8, padx=10)

        tk.Label(frame_trx, text="Pilih Kambing Tersedia:", bg="#ffffff").grid(row=2, column=0, sticky="w", pady=8)
        self.combo_pilih_kambing = ttk.Combobox(frame_trx, state="readonly", width=32)
        self.combo_pilih_kambing.grid(row=2, column=1, pady=8, padx=10)
        self.combo_pilih_kambing.bind("<<ComboboxSelected>>", self.tampilkan_detail_harga)

        tk.Label(frame_trx, text="Total Harga (Rp):", bg="#ffffff", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="w", pady=8)
        self.lbl_total_harga = tk.Label(frame_trx, text="Rp 0", bg="#ffffff", font=("Arial", 12, "bold"), fg="#2e7d32")
        self.lbl_total_harga.grid(row=3, column=1, sticky="w", pady=8, padx=10)

        tk.Button(frame_trx, text="Proses Transaksi & Buat QR", bg="#1565c0", fg="white", font=("Arial", 10, "bold"), 
                  padx=15, pady=8, command=self.proses_transaksi).grid(row=4, column=1, sticky="w", pady=15, padx=10)

        self.update_combo_kambing_tersedia()

    def update_combo_kambing_tersedia(self):
        try:
            db = self.get_db()
            cursor = db.cursor()
            cursor.execute("SELECT kode_kambing, jenis, bobot, harga FROM kambing WHERE status='Tersedia'")
            data = [f"{r[0]} - {r[1]} ({r[2]}kg) - Rp{r[3]}" for r in cursor.fetchall()]
            self.combo_pilih_kambing["values"] = data
            if data:
                self.combo_pilih_kambing.current(0)
                self.tampilkan_detail_harga(None)
            else:
                self.combo_pilih_kambing.set("")
                self.lbl_total_harga.config(text="Rp 0")
            db.close()
        except Exception:
            pass

    def tampilkan_detail_harga(self, event):
        pilihan = self.combo_pilih_kambing.get()
        if pilihan:
            harga = pilihan.split("Rp")[1]
            self.lbl_total_harga.config(text=f"Rp {int(harga):,}")

    def proses_transaksi(self):
        pembeli = self.entry_pembeli.get().strip()
        hp = self.entry_hp.get().strip()
        pilihan = self.combo_pilih_kambing.get()

        if not pembeli or not hp or not pilihan:
            messagebox.showwarning("Peringatan", "Lengkapi data pembeli dan pilih kambing!")
            return

        kode_kambing = pilihan.split(" - ")[0]
        harga = int(pilihan.split("Rp")[1])
        tgl_sekarang = date.today()

        try:
            db = self.get_db()
            cursor = db.cursor()
            
            cursor.execute("INSERT INTO transaksi (tanggal, nama_pembeli, no_hp, kode_kambing, total_bayar) VALUES (%s, %s, %s, %s, %s)",
                           (tgl_sekarang, pembeli, hp, kode_kambing, harga))
            
            cursor.execute("UPDATE kambing SET status='Terjual' WHERE kode_kambing=%s", (kode_kambing,))
            
            db.commit()
            db.close()

            messagebox.showinfo("Berhasil", "Transaksi berhasil dicatat! Silakan cek tab Laporan untuk melihat QR Code bukti pembelian.")
            self.entry_pembeli.delete(0, tk.END)
            self.entry_hp.delete(0, tk.END)
            self.load_data_kambing()
            self.update_combo_kambing_tersedia()
            self.load_data_laporan()
        except Exception as e:
            messagebox.showerror("Error", f"Transaksi gagal: {e}")

    # =========================================================================
    # FORM 3: FORM LAPORAN & QR CODE GENERATOR (BONUS)
    # =========================================================================
    def setup_form_laporan(self):
        frame_kiri = tk.Frame(self.tab_laporan, bg="#ffffff")
        frame_kiri.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(frame_kiri, text="Laporan Penjualan Kambing Qurban", font=("Arial", 12, "bold"), bg="#ffffff").pack(anchor="w", pady=5)

        cols = ("ID", "Tanggal", "Pembeli", "No HP", "Kode Kambing", "Total Bayar")
        self.tree_laporan = ttk.Treeview(frame_kiri, columns=cols, show="headings")
        for col in cols:
            self.tree_laporan.heading(col, text=col)
            self.tree_laporan.column(col, width=95, anchor="center")
        self.tree_laporan.pack(fill=tk.BOTH, expand=True)
        self.tree_laporan.bind("<ButtonRelease-1>", self.generate_qr_transaksi)

        self.lbl_total_pendapatan = tk.Label(frame_kiri, text="Total Pendapatan: Rp 0", font=("Arial", 11, "bold"), bg="#ffffff", fg="#2e7d32")
        self.lbl_total_pendapatan.pack(anchor="e", pady=10)

        # Panel Kanan untuk QR Code
        frame_kanan = tk.LabelFrame(self.tab_laporan, text="QR Code Bukti Transaksi", font=("Arial", 10, "bold"), bg="#ffffff", padx=15, pady=15)
        frame_kanan.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

        self.lbl_qr = tk.Label(frame_kanan, text="Klik baris transaksi\nuntuk menampilkan QR Code", bg="#eeeeee", width=28, height=12)
        self.lbl_qr.pack(pady=10)

        self.lbl_info_qr = tk.Label(frame_kanan, text="", bg="#ffffff", justify="left")
        self.lbl_info_qr.pack(pady=5)

        self.load_data_laporan()

    def load_data_laporan(self):
        for item in self.tree_laporan.get_children():
            self.tree_laporan.delete(item)
        try:
            db = self.get_db()
            cursor = db.cursor()
            cursor.execute("SELECT * FROM transaksi")
            total = 0
            for row in cursor.fetchall():
                self.tree_laporan.insert("", tk.END, values=row)
                total += row[5]
            self.lbl_total_pendapatan.config(text=f"Total Pendapatan: Rp {total:,}")
            db.close()
        except Exception:
            pass

    def generate_qr_transaksi(self, event):
        selected = self.tree_laporan.focus()
        values = self.tree_laporan.item(selected, "values")
        if values:
            isi_qr = (f"BUKTI QURBAN BERKAH FARM\n"
                      f"ID Trx: {values[0]}\n"
                      f"Tgl: {values[1]}\n"
                      f"Pembeli: {values[2]}\n"
                      f"Kambing: {values[4]}\n"
                      f"Lunas: Rp {int(values[5]):,}")
            
            qr = qrcode.make(isi_qr)
            qr = qr.resize((200, 200))
            self.qr_img = ImageTk.PhotoImage(qr)
            self.lbl_qr.config(image=self.qr_img, width=200, height=200, text="")
            self.lbl_info_qr.config(text=f"ID Transaksi: #{values[0]}\nPembeli: {values[2]}\nKode: {values[4]}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiQurban(root)
    root.mainloop()