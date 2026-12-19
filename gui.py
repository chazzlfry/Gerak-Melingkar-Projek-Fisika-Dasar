import math
import tkinter as tk

DT = 0.03        # selang waktu tiap frame (detik)
SKALA = 18       # 1 meter = 18 piksel
PUSAT = 200      # titik pusat lingkaran di kanvas

sudut = 0.0      # sudut benda saat ini (radian)
jalan = True     # True = animasi berjalan


def hitung_gmb(r, T, m):
    w = 2 * math.pi / T
    v = w * r
    a = v ** 2 / r
    F = m * a
    return w, v, a, F


def gambar():
    kanvas.delete("all")
    r = skala_r.get()
    T = skala_T.get()
    m = skala_m.get()
    w, v, a, F = hitung_gmb(r, T, m)

    # lintasan dan pusat
    rp = r * SKALA
    kanvas.create_oval(PUSAT - rp, PUSAT - rp, PUSAT + rp, PUSAT + rp,
                       outline="gray", dash=(4, 4))
    kanvas.create_oval(PUSAT - 3, PUSAT - 3, PUSAT + 3, PUSAT + 3, fill="black")

    # posisi benda (sumbu y kanvas terbalik, jadi dikurangi)
    x = PUSAT + rp * math.cos(sudut)
    y = PUSAT - rp * math.sin(sudut)
    kanvas.create_oval(x - 8, y - 8, x + 8, y + 8, fill="blue")

    # panah kecepatan (hijau, menyinggung lintasan)
    kanvas.create_line(x, y, x - 50 * math.sin(sudut), y - 50 * math.cos(sudut),
                       arrow=tk.LAST, fill="green", width=3)
    # panah percepatan sentripetal (merah, menuju pusat)
    kanvas.create_line(x, y, x - 50 * math.cos(sudut), y + 50 * math.sin(sudut),
                       arrow=tk.LAST, fill="red", width=3)

    teks = ("Kecepatan sudut : " + str(round(w, 2)) + " rad/s\n"
            "Kecepatan linear: " + str(round(v, 2)) + " m/s\n"
            "Percepatan sentripetal: " + str(round(a, 2)) + " m/s2\n"
            "Gaya sentripetal: " + str(round(F, 2)) + " N")
    kanvas.create_text(10, 10, anchor="nw", text=teks)


def animasi():
    global sudut
    if jalan:
        w = 2 * math.pi / skala_T.get()
        sudut = sudut + w * DT
    gambar()
    jendela.after(30, animasi)


def jeda():
    global jalan
    jalan = not jalan
    if jalan:
        tombol_jeda.config(text="Jeda")
    else:
        tombol_jeda.config(text="Lanjut")


def reset():
    global sudut
    sudut = 0.0


jendela = tk.Tk()
jendela.title("Simulasi Gerak Melingkar Beraturan")

kanvas = tk.Canvas(jendela, width=400, height=400, bg="white")
kanvas.pack()

skala_r = tk.Scale(jendela, from_=1, to=10, resolution=0.5, orient="horizontal",
                   label="Jari-jari (m)", length=350)
skala_r.set(5)
skala_r.pack()

skala_T = tk.Scale(jendela, from_=1, to=10, resolution=0.5, orient="horizontal",
                   label="Periode (s)", length=350)
skala_T.set(4)
skala_T.pack()

skala_m = tk.Scale(jendela, from_=1, to=10, resolution=0.5, orient="horizontal",
                   label="Massa (kg)", length=350)
skala_m.set(1)
skala_m.pack()

tombol_jeda = tk.Button(jendela, text="Jeda", command=jeda, width=10)
tombol_jeda.pack(side="left", padx=40, pady=10)
tombol_reset = tk.Button(jendela, text="Reset", command=reset, width=10)
tombol_reset.pack(side="right", padx=40, pady=10)

animasi()
jendela.mainloop()
