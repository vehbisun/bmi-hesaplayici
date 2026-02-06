import tkinter as tk
from tkinter import messagebox

def hesapla_bmi():
    try:
        kilo = float(entry_kilo.get())
        boy_cm = float(entry_boy.get())

        boy_m = boy_cm / 100  # cm -> metre
        bmi = kilo / (boy_m ** 2)

        # Kategori belirleme
        if bmi < 18.5:
            durum = "Zayıf"
        elif 18.5 <= bmi < 25:
            durum = "Normal"
        elif 25 <= bmi < 30:
            durum = "Fazla Kilolu"
        else:
            durum = "Obez"

        sonuc_label.config(text=f"VKİ: {bmi:.2f}\nDurum: {durum}")

    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli sayısal değerler giriniz!")

# Ana pencere
root = tk.Tk()
root.title("Vücut Kitle İndeksi (BMI) Hesaplayıcı")
root.geometry("350x300")
root.resizable(False, False)

# Başlık
baslik = tk.Label(root, text="BMI Hesaplayıcı", font=("Arial", 16, "bold"))
baslik.pack(pady=10)

# Kilo
label_kilo = tk.Label(root, text="Kilo (kg):")
label_kilo.pack()
entry_kilo = tk.Entry(root)
entry_kilo.pack(pady=5)

# Boy
label_boy = tk.Label(root, text="Boy (cm):")
label_boy.pack()
entry_boy = tk.Entry(root)
entry_boy.pack(pady=5)

# Hesapla Butonu
btn_hesapla = tk.Button(root, text="Hesapla", command=hesapla_bmi, bg="#4CAF50", fg="white", width=15)
btn_hesapla.pack(pady=15)

# Sonuç
sonuc_label = tk.Label(root, text="", font=("Arial", 12))
sonuc_label.pack(pady=10)

# Programı başlat
root.mainloop()
