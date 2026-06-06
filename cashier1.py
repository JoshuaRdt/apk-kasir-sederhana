import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class AplikasiKasir:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Aplikasi Kasir - Toko Kita")
        self.root.geometry("1000x650")
        self.root.configure(bg="#f4f6f9")

        # Data Produk (Bisa diubah/ditambah sesuai kebutuhan)
        self.daftar_produk = {
            "Kopi Susu": 15000,
            "Teh Manis": 5000,
            "Roti Bakar": 12000,
            "Nasi Goreng": 20000,
            "Mie Goreng": 18000,
            "Air Mineral": 4000
        }

        # Variabel Penyimpanan
        self.keranjang = {}
        self.total_harga = 0

        self.buat_interface()

    def buat_interface(self):
        # === HEADER ===
        header = tk.Frame(self.root, bg="#2c3e50", height=60)
        header.pack(fill="x")
        judul = tk.Label(header, text="TOKO KITA - KASIR", font=("Arial", 18, "bold"), fg="white", bg="#2c3e50")
        judul.pack(pady=15)

        # === MAIN FRAME ===
        main_frame = tk.Frame(self.root, bg="#f4f6f9")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # --- LEFT FRAME (Menu & Keranjang) ---
        left_frame = tk.Frame(main_frame, bg="#f4f6f9")
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Kategori/Daftar Produk
        produk_frame = tk.LabelFrame(left_frame, text=" Daftar Menu ", font=("Arial", 12, "bold"), bg="white", padx=10, pady=10)
        produk_frame.pack(fill="x", pady=(0, 10))

        # Membuat tombol produk secara dinamis
        row, col = 0, 0
        for produk, harga in self.daftar_produk.items():
            btn = tk.Button(produk_frame, text=f"{produk}\nRp {harga:,}", font=("Arial", 10), bg="#3498db", fg="white", 
                            width=15, height=3, command=lambda p=produk: self.tambah_ke_keranjang(p))
            btn.grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 3: # 4 Kolom per baris
                col = 0
                row += 1

        # Keranjang Belanja (Teks Area)
        keranjang_frame = tk.LabelFrame(left_frame, text=" Keranjang Belanja ", font=("Arial", 12, "bold"), bg="white", padx=10, pady=10)
        keranjang_frame.pack(fill="both", expand=True)

        self.txt_keranjang = tk.Text(keranjang_frame, font=("Courier", 10), height=12, bg="#fafafa")
        self.txt_keranjang.pack(fill="both", expand=True)
        self.update_tampilan_keranjang()

        # Tombol Reset Keranjang
        btn_hapus = tk.Button(keranjang_frame, text="Kosongkan Keranjang", bg="#e74c3c", fg="white", font=("Arial", 10, "bold"), command=self.reset_transaksi)
        btn_hapus.pack(anchor="e", pady=(5, 0))


        # --- RIGHT FRAME (Pembayaran & Struk) ---
        right_frame = tk.Frame(main_frame, bg="white", bd=2, relief="groove", width=350, padx=15, pady=15)
        right_frame.pack(side="right", fill="both", padx=(10, 0))
        right_frame.pack_propagate(False)

        # Total Label
        tk.Label(right_frame, text="TOTAL TAGIHAN:", font=("Arial", 11), bg="white").pack(anchor="w")
        self.lbl_total = tk.Label(right_frame, text="Rp 0", font=("Arial", 22, "bold"), fg="#27ae60", bg="white")
        self.lbl_total.pack(anchor="w", pady=(0, 15))

        # Input Pembayaran
        tk.Label(right_frame, text="Jumlah Bayar (Rp):", font=("Arial", 11), bg="white").pack(anchor="w")
        self.ent_bayar = tk.Entry(right_frame, font=("Arial", 14), width=20, bd=2, relief="solid")
        self.ent_bayar.pack(anchor="w", pady=(0, 10))
        self.ent_bayar.bind("<KeyRelease>", self.hitung_kembalian)

        # Kembalian Label
        tk.Label(right_frame, text="Kembalian:", font=("Arial", 11), bg="white").pack(anchor="w")
        self.lbl_kembalian = tk.Label(right_frame, text="Rp 0", font=("Arial", 16, "bold"), fg="#c0392b", bg="white")
        self.lbl_kembalian.pack(anchor="w", pady=(0, 20))

        # Tombol Cetak Struk
        btn_cetak = tk.Button(right_frame, text="BAYAR & CETAK STRUK", font=("Arial", 12, "bold"), bg="#2ecc71", fg="white", height=2, width=25, command=self.cetak_struk)
        btn_cetak.pack(fill="x", pady=5)

    # === LOGIKA APLIKASI ===

    def tambah_ke_keranjang(self, produk):
        if produk in self.keranjang:
            self.keranjang[produk] += 1
        else:
            self.keranjang[produk] = 1
        
        self.update_tampilan_keranjang()
        self.hitung_total()

    def update_tampilan_keranjang(self):
        self.txt_keranjang.config(state="normal")
        self.txt_keranjang.delete("1.0", tk.END)
        
        header_text = f"{'Nama Barang':<20}{'Qty':<6}{'Harga':<12}{'Subtotal':<12}\n"
        header_text += "="*50 + "\n"
        self.txt_keranjang.insert(tk.END, header_text)

        for produk, qty in self.keranjang.items():
            harga = self.daftar_produk[produk]
            subtotal = harga * qty
            item_text = f"{produk:<20}{qty:<6}Rp {harga:<10,}Rp {subtotal:,}\n"
            self.txt_keranjang.insert(tk.END, item_text)
            
        self.txt_keranjang.config(state="disabled")

    def hitung_total(self):
        self.total_harga = sum(self.daftar_produk[produk] * qty for produk, qty in self.keranjang.items())
        self.lbl_total.config(text=f"Rp {self.total_harga:,}")
        self.hitung_kembalian()

    def hitung_kembalian(self, event=None):
        try:
            input_bayar = self.ent_bayar.get()
            if input_bayar == "":
                bayar = 0
            else:
                bayar = int(input_bayar)
                
            kembalian = bayar - self.total_harga
            if kembalian >= 0:
                self.lbl_kembalian.config(text=f"Rp {kembalian:,}", fg="#27ae60")
            else:
                self.lbl_kembalian.config(text="Uang Kurang", fg="#e74c3c")
        except ValueError:
            self.lbl_kembalian.config(text="Input Salah", fg="#e74c3c")

    def cetak_struk(self):
        if not self.keranjang:
            messagebox.showwarning("Peringatan", "Keranjang belanja masih kosong!")
            return

        try:
            bayar = int(self.ent_bayar.get())
        except ValueError:
            messagebox.showerror("Error", "Masukkan jumlah pembayaran yang valid!")
            return

        if bayar < self.total_harga:
            messagebox.showerror("Error", "Uang pembayaran tidak cukup!")
            return

        kembalian = bayar - self.total_harga
        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Membuat Jendela Baru untuk Struk (Simulasi Cetak)
        struk_window = tk.Toplevel(self.root)
        struk_window.title("Struk Belanja")
        struk_window.geometry("350x500")
        
        txt_struk = tk.Text(struk_window, font=("Courier", 10), padx=10, pady=10)
        txt_struk.pack(fill="both", expand=True)

        # Desain teks struk belanja
        struk_text = "         TOKO KITA          \n"
        struk_text += "   Jl. Pahlawan No. 45, Kota    \n"
        struk_text += f" Waktu: {waktu}\n"
        struk_text += "="*32 + "\n"
        
        for produk, qty in self.keranjang.items():
            harga = self.daftar_produk[produk]
            subtotal = harga * qty
            struk_text += f"{produk}\n"
            struk_text += f"  {qty} x Rp {harga:,} = Rp {subtotal:,}\n"
            
        struk_text += "="*32 + "\n"
        struk_text += f"TOTAL     : Rp {self.total_harga:,}\n"
        struk_text += f"TUNAI     : Rp {bayar:,}\n"
        struk_text += f"KEMBALIAN : Rp {kembalian:,}\n"
        struk_text += "="*32 + "\n"
        struk_text += "    Terima Kasih Atas\n"
        struk_text += "    Kunjungan Anda!   \n"

        txt_struk.insert(tk.END, struk_text)
        txt_struk.config(state="disabled")
        
        # Reset setelah berhasil bayar
        self.reset_transaksi()

    def reset_transaksi(self):
        self.keranjang.clear()
        self.total_harga = 0
        self.update_tampilan_keranjang()
        self.lbl_total.config(text="Rp 0")
        self.ent_bayar.delete(0, tk.END)
        self.lbl_kembalian.config(text="Rp 0", fg="#c0392b")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKasir(root)
    root.mainloop()