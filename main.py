import random
import tkinter as tk
from tkinter import ttk, messagebox
from statistics import mean
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

POCET = 75
hodnoty = []

def generuj():
    global hodnoty
    hodnoty = [round(random.uniform(20, 100), 1) for _ in range(POCET)]
    aktualizuj()

def aktualizuj():
    try:
        k = float(vstup.get().replace(',', '.'))
        if not -100 <= k <= 100:
            raise ValueError
    except ValueError:
        messagebox.showerror('Chyba', 'Zadajte koeficient od -100 do 100.')
        return
    if not hodnoty:
        messagebox.showinfo('Informácia', 'Najprv vygenerujte hodnoty.')
        return
    vypocitane = [round(t * k + 5, 2) for t in hodnoty]
    zoradene = sorted(hodnoty)
    statistika.set(f'Počet: {len(hodnoty)}   Minimum: {min(hodnoty):.1f} °C   Maximum: {max(hodnoty):.1f} °C   Priemer: {mean(hodnoty):.1f} °C')
    prehlad.delete('1.0', tk.END)
    prehlad.insert(tk.END, 'Pôvodné hodnoty (°C):\n' + ', '.join(map(str, hodnoty)) + '\n\nZoradené hodnoty (°C):\n' + ', '.join(map(str, zoradene)))
    ax.clear()
    x = range(1, len(hodnoty) + 1)
    ax.plot(x, hodnoty, label='Pôvodná teplota', linewidth=1.6)
    ax.plot(x, vypocitane, label='Vypočítaná teplota', linewidth=1.6)
    ax.set(xlabel='Číslo merania', ylabel='Teplota (°C)', title=f'Porovnanie 75 meraní: Tnová = T × {k:g} + 5')
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    platno.draw()

def vypocitaj_jednu():
    try:
        t = float(jedna.get().replace(',', '.'))
        k = float(vstup.get().replace(',', '.'))
        if not -100 <= k <= 100 or not -10000 <= t <= 10000:
            raise ValueError
    except ValueError:
        messagebox.showerror('Chyba', 'Zadajte platné čísla a koeficient od -100 do 100.')
        return
    jediny_vysledok.set(f'Výsledok: {t * k + 5:.2f} °C')

root = tk.Tk()
root.title('Monitorovanie teploty vo výrobnom procese')
root.geometry('1050x790')
root.minsize(750, 650)
ram = ttk.Frame(root, padding=16)
ram.pack(fill='both', expand=True)
ttk.Label(ram, text='Monitorovanie teploty vo výrobnom procese', font=('Arial', 17, 'bold')).pack(anchor='w')
ttk.Label(ram, text='75 náhodných meraní od 20 do 100 °C | vzorec: Tnová = T × k + 5').pack(anchor='w', pady=(3, 12))
riadok = ttk.Frame(ram)
riadok.pack(fill='x', pady=5)
ttk.Label(riadok, text='Koeficient k:').pack(side='left')
vstup = ttk.Entry(riadok, width=10)
vstup.insert(0, '1.1')
vstup.pack(side='left', padx=7)
ttk.Button(riadok, text='Generovať 75 hodnôt', command=generuj).pack(side='left', padx=6)
ttk.Button(riadok, text='Vypočítať a vykresliť', command=aktualizuj).pack(side='left', padx=6)
statistika = tk.StringVar(value='Kliknite na Generovať 75 hodnôt.')
ttk.Label(ram, textvariable=statistika, font=('Arial', 11, 'bold')).pack(anchor='w', pady=8)
fig = Figure(figsize=(9, 4), dpi=100)
ax = fig.add_subplot(111)
platno = FigureCanvasTkAgg(fig, master=ram)
platno.get_tk_widget().pack(fill='both', expand=True)
ttk.Label(ram, text='Operácie: minimum, maximum, aritmetický priemer a zoradenie').pack(anchor='w', pady=(10, 3))
prehlad = tk.Text(ram, height=6, wrap='word', font=('Consolas', 9))
prehlad.pack(fill='x')
dolny = ttk.Frame(ram)
dolny.pack(fill='x', pady=12)
ttk.Label(dolny, text='Výpočet pre ľubovoľnú teplotu:').pack(side='left')
jedna = ttk.Entry(dolny, width=10)
jedna.insert(0, '50')
jedna.pack(side='left', padx=6)
ttk.Button(dolny, text='Vypočítať', command=vypocitaj_jednu).pack(side='left')
jediny_vysledok = tk.StringVar(value='')
ttk.Label(dolny, textvariable=jediny_vysledok).pack(side='left', padx=14)
generuj()
root.mainloop()
