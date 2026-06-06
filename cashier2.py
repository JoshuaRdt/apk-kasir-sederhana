import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import datetime
import uuid
import tempfile

# ==============================================================================
# FUNGSI PEMBANTU (HELPER FUNCTIONS)
# ==============================================================================

def format_rupiah(angka):
    """Mengubah angka menjadi format string Rupiah (Rp)"""
    try:
        return f"Rp {int(round(float(angka))):,}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp 0"

def get_default_products():
    """Mengembalikan data dummy produk sesuai spesifikasi"""
    return [
        {"id": str(uuid.uuid4()), "name": "Indomie Goreng", "price": 3500, "stock": 100},
        {"id": str(uuid.uuid4()), "name": "Aqua 600ml", "price": 4000, "stock": 80},
        {"id": str(uuid.uuid4()), "name": "Teh Botol", "price": 5000, "stock": 60},
        {"id": str(uuid.uuid4()), "name": "Roti Coklat", "price": 7500, "stock": 40},
        {"id": str(uuid.uuid4()), "name": "Susu UHT", "price": 8000, "stock": 30},
        {"id": str(uuid.uuid4()), "name": "Kopi Sachet", "price": 2500, "stock": 120},
        {"id": str(uuid.uuid4()), "name": "Chitato", "price": 10000, "stock": 25},
        {"id": str(uuid.uuid4()), "name": "SilverQueen Mini", "price": 12000, "stock": 20}
    ]

# ==============================================================================
# CLASS: PRODUCT MANAGER
# Mengelola data produk (CRUD) dan penyimpanan ke JSON
# ==============================================================================<think>



import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import datetime
import uuid
import tempfile

# ==============================================================================
# FUNGSI PEMBANTU (HELPER FUNCTIONS)
# ==============================================================================

def format_rupiah(angka):
    """Mengubah angka menjadi format string Rupiah (Rp)"""
    try:
        return f"Rp {int(round(float(angka))):,}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp 0"

def get_default_products():
    """Mengembalikan data dummy produk sesuai spesifikasi"""
    return [
        {"id": str(uuid.uuid4()), "name": "Indomie Goreng", "price": 3500, "stock": 100},
        {"id": str(uuid.uuid4()), "name": "Aqua 600ml", "price": 4000, "stock": 80},
        {"id": str(uuid.uuid4()), "name": "Teh Botol", "price": 5000, "stock": 60},
        {"id": str(uuid.uuid4()), "name": "Roti Coklat", "price": 7500, "stock": 40},
        {"id": str(uuid.uuid4()), "name": "Susu UHT", "price": 8000, "stock": 30},
        {"id": str(uuid.uuid4()), "name": "Kopi Sachet", "price": 2500, "stock": 120},
        {"id": str(uuid.uuid4()), "name": "Chitato", "price": 10000, "stock": 25},
        {"id": str(uuid.uuid4()), "name": "SilverQueen Mini", "price": 12000, "stock": 20}
    ]

# ==============================================================================
# CLASS: PRODUCT MANAGER
# Mengelola data produk (CRUD) dan penyimpanan ke JSON
# ==============================================================================

