import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
import os
from PIL import Image, ImageTk

class StoreUrun:
    def __init__(self, ad, adet, fiyat, kategori, kod, ikon, resim):
        self.ad = ad
        self.adet = adet
        self.fiyat = fiyat
        self.kategori = kategori
        self.kod = kod
        self.ikon = ikon
        self.resim = resim 
        self.max_stok = 100

class StoreSistemi:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("BAHAT TECH | FULL ENTERPRISE ERP v8.6")
        self.pencere.geometry("1350x850") 
        self.pencere.configure(bg="#05070a")

        self.urunler_dict = {
            "Bahat Pro-X Magnetic": StoreUrun("Bahat Pro-X Magnetic", 45, 2850, "MICE", "BT-001", "🖱", "mouse2.jpg"),
            "Bahat F87 Mechanical": StoreUrun("Bahat F87 Mechanical", 12, 4200, "KEYS", "BT-002", "⌨", "keyboard.jpg"),
            "Bahat 200Hz Curved": StoreUrun("Bahat 200Hz Curved", 4, 12500, "DISP", "BT-003", "🖥", "monitor.jpg"),
            "Bahat Surround Pro": StoreUrun("Bahat Surround Pro", 30, 3100, "AUDIO", "BT-004", "🎧", "headset.jpg"),
            "Bahat RTX 5050 Plus": StoreUrun("Bahat RTX 5050 Plus", 7, 18500, "GPU", "BT-005", "📟", "gpu.jpg"),
            "Bahat RTX Case": StoreUrun("Bahat RTX Case", 5, 22000, "PC", "BT-006", "🛡", "case.jpg"),
            "Bahat Hybrid Pad": StoreUrun("Bahat Hybrid Pad", 85, 950, "ACC", "BT-007", "⬛", "pad.jpg"),
            "Bahat F1 Racing Wheel": StoreUrun("Bahat F1 Racing Wheel", 3, 15000, "SIM", "BT-008", "🏎", "wheel.jpg"),
            "Bahat Streamer Mic": StoreUrun("Bahat Streamer Mic", 15, 4500, "AUDIO", "BT-009", "🎙", "mic.jpg"),
            "Bahat Gaming Chair": StoreUrun("Bahat Gaming Chair", 10, 8500, "FURN", "BT-010", "💺", "chair.jpg"),
            "Bahat NVMe Gen5 SSD": StoreUrun("Bahat NVMe Gen5 SSD", 40, 3200, "STORAGE", "BT-011", "💾", "ssd.jpg"),
            "Bahat Liquid Cooler": StoreUrun("Bahat Liquid Cooler", 20, 5600, "COOL", "BT-012", "❄", "cooler.jpg")
        }
        
        self.toplam_kasa = 0
        self.secili_urun = None
        self.arayuz_yukle()

    def arayuz_yukle(self):
        # ÜST PANEL
        self.top_bar = tk.Frame(self.pencere, bg="#0d1117", height=80)
        self.top_bar.pack(side="top", fill="x")
        tk.Label(self.top_bar, text="BAHAT TECH", font=("Verdana", 28, "bold"), fg="#00f2ff", bg="#0d1117").pack(side="left", padx=30)
        self.kasa_lbl = tk.Label(self.top_bar, text="KASA: 0.00 TL", font=("Consolas", 15, "bold"), fg="#00ff00", bg="#0d1117")
        self.kasa_lbl.pack(side="right", padx=30)

        # ANA GÖVDE
        self.main_container = tk.Frame(self.pencere, bg="#05070a")
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # SOL PANEL
        self.left_panel = tk.Frame(self.main_container, bg="#0d1117", width=300)
        self.left_panel.pack(side="left", fill="y", padx=(0, 15))
        
        tk.Label(self.left_panel, text="ÜRÜN KATALOĞU", font=("Verdana", 9, "bold"), bg="#0d1117", fg="#586069").pack(pady=10)
        self.listbox = tk.Listbox(self.left_panel, font=("Verdana", 10), bg="#0d1117", fg="#c9d1d9", borderwidth=0, highlightthickness=0, selectbackground="#00f2ff", selectforeground="#05070a")
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)
        self.listbox.bind('<<ListboxSelect>>', self.urun_yukle)

        # SAĞ PANEL
        self.right_panel = tk.Frame(self.main_container, bg="#05070a")
        self.right_panel.pack(side="right", fill="both", expand=True)

        # ÜRÜN KARTI
        self.card = tk.Frame(self.right_panel, bg="#161b22", padx=25, pady=25)
        self.card.pack(fill="x", pady=(0, 15))

        # GÖRSEL ALANI
        self.img_label = tk.Label(self.card, bg="#0d1117", width=400, height=300)
        self.img_label.pack(side="left", padx=(0, 25))
        
        # AÇILIŞ RESMİ (GÜNCELLENEN KISIM)
        self.acilis_resmi_yukle()

        self.info_f = tk.Frame(self.card, bg="#161b22")
        self.info_f.pack(side="left", fill="both", expand=True)

        self.lbl_name = tk.Label(self.info_f, text="BAHAT TECH'E HOŞ GELDİNİZ", font=("Verdana", 18, "bold"), bg="#161b22", fg="white")
        self.lbl_name.pack(anchor="w")

        self.progress = ttk.Progressbar(self.info_f, orient="horizontal", mode="determinate")
        self.progress.pack(fill="x", pady=20)

        self.lbl_details = tk.Label(self.info_f, text="Lütfen listeden bir ürün seçiniz.", font=("Consolas", 12), bg="#161b22", fg="#8b949e", justify="left")
        self.lbl_details.pack(anchor="w")

        # İŞLEM BUTONLARI
        self.act_frame = tk.Frame(self.right_panel, bg="#161b22", padx=20, pady=20)
        self.act_frame.pack(fill="x")
        
        tk.Label(self.act_frame, text="MİKTAR:", font=("Verdana", 10, "bold"), bg="#161b22", fg="#00f2ff").pack(side="left", padx=5)
        self.entry_qty = tk.Entry(self.act_frame, font=("Verdana", 14), bg="#0d1117", fg="white", width=8, borderwidth=0, insertbackground="white")
        self.entry_qty.pack(side="left", padx=10)

        tk.Button(self.act_frame, text="SATIŞI ONAYLA", bg="#00f2ff", fg="#05070a", font=("Verdana", 9, "bold"), relief="flat", padx=20, pady=10, command=self.satis_yap).pack(side="left", padx=10)
        tk.Button(self.act_frame, text="STOK TAKVİYE", bg="#30363d", fg="white", font=("Verdana", 9), relief="flat", padx=15, pady=10, command=self.stok_ekle).pack(side="left")

        # SİSTEM TERMİNALİ
        self.log_container = tk.Frame(self.right_panel, bg="#0d1117", padx=15, pady=15)
        self.log_container.pack(fill="both", expand=True, pady=10)
        self.log_view = tk.Text(self.log_container, bg="#0d1117", fg="#00ff00", font=("Consolas", 10), borderwidth=0, state="disabled")
        self.log_view.pack(fill="both", expand=True)

        self.liste_tazele()

    def acilis_resmi_yukle(self):
        dizin = os.path.dirname(os.path.abspath(__file__))
        yol = os.path.join(dizin, "magaza.jpg") # magaza.jpg olarak güncellendi
        if os.path.exists(yol):
            try:
                img = Image.open(yol).convert("RGB")
                img = img.resize((400, 300), Image.Resampling.LANCZOS)
                self.photo_def = ImageTk.PhotoImage(img)
                self.img_label.config(image=self.photo_def, text="")
            except:
                self.img_label.config(text="MAĞAZA GÖRSELİ", fg="#3e4656")
        else:
            self.img_label.config(text="VARSAYILAN GÖRSEL\n(magaza.jpg bulunamadı)", fg="#3e4656")

    def liste_tazele(self):
        for ad in self.urunler_dict.keys():
            self.listbox.insert(tk.END, ad)

    def urun_yukle(self, event):
        selection = self.listbox.curselection()
        if selection:
            key = self.listbox.get(selection)
            self.secili_urun = self.urunler_dict[key]
            self.ekran_guncelle()
            self.resim_yukle()

    def resim_yukle(self):
        dizin = os.path.dirname(os.path.abspath(__file__))
        yol = os.path.join(dizin, self.secili_urun.resim)
        if os.path.exists(yol):
            try:
                img = Image.open(yol).convert("RGB")
                img = img.resize((400, 300), Image.Resampling.LANCZOS)
                self.photo = ImageTk.PhotoImage(img)
                self.img_label.config(image=self.photo, text="")
            except:
                self.img_label.config(image="", text="FORMAT HATASI")
        else:
            self.img_label.config(image="", text="GÖRSEL BULUNAMADI")

    def ekran_guncelle(self):
        self.lbl_name.config(text=self.secili_urun.ad.upper())
        detaylar = f"MODEL KODU: {self.secili_urun.kod}\nBİRİM FİYAT: {self.secili_urun.fiyat} TL\nSTOK DURUMU: {self.secili_urun.adet} Adet"
        self.lbl_details.config(text=detaylar)
        
        perc = (self.secili_urun.adet / self.secili_urun.max_stok) * 100
        self.progress['value'] = perc
        self.kasa_lbl.config(text=f"KASA: {round(self.toplam_kasa, 2)} TL")

    def satis_yap(self):
        if not self.secili_urun: return
        try:
            adet = int(self.entry_qty.get())
            if 0 < adet <= self.secili_urun.adet:
                net = (adet * self.secili_urun.fiyat) * 1.20
                self.secili_urun.adet -= adet
                self.toplam_kasa += net
                self.terminal_log(f">> SATIŞ ONAYLANDI: {adet}x {self.secili_urun.ad}")
                self.ekran_guncelle()
                self.entry_qty.delete(0, tk.END)
            else:
                messagebox.showwarning("ENVANTER", "Stok yetersiz!")
        except:
            messagebox.showerror("HATA", "Miktar girin!")

    def stok_ekle(self):
        if self.secili_urun:
            self.secili_urun.adet += 10
            if self.secili_urun.adet > 100: self.secili_urun.adet = 100
            self.terminal_log(f">> STOK GİRİŞİ: {self.secili_urun.ad}")
            self.ekran_guncelle()

    def terminal_log(self, msg):
        self.log_view.config(state="normal")
        zaman = datetime.now().strftime("%H:%M:%S")
        self.log_view.insert(tk.END, f"[{zaman}] {msg}\n")
        self.log_view.see(tk.END)
        self.log_view.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = StoreSistemi(root)
    root.mainloop()