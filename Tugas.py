import tkinter as tk
from tkinter import messagebox

def hitung_kecepatan():
    try:
        nama = entry_nama.get().strip()
        jarak = float(entry_jarak.get())
        waktu = float(entry_waktu.get())

        if not nama:
            messagebox.showwarning("Peringatan", "Nama tidak boleh kosong.")
            return

        if waktu == 0:
            messagebox.showerror("Error", "Waktu tidak boleh 0!")
            return

        kecepatan = jarak / waktu

        if kecepatan < 20:
            kategori = "Sangat Lambat"
            warna = "#f94144"
        elif kecepatan <= 40:
            kategori = "Lambat"
            warna = "#f8961e"
        elif kecepatan <= 60:
            kategori = "Normal"
            warna = "#43aa8b"
        else:
            kategori = "Cepat"
            warna = "#577590"

        label_hasil.config(
            text=f"{nama}, kecepatanmu {kecepatan:.2f} km/jam",
            fg=warna
        )
        label_kategori.config(text=f"Kategori: {kategori}", fg=warna)

    except ValueError:
        messagebox.showerror("Error", "Jarak dan waktu harus berupa angka!")

def reset():
    entry_nama.delete(0, tk.END)
    entry_jarak.delete(0, tk.END)
    entry_waktu.delete(0, tk.END)
    label_hasil.config(text="")
    label_kategori.config(text="")

root = tk.Tk()
root.title("Speed Calculator")
root.geometry("480x360")
root.resizable(False, False)

BG = "#222831"
CARD = "#31363F"
ACCENT = "#76ABAE"
TEXT = "#EEEEEE"

root.configure(bg=BG)

frame = tk.Frame(root, bg=CARD, bd=0, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center", width=440, height=320)

label_title = tk.Label(
    frame,
    text="Speed Calculator",
    bg=CARD,
    fg=ACCENT,
    font=("Segoe UI", 18, "bold")
)
label_title.pack(pady=(15, 0))

label_sub = tk.Label(
    frame,
    text="Hitung kecepatan dan lihat kategorinya",
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI", 9)
)
label_sub.pack(pady=(0, 10))

form = tk.Frame(frame, bg=CARD)
form.pack(pady=5)

tk.Label(form, text="Nama", bg=CARD, fg=TEXT, font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", pady=3)
entry_nama = tk.Entry(form, width=25, font=("Segoe UI", 10))
entry_nama.grid(row=0, column=1, pady=3, padx=8)

tk.Label(form, text="Jarak tempuh (km)", bg=CARD, fg=TEXT, font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", pady=3)
entry_jarak = tk.Entry(form, width=25, font=("Segoe UI", 10))
entry_jarak.grid(row=1, column=1, pady=3, padx=8)

tk.Label(form, text="Waktu tempuh (jam)", bg=CARD, fg=TEXT, font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w", pady=3)
entry_waktu = tk.Entry(form, width=25, font=("Segoe UI", 10))
entry_waktu.grid(row=2, column=1, pady=3, padx=8)

button_frame = tk.Frame(frame, bg=CARD)
button_frame.pack(pady=10)

btn_hitung = tk.Button(
    button_frame,
    text="Hitung",
    command=hitung_kecepatan,
    bg=ACCENT,
    fg=BG,
    activebackground="#9ad5d8",
    activeforeground=BG,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    width=10
)
btn_hitung.grid(row=0, column=0, padx=5)

btn_reset = tk.Button(
    button_frame,
    text="Reset",
    command=reset,
    bg="#444b5a",
    fg=TEXT,
    activebackground="#555e70",
    activeforeground=TEXT,
    font=("Segoe UI", 10),
    relief="flat",
    width=10
)
btn_reset.grid(row=0, column=1, padx=5)

label_hasil = tk.Label(
    frame,
    text="",
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI", 11, "bold")
)
label_hasil.pack(pady=(5, 0))

label_kategori = tk.Label(
    frame,
    text="",
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI", 10)
)
label_kategori.pack()

root.mainloop()