class ProductManager:
    def __init__(self, filename="products.json"):
        self.filename = filename
        self.products = []
        self.load_products()

    def load_products(self):
        """Memuat data produk dari JSON. Jika rusak/kosong, buat ulang dengan data default."""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.products = json.load(f)
                    if not isinstance(self.products, list):
                        raise ValueError("Format JSON tidak valid")
            else:
                self.products = get_default_products()
                self.save_products()
        except (json.JSONDecodeError, ValueError, Exception):
            # Jika file rusak, reset ke data default
            self.products = get_default_products()
            self.save_products()

    def save_products(self):
        """Menyimpan data produk ke file JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.products, f, indent=4, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menyimpan data produk: {e}")

    def get_all_products(self):
        return self.products

    def search_products(self, keyword):
        """Mencari produk berdasarkan nama (case-insensitive)"""
        keyword = keyword.lower()
        return [p for p in self.products if keyword in p['name'].lower()]

    def add_product(self, name, price, stock):
        """Menambah produk baru"""
        new_product = {
            "id": str(uuid.uuid4()),
            "name": name.strip(),
            "price": float(price),
            "stock": int(stock)
        }
        self.products.append(new_product)
        self.save_products()
        return new_product

    def update_product(self, product_id, name, price, stock):
        """Mengupdate data produk yang sudah ada"""
        for p in self.products:
            if p['id'] == product_id:
                p['name'] = name.strip()
                p['price'] = float(price)
                p['stock'] = int(stock)
                self.save_products()
                return True
        return False

    def delete_product(self, product_id):
        """Menghapus produk berdasarkan ID"""
        self.products = [p for p in self.products if p['id'] != product_id]
        self.save_products()

    def reduce_stock(self, product_id, qty):
        """Mengurangi stok produk setelah transaksi berhasil"""
        for p in self.products:
            if p['id'] == product_id:
                p['stock'] -= qty
                self.save_products()
                return True
        return False

# ==============================================================================
# CLASS: TRANSACTION MANAGER
# Mengelola keranjang belanja, perhitungan, dan riwayat transaksi
# ==============================================================================

class TransactionManager:
    def __init__(self, filename="transactions.json"):
        self.filename = filename
        self.transactions = []
        self.cart = []
        self.load_transactions()

    def load_transactions(self):
        """Memuat riwayat transaksi dari JSON"""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.transactions = json.load(f)
                    if not isinstance(self.transactions, list):
                        raise ValueError("Format JSON tidak valid")
            else:
                self.transactions = []
                self.save_transactions()
        except (json.JSONDecodeError, ValueError, Exception):
            self.transactions = []
            self.save_transactions()

    def save_transactions(self):
        """Menyimpan riwayat transaksi ke file JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.transactions, f, indent=4, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menyimpan riwayat transaksi: {e}")

    def add_to_cart(self, product, qty):
        """Menambah item ke keranjang atau menambah qty jika sudah ada"""
        qty = int(qty)
        if qty <= 0:
            raise ValueError("Jumlah beli harus lebih dari 0")
        
        # Cek ketersediaan stok
        available_stock = product['stock']
        current_in_cart = sum(item['qty'] for item in self.cart if item['id'] == product['id'])
        
        if (current_in_cart + qty) > available_stock:
            raise ValueError(f"Stok tidak mencukupi! Sisa stok: {available_stock}")

        # Cek apakah produk sudah ada di keranjang
        for item in self.cart:
            if item['id'] == product['id']:
                item['qty'] += qty
                item['subtotal'] = item['qty'] * item['price']
                return item
        
        # Jika belum ada, tambahkan sebagai item baru
        new_item = {
            "id": product['id'],
            "name": product['name'],
            "price": float(product['price']),
            "qty": qty,
            "subtotal": float(product['price']) * qty
        }
        self.cart.append(new_item)
        return new_item

    def remove_from_cart(self, product_id):
        """Menghapus item dari keranjang"""
        self.cart = [item for item in self.cart if item['id'] != product_id]

    def clear_cart(self):
        """Mengosongkan keranjang"""
        self.cart = []

    def calculate_totals(self, discount_percent=0.0):
        """Menghitung subtotal, diskon, pajak, dan grand total"""
        subtotal = sum(item['subtotal'] for item in self.cart)
        discount_amount = subtotal * (float(discount_percent) / 100.0)
        after_discount = subtotal - discount_amount
        tax = after_discount * 0.10  # Pajak 10%
        grand_total = after_discount + tax
        
        return subtotal, discount_amount, tax, grand_total

    def process_payment(self, cash, discount_percent, product_manager):
        """Memproses pembayaran, validasi, update stok, dan simpan transaksi"""
        if not self.cart:
            raise ValueError("Keranjang belanja kosong!")

        subtotal, discount, tax, grand_total = self.calculate_totals(discount_percent)
        cash = float(cash)

        if cash < grand_total:
            raise ValueError("Uang tunai kurang!")

        change = cash - grand_total
        tx_id = str(uuid.uuid4())
        date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        transaction = {
            "id": tx_id,
            "date": date_str,
            "items": self.cart.copy(),
            "subtotal": subtotal,
            "discount": discount,
            "tax": tax,
            "grand_total": grand_total,
            "cash": cash,
            "change": change
        }

        # Kurangi stok untuk setiap item di keranjang
        for item in self.cart:
            product_manager.reduce_stock(item['id'], item['qty'])

        # Simpan transaksi dan kosongkan keranjang
        self.transactions.append(transaction)
        self.save_transactions()
        self.clear_cart()

        return transaction

# ==============================================================================
# CLASS: RECEIPT MANAGER
# Mengelola pembuatan dan pencetakan struk
# ==============================================================================

class ReceiptManager:
    @staticmethod
    def generate_receipt_text(transaction, store_name="TOKO MAJU JAYA"):
        """Membuat format teks struk seperti minimarket"""
        lines = []
        lines.append("=" * 32)
        lines.append(f"{store_name:^32}")
        lines.append("=" * 32)
        lines.append(f"No: {transaction['id'][:8].upper()}")
        lines.append(f"Tgl: {transaction['date']}")
        lines.append("-" * 32)
        
        for item in transaction['items']:
            name_cut = item['name'][:20].ljust(20)
            qty_str = str(item['qty']).ljust(2)
            price_str = format_rupiah(item['price']).rjust(12)
            sub_str = format_rupiah(item['subtotal']).rjust(12)
            lines.append(f"{name_cut}")
            lines.append(f"{qty_str} x {price_str} {sub_str}")
            
        lines.append("-" * 32)
        lines.append(f"Subtotal:   {format_rupiah(transaction['subtotal']).rjust(15)}")
        lines.append(f"Diskon:     {format_rupiah(transaction['discount']).rjust(15)}")
        lines.append(f"Pajak (10%):{format_rupiah(transaction['tax']).rjust(15)}")
        lines.append(f"TOTAL:      {format_rupiah(transaction['grand_total']).rjust(15)}")
        lines.append("-" * 32)
        lines.append(f"Tunai:      {format_rupiah(transaction['cash']).rjust(15)}")
        lines.append(f"Kembali:    {format_rupiah(transaction['change']).rjust(15)}")
        lines.append("=" * 32)
        lines.append(" Terima Kasih Atas Kunjungan Anda ".center(32, "="))
        
        return "\n".join(lines)

    @staticmethod
    def show_receipt_gui(parent, transaction):
        """Menampilkan jendela struk"""
        receipt_window = tk.Toplevel(parent)
        receipt_window.title("Struk Pembayaran")
        receipt_window.geometry("400x500")
        receipt_window.transient(parent)
        receipt_window.grab_set()

        text_area = tk.Text(receipt_window, font=("Courier New", 10), wrap=tk.WORD)
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        receipt_text = ReceiptManager.generate_receipt_text(transaction)
        text_area.insert(tk.END, receipt_text)
        text_area.config(state=tk.DISABLED)

        btn_frame = ttk.Frame(receipt_window)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)

        def print_action():
            ReceiptManager.print_receipt(transaction, receipt_window)

        ttk.Button(btn_frame, text="Cetak Struk (Print)", command=print_action).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Tutup", command=receipt_window.destroy).pack(side=tk.RIGHT, padx=5)

    @staticmethod
    def print_receipt(transaction, parent_window):
        """Mencetak struk menggunakan fungsi bawaan Windows atau menampilkan pesan fallback"""
        try:
            receipt_text = ReceiptManager.generate_receipt_text(transaction)
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                f.write(receipt_text)
                temp_path = f.name
            
            # Mencoba menggunakan perintah print bawaan Windows
            os.startfile(temp_path, "print")
            messagebox.showinfo("Sukses", "Perintah cetak telah dikirim ke printer.\nPastikan printer Anda siap.")
        except AttributeError:
            messagebox.showwarning("Print Gagal", 
                "Fitur cetak otomatis hanya tersedia di sistem operasi Windows.\n"
                "Silakan simpan atau catat manual.")
        except Exception as e:
            messagebox.showwarning("Print Gagal", 
                f"Tidak dapat mencetak otomatis.\n"
                f"Pastikan Anda menggunakan Windows dan printer terhubung.\n"
                f"Error: {str(e)}\n\n"
                f"File struk sementara disimpan di:\n{temp_path}")

# ==============================================================================
# CLASS: POS APPLICATION
# Aplikasi Utama GUI menggunakan Tkinter
# ==============================================================================

class POSApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Kasir POS - Toko Maju Jaya")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)

        # Inisialisasi Managers
        self.product_manager = ProductManager()
        self.transaction_manager = TransactionManager()

        # Konfigurasi Style Tkinter agar terlihat modern
        self.setup_style()

        # Membuat Widget Utama
        self.create_widgets()
        
        # Update dashboard saat startup
        self.update_dashboard()

    def setup_style(self):
        """Mengatur tema dan style ttk agar terlihat profesional"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Konfigurasi warna
        style.configure("TFrame", background="#f4f6f9")
        style.configure("TLabel", background="#f4f6f9", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"), foreground="#2c3e50")
        style.configure("Title.TLabel", font=("Segoe UI", 12, "bold"), foreground="#34495e")
        
        style.configure("TButton", font=("Segoe UI", 10), padding=5)
        style.configure("Primary.TButton", background="#3498db", foreground="white")
        style.configure("Success.TButton", background="#2ecc71", foreground="white")
        style.configure("Danger.TButton", background="#e74c3c", foreground="white")
        
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=25)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#ecf0f1")

    def create_widgets(self):
        """Membuat semua elemen antarmuka pengguna"""
        # Header
        header_frame = ttk.Frame(self.root, padding=10)
        header_frame.pack(fill=tk.X)
        ttk.Label(header_frame, text="APLIKASI KASIR POINT OF SALE", style="Header.TLabel").pack(side=tk.LEFT)
        ttk.Label(header_frame, text=f"Date: {datetime.datetime.now().strftime('%d-%m-%Y')}", style="TLabel").pack(side=tk.RIGHT)

        # Notebook (Tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)

        # Tab 1: Dashboard
        self.dashboard_frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(self.dashboard_frame, text="Dashboard")
        self.build_dashboard()

        # Tab 2: Kasir (Transaksi)
        self.kasir_frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.kasir_frame, text="Kasir / Transaksi")
        self.build_kasir()

        # Tab 3: Manajemen Produk
        self.produk_frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.produk_frame, text="Manajemen Produk")
        self.build_produk()

        # Tab 4: Riwayat Transaksi
        self.riwayat_frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.riwayat_frame, text="Riwayat Transaksi")
        self.build_riwayat()

    # --------------------------------------------------------------------------
    # DASHBOARD TAB
    # --------------------------------------------------------------------------
    def build_dashboard(self):
        """Membangun dashboard dengan tampilan yang lebih modern dan menarik"""
        
        # Frame utama untuk statistik
        stats_frame = ttk.Frame(self.dashboard_frame)
        stats_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Konfigurasi grid dengan 4 kolom
        for i in range(4):
            stats_frame.columnconfigure(i, weight=1)
        
        # Data untuk setiap kartu: (judul, nilai, warna_bg, warna_text, ikon)
        cards_data = [
            ("Total Produk", str(self.product_manager.get_all_products().__len__()), 
             "#3498db", "white", "📦"),
            ("Total Stok", str(sum(p['stock'] for p in self.product_manager.get_all_products())), 
             "#2ecc71", "white", "📊"),
            ("Transaksi Hari Ini", "0", 
             "#e67e22", "white", "🛒"),
            ("Pendapatan Hari Ini", "Rp 0", 
             "#9b59b6", "white", "💰")
        ]
        
        # Simpan referensi label untuk update nanti
        self.dashboard_labels = []
        
        # Buat 4 kartu statistik
        for i, (title, value, bg_color, text_color, icon) in enumerate(cards_data):
            # Frame kartu dengan efek border
            card_frame = tk.Frame(
                stats_frame, 
                bg=bg_color,
                relief=tk.RAISED,
                bd=3
            )
            card_frame.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            
            # Frame internal untuk padding
            inner_frame = tk.Frame(card_frame, bg=bg_color)
            inner_frame.pack(padx=15, pady=20, fill=tk.BOTH, expand=True)
            
            # Ikon
            icon_label = tk.Label(
                inner_frame,
                text=icon,
                font=("Segoe UI", 36, "bold"),
                bg=bg_color,
                fg=text_color
            )
            icon_label.pack(pady=(0, 10))
            
            # Nilai
            value_label = tk.Label(
                inner_frame,
                text=value,
                font=("Segoe UI", 28, "bold"),
                bg=bg_color,
                fg=text_color
            )
            value_label.pack(pady=(0, 5))
            
            # Judul
            title_label = tk.Label(
                inner_frame,
                text=title,
                font=("Segoe UI", 11),
                bg=bg_color,
                fg=text_color,
                wraplength=150
            )
            title_label.pack()
            
            # Simpan referensi untuk update
            self.dashboard_labels.append({
                'value': value_label,
                'title': title_label
            })
        
        # Frame informasi tambahan
        info_frame = tk.Frame(self.dashboard_frame, bg="#ecf0f1")
        info_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Label informasi
        info_text = (
            "📌 Tips: Gunakan tab 'Kasir / Transaksi' untuk memulai penjualan.\n"
            "📌 Tab 'Manajemen Produk' untuk menambah/edit/hapus produk.\n"
            "📌 Semua data tersimpan otomatis dalam format JSON."
        )
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=("Segoe UI", 10),
            bg="#ecf0f1",
            fg="#34495e",
            justify=tk.LEFT,
            anchor="w"
        )
        info_label.pack(padx=15, pady=10, fill=tk.X)
        
        # Simpan referensi label untuk update
        self.lbl_transaksi_hari_ini = self.dashboard_labels[2]['value']
        self.lbl_pendapatan_hari_ini = self.dashboard_labels[3]['value']

    def update_dashboard(self):
        """Memperbarui statistik dashboard dengan data terbaru"""
        # Update Total Produk
        products = self.product_manager.get_all_products()
        total_produk = len(products)
        self.dashboard_labels[0]['value'].config(text=str(total_produk))
        
        # Update Total Stok
        total_stok = sum(p['stock'] for p in products)
        self.dashboard_labels[1]['value'].config(text=str(total_stok))
        
        # Update Transaksi dan Pendapatan Hari Ini
        today_str = datetime.datetime.now().strftime("%Y-%m-%d")
        today_tx = [t for t in self.transaction_manager.transactions if t['date'].startswith(today_str)]
        
        total_tx = len(today_tx)
        total_revenue = sum(t['grand_total'] for t in today_tx)
        
        self.dashboard_labels[2]['value'].config(text=str(total_tx))
        self.dashboard_labels[3]['value'].config(text=format_rupiah(total_revenue))

    # --------------------------------------------------------------------------
    # KASIR TAB
    # --------------------------------------------------------------------------
    def build_kasir(self):
        # Frame Kiri: Daftar Produk
        left_frame = ttk.LabelFrame(self.kasir_frame, text="Daftar Produk", padding=10)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        ttk.Label(left_frame, text="Cari Produk:").pack(anchor=tk.W)
        self.var_search = tk.StringVar()
        self.var_search.trace_add("write", self.on_search_change)
        search_entry = ttk.Entry(left_frame, textvariable=self.var_search, font=("Segoe UI", 10))
        search_entry.pack(fill=tk.X, pady=(0, 10))

        columns = ("id", "name", "price", "stock")
        self.product_tree = ttk.Treeview(left_frame, columns=columns, show="headings", selectmode="browse")
        self.product_tree.heading("id", text="ID")
        self.product_tree.heading("name", text="Nama Produk")
        self.product_tree.heading("price", text="Harga")
        self.product_tree.heading("stock", text="Stok")
        
        self.product_tree.column("id", width=0, stretch=False) # Hide ID
        self.product_tree.column("name", width=150)
        self.product_tree.column("price", width=80, anchor=tk.E)
        self.product_tree.column("stock", width=60, anchor=tk.E)
        
        self.product_tree.pack(fill=tk.BOTH, expand=True)
        self.product_tree.bind("<Double-1>", self.on_product_double_click)
        self.refresh_product_tree()

        # Frame Kanan: Keranjang & Pembayaran
        right_frame = ttk.LabelFrame(self.kasir_frame, text="Keranjang & Pembayaran", padding=10)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

        # Treeview Keranjang
        cart_cols = ("id", "name", "qty", "price", "subtotal")
        self.cart_tree = ttk.Treeview(right_frame, columns=cart_cols, show="headings", selectmode="browse")
        self.cart_tree.heading("id", text="ID")
        self.cart_tree.heading("name", text="Nama")
        self.cart_tree.heading("qty", text="Qty")
        self.cart_tree.heading("price", text="Harga")
        self.cart_tree.heading("subtotal", text="Subtotal")
        
        self.cart_tree.column("id", width=0, stretch=False)
        self.cart_tree.column("name", width=120)
        self.cart_tree.column("qty", width=40, anchor=tk.E)
        self.cart_tree.column("price", width=80, anchor=tk.E)
        self.cart_tree.column("subtotal", width=90, anchor=tk.E)
        self.cart_tree.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Tombol Keranjang
        cart_btn_frame = ttk.Frame(right_frame)
        cart_btn_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(cart_btn_frame, text="Qty:").pack(side=tk.LEFT, padx=(0, 5))
        self.var_cart_qty = tk.StringVar(value="1")
        qty_entry = ttk.Entry(cart_btn_frame, textvariable=self.var_cart_qty, width=5)
        qty_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(cart_btn_frame, text="Tambah", command=self.add_to_cart).pack(side=tk.LEFT, padx=2)
        ttk.Button(cart_btn_frame, text="Hapus Item", style="Danger.TButton", command=self.remove_from_cart).pack(side=tk.LEFT, padx=2)

        # Frame Total & Pembayaran
        payment_frame = ttk.Frame(right_frame)
        payment_frame.pack(fill=tk.X)

        self.lbl_subtotal = ttk.Label(payment_frame, text="Subtotal: Rp 0", font=("Segoe UI", 10, "bold"))
        self.lbl_subtotal.grid(row=0, column=0, sticky=tk.W, pady=2)
        
        self.lbl_diskon = ttk.Label(payment_frame, text="Diskon: Rp 0", font=("Segoe UI", 10))
        self.lbl_diskon.grid(row=1, column=0, sticky=tk.W, pady=2)
        
        self.lbl_pajak = ttk.Label(payment_frame, text="Pajak (10%): Rp 0", font=("Segoe UI", 10))
        self.lbl_pajak.grid(row=2, column=0, sticky=tk.W, pady=2)
        
        self.lbl_total = ttk.Label(payment_frame, text="TOTAL: Rp 0", font=("Segoe UI", 12, "bold"), foreground="#e74c3c")
        self.lbl_total.grid(row=3, column=0, sticky=tk.W, pady=5)

        # Input Pembayaran
        ttk.Label(payment_frame, text="Diskon (%):").grid(row=0, column=1, sticky=tk.E, padx=5)
        self.var_discount = tk.StringVar(value="0")
        self.var_discount.trace_add("write", self.calculate_totals_ui)
        ttk.Entry(payment_frame, textvariable=self.var_discount, width=8).grid(row=0, column=2, sticky=tk.W)

        ttk.Label(payment_frame, text="Uang Tunai:").grid(row=1, column=1, sticky=tk.E, padx=5)
        self.var_cash = tk.StringVar()
        self.var_cash.trace_add("write", self.calculate_totals_ui)
        ttk.Entry(payment_frame, textvariable=self.var_cash, width=10).grid(row=1, column=2, sticky=tk.W)

        self.lbl_change = ttk.Label(payment_frame, text="Kembalian: Rp 0", font=("Segoe UI", 10, "bold"), foreground="#27ae60")
        self.lbl_change.grid(row=2, column=1, columnspan=2, sticky=tk.W, pady=5)

        ttk.Button(payment_frame, text="BAYAR", style="Success.TButton", command=self.process_payment).grid(row=3, column=1, columnspan=2, sticky=tk.EW, pady=5)

    def refresh_product_tree(self, keyword=""):
        """Memperbarui tampilan treeview produk"""
        for row in self.product_tree.get_children():
            self.product_tree.delete(row)
        
        products = self.product_manager.search_products(keyword)
        for p in products:
            self.product_tree.insert("", tk.END, values=(
                p['id'], p['name'], format_rupiah(p['price']), p['stock']
            ))

    def on_search_change(self, *args):
        self.refresh_product_tree(self.var_search.get())

    def on_product_double_click(self, event):
        self.add_to_cart()

    def add_to_cart(self):
        selection = self.product_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih produk terlebih dahulu!")
            return

        item = self.product_tree.item(selection[0])['values']
        product_id = item[0]
        product_name = item[1]
        product_price = float(item[2].replace("Rp ", "").replace(".", ""))
        product_stock = int(item[3])

        try:
            qty = int(self.var_cart_qty.get())
            if qty <= 0:
                raise ValueError("Qty harus > 0")
        except ValueError:
            messagebox.showerror("Error", "Jumlah (Qty) harus berupa angka bulat positif!")
            return

        product = {"id": product_id, "name": product_name, "price": product_price, "stock": product_stock}
        
        try:
            self.transaction_manager.add_to_cart(product, qty)
            self.refresh_cart_tree()
            self.calculate_totals_ui()
            self.var_cart_qty.set("1") # Reset qty
        except ValueError as e:
            messagebox.showerror("Error Stok", str(e))

    def refresh_cart_tree(self):
        for row in self.cart_tree.get_children():
            self.cart_tree.delete(row)
        
        for item in self.transaction_manager.cart:
            self.cart_tree.insert("", tk.END, values=(
                item['id'], item['name'], item['qty'], format_rupiah(item['price']), format_rupiah(item['subtotal'])
            ))

    def remove_from_cart(self):
        selection = self.cart_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih item di keranjang yang ingin dihapus!")
            return
        
        item_id = self.cart_tree.item(selection[0])['values'][0]
        self.transaction_manager.remove_from_cart(item_id)
        self.refresh_cart_tree()
        self.calculate_totals_ui()

    def calculate_totals_ui(self, *args):
        """Menghitung dan menampilkan total secara real-time di UI"""
        try:
            discount_pct = float(self.var_discount.get() or 0)
            if discount_pct < 0 or discount_pct > 100:
                discount_pct = 0
        except ValueError:
            discount_pct = 0

        subtotal, discount, tax, grand_total = self.transaction_manager.calculate_totals(discount_pct)
        
        self.lbl_subtotal.config(text=f"Subtotal: {format_rupiah(subtotal)}")
        self.lbl_diskon.config(text=f"Diskon: {format_rupiah(discount)}")
        self.lbl_pajak.config(text=f"Pajak (10%): {format_rupiah(tax)}")
        self.lbl_total.config(text=f"TOTAL: {format_rupiah(grand_total)}")

        # Hitung kembalian
        try:
            cash = float(self.var_cash.get() or 0)
            change = cash - grand_total
            if change >= 0:
                self.lbl_change.config(text=f"Kembalian: {format_rupiah(change)}", foreground="#27ae60")
            else:
                self.lbl_change.config(text=f"Kurang: {format_rupiah(abs(change))}", foreground="#e74c3c")
        except ValueError:
            self.lbl_change.config(text="Kembalian: Rp 0")

    def process_payment(self):
        """Memproses transaksi pembayaran"""
        try:
            cash = float(self.var_cash.get())
            discount_pct = float(self.var_discount.get() or 0)
            
            transaction = self.transaction_manager.process_payment(cash, discount_pct, self.product_manager)
            
            # Tampilkan struk
            ReceiptManager.show_receipt_gui(self.root, transaction)
            
            # Reset UI
            self.var_cash.set("")
            self.var_discount.set("0")
            self.refresh_cart_tree()
            self.calculate_totals_ui()
            self.refresh_product_tree() # Update stok di tampilan
            self.update_dashboard()
            
            messagebox.showinfo("Sukses", "Transaksi berhasil disimpan!")
            
        except ValueError as e:
            messagebox.showerror("Error Pembayaran", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {e}")

    # --------------------------------------------------------------------------
    # PRODUK TAB
    # --------------------------------------------------------------------------
    def build_produk(self):
        # Treeview Produk
        tree_frame = ttk.Frame(self.produk_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        columns = ("id", "name", "price", "stock")
        self.prod_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="browse")
        self.prod_tree.heading("id", text="ID")
        self.prod_tree.heading("name", text="Nama Produk")
        self.prod_tree.heading("price", text="Harga")
        self.prod_tree.heading("stock", text="Stok")
        
        self.prod_tree.column("id", width=0, stretch=False)
        self.prod_tree.column("name", width=200)
        self.prod_tree.column("price", width=100, anchor=tk.E)
        self.prod_tree.column("stock", width=100, anchor=tk.E)
        
        self.prod_tree.pack(fill=tk.BOTH, expand=True)
        self.prod_tree.bind("<ButtonRelease-1>", self.on_prod_select)
        self.refresh_prod_tree()

        # Form Input
        form_frame = ttk.LabelFrame(self.produk_frame, text="Form Produk", padding=10)
        form_frame.pack(fill=tk.X)

        self.var_p_name = tk.StringVar()
        self.var_p_price = tk.StringVar()
        self.var_p_stock = tk.StringVar()
        self.var_p_id = tk.StringVar() # Hidden ID for editing

        ttk.Label(form_frame, text="Nama Produk:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=self.var_p_name, width=30).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Harga:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=self.var_p_price, width=15).grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form_frame, text="Stok:").grid(row=0, column=4, sticky=tk.W, padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=self.var_p_stock, width=10).grid(row=0, column=5, padx=5, pady=5)

        # Tombol Aksi
        btn_frame = ttk.Frame(self.produk_frame)
        btn_frame.pack(fill=tk.X, pady=10)

        ttk.Button(btn_frame, text="Tambah", command=self.add_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Update", command=self.update_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Hapus", style="Danger.TButton", command=self.delete_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Reset Form", command=self.reset_prod_form).pack(side=tk.LEFT, padx=5)

    def refresh_prod_tree(self):
        for row in self.prod_tree.get_children():
            self.prod_tree.delete(row)
        
        for p in self.product_manager.get_all_products():
            self.prod_tree.insert("", tk.END, values=(
                p['id'], p['name'], format_rupiah(p['price']), p['stock']
            ))

    def on_prod_select(self, event):
        selection = self.prod_tree.selection()
        if selection:
            item = self.prod_tree.item(selection[0])['values']
            self.var_p_id.set(item[0])
            self.var_p_name.set(item[1])
            # Hapus format Rp dan titik untuk editing
            price_clean = item[2].replace("Rp ", "").replace(".", "")
            self.var_p_price.set(price_clean)
            self.var_p_stock.set(item[3])

    def reset_prod_form(self):
        self.var_p_id.set("")
        self.var_p_name.set("")
        self.var_p_price.set("")
        self.var_p_stock.set("")
        self.prod_tree.selection_remove(self.prod_tree.selection())

    def add_product(self):
        try:
            name = self.var_p_name.get()
            price = float(self.var_p_price.get())
            stock = int(self.var_p_stock.get())
            
            if not name:
                raise ValueError("Nama produk tidak boleh kosong")
            if price < 0 or stock < 0:
                raise ValueError("Harga dan stok tidak boleh negatif")

            self.product_manager.add_product(name, price, stock)
            self.refresh_prod_tree()
            self.reset_prod_form()
            self.update_dashboard()
            messagebox.showinfo("Sukses", "Produk berhasil ditambahkan!")
        except ValueError as e:
            messagebox.showerror("Error Input", str(e))

    def update_product(self):
        try:
            prod_id = self.var_p_id.get()
            if not prod_id:
                messagebox.showwarning("Peringatan", "Pilih produk yang ingin diupdate!")
                return

            name = self.var_p_name.get()
            price = float(self.var_p_price.get())
            stock = int(self.var_p_stock.get())

            if not name:
                raise ValueError("Nama produk tidak boleh kosong")
            if price < 0 or stock < 0:
                raise ValueError("Harga dan stok tidak boleh negatif")

            self.product_manager.update_product(prod_id, name, price, stock)
            self.refresh_prod_tree()
            self.reset_prod_form()
            self.update_dashboard()
            messagebox.showinfo("Sukses", "Produk berhasil diupdate!")
        except ValueError as e:
            messagebox.showerror("Error Input", str(e))

    def delete_product(self):
        selection = self.prod_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih produk yang ingin dihapus!")
            return
        
        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus produk ini?"):
            prod_id = self.prod_tree.item(selection[0])['values'][0]
            self.product_manager.delete_product(prod_id)
            self.refresh_prod_tree()
            self.reset_prod_form()
            self.update_dashboard()
            messagebox.showinfo("Sukses", "Produk berhasil dihapus!")

    # --------------------------------------------------------------------------
    # RIWAYAT TAB
    # --------------------------------------------------------------------------
    def build_riwayat(self):
        tree_frame = ttk.Frame(self.riwayat_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        columns = ("id", "date", "total")
        self.history_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="browse")
        self.history_tree.heading("id", text="ID Transaksi")
        self.history_tree.heading("date", text="Tanggal & Waktu")
        self.history_tree.heading("total", text="Grand Total")
        
        self.history_tree.column("id", width=100)
        self.history_tree.column("date", width=150)
        self.history_tree.column("total", width=100, anchor=tk.E)
        
        self.history_tree.pack(fill=tk.BOTH, expand=True)
        self.refresh_history_tree()

        btn_frame = ttk.Frame(self.riwayat_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        ttk.Button(btn_frame, text="Lihat Detail Struk", command=self.view_receipt_detail).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Refresh", command=self.refresh_history_tree).pack(side=tk.LEFT, padx=5)

    def refresh_history_tree(self):
        for row in self.history_tree.get_children():
            self.history_tree.delete(row)
        
        # Tampilkan dari yang terbaru
        for t in reversed(self.transaction_manager.transactions):
            self.history_tree.insert("", tk.END, values=(
                t['id'][:8].upper(), t['date'], format_rupiah(t['grand_total'])
            ))

    def view_receipt_detail(self):
        selection = self.history_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih transaksi dari riwayat!")
            return
        
        tx_id = self.history_tree.item(selection[0])['values'][0]
        
        # Cari transaksi lengkap
        transaction = None
        for t in self.transaction_manager.transactions:
            if t['id'].startswith(tx_id):
                transaction = t
                break
        
        if transaction:
            ReceiptManager.show_receipt_gui(self.root, transaction)
        else:
            messagebox.showerror("Error", "Data transaksi tidak ditemukan!")

    # --------------------------------------------------------------------------
    # EVENT HANDLERS UMUM
    # --------------------------------------------------------------------------
    def on_tab_changed(self, event):
        """Update data saat tab berubah"""
        selected_tab = self.notebook.tab(self.notebook.select(), "text")
        if selected_tab == "Dashboard":
            self.update_dashboard()
        elif selected_tab == "Manajemen Produk":
            self.refresh_prod_tree()
        elif selected_tab == "Riwayat Transaksi":
            self.refresh_history_tree()
        elif selected_tab == "Kasir / Transaksi":
            self.refresh_product_tree()

# ==============================================================================
# MAIN EXECUTION
# ==============================================================================

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = POSApplication(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Fatal Error", f"Terjadi kesalahan fatal saat menjalankan aplikasi:\n{e}")
