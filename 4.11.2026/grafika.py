"""Graficke rozhranie pre hru Lovci pokladov. Ziaci tento subor nemenia."""
import queue
import re
import runpy
import threading
import tkinter as tk
from pathlib import Path

POZADIE = '#0f1a2e'
KARTA = '#1a2942'
OKRAJ = '#2c3e5e'
BIELA = '#eef2f8'
SIVA = '#8d9bb5'
ZLTA = '#f5c542'

PREDMETY = {
    'zlato': ('🥇', '#f5c542'),
    'diamant': ('💎', '#5fb4ff'),
    'minca': ('🪙', '#f0d36b'),
    'pasca': ('💥', '#ff6b6b'),
    'prazdna': ('📦', '#8d9bb5'),
}


class Aplikacia:
    def __init__(self):
        self.okno = tk.Tk()
        self.okno.title('Lovci pokladov')
        self.okno.geometry('680x720')
        self.okno.minsize(540, 620)
        self.okno.configure(bg=POZADIE)
        self.spravy = queue.Queue()
        self.odpovede = queue.Queue()
        self.pracuje = False
        self.caka = False
        self.generacia = 0
        self.otvorene = []
        self.posledna_farba = ZLTA

        tk.Label(self.okno, text='LOVCI POKLADOV', bg=POZADIE, fg=ZLTA,
                 font=('Arial', 24, 'bold')).pack(pady=(20, 2))
        tk.Label(self.okno, text='Otváraj truhlice, zbieraj body a vyhni sa pasciam.',
                 bg=POZADIE, fg=SIVA, font=('Arial', 11)).pack()

        karta = tk.Frame(self.okno, bg=KARTA, highlightthickness=1,
                         highlightbackground=OKRAJ)
        karta.pack(fill='x', padx=25, pady=(14, 10))
        self.symbol = tk.Label(karta, text='🎁', bg=KARTA, fg=BIELA, font=('Arial', 60))
        self.symbol.pack(pady=(10, 0))
        self.nazov = tk.Label(karta, text='Pripravený na lov?', bg=KARTA, fg=SIVA,
                              font=('Arial', 12))
        self.nazov.pack()
        self.bodky = tk.Canvas(karta, width=250, height=24, bg=KARTA, highlightthickness=0)
        self.bodky.pack(pady=(6, 12))
        self.kresli_bodky()

        panel = tk.Frame(self.okno, bg=POZADIE)
        panel.pack(fill='x', padx=25)
        self.skore = tk.Label(panel, text='Skóre: 0', bg=KARTA, fg=BIELA,
                              font=('Arial', 15, 'bold'), pady=9)
        self.skore.pack(side='left', fill='x', expand=True, padx=(0, 6))
        self.kolo = tk.Label(panel, text='Truhlice: 0/5', bg=KARTA, fg=BIELA,
                             font=('Arial', 15, 'bold'), pady=9)
        self.kolo.pack(side='left', fill='x', expand=True, padx=(6, 0))

        ovladanie = tk.Frame(self.okno, bg=POZADIE)
        ovladanie.pack(pady=12)
        self.ano = self.tlacidlo(ovladanie, 'OTVORIŤ TRUHLICU', lambda: self.odpoved('ano'),
                                 ZLTA, '#17263c')
        self.nie = self.tlacidlo(ovladanie, 'SKONČIŤ HRU', lambda: self.odpoved('nie'),
                                 '#dbe2ed', '#17263c')
        self.nova = self.tlacidlo(ovladanie, 'NOVÁ HRA', self.start, '#3d7bd9', 'white')

        tk.Label(self.okno, text='PRIEBEH HRY', fg=ZLTA, bg=POZADIE,
                 font=('Arial', 10, 'bold')).pack(anchor='w', padx=26, pady=(6, 3))
        ram = tk.Frame(self.okno, bg=KARTA, highlightthickness=1, highlightbackground=OKRAJ)
        ram.pack(fill='both', expand=True, padx=25, pady=(0, 20))
        posuvnik = tk.Scrollbar(ram)
        posuvnik.pack(side='right', fill='y')
        self.log = tk.Text(ram, height=10, wrap='word', font=('Consolas', 11),
                           bg=KARTA, fg=BIELA, relief='flat', padx=10, pady=8,
                           state='disabled', yscrollcommand=posuvnik.set)
        self.log.pack(side='left', fill='both', expand=True)
        posuvnik.config(command=self.log.yview)

        self.log.tag_config('hrac', foreground='#b69cff')
        self.log.tag_config('nadpis', foreground=ZLTA)
        self.log.tag_config('slaby', foreground=SIVA)
        self.log.tag_config('chyba', foreground='#ff6b6b')
        for meno, (_, farba) in PREDMETY.items():
            self.log.tag_config(meno, foreground=farba)

        self.okno.bind('<Return>', lambda e: self.odpoved('ano'))
        self.okno.bind('<Escape>', lambda e: self.odpoved('nie'))
        self.okno.after(70, self.spracuj_spravy)
        self.start()
        self.okno.mainloop()

    def tlacidlo(self, rodic, text, prikaz, bg, fg):
        t = tk.Button(rodic, text=text, command=prikaz, bg=bg, fg=fg,
                      activebackground=bg, activeforeground=fg,
                      font=('Arial', 12, 'bold'), relief='flat', bd=0,
                      padx=14, pady=9, cursor='hand2', state='disabled',
                      disabledforeground='#6b7a96')
        t.pack(side='left', padx=6)
        return t

    def kresli_bodky(self):
        self.bodky.delete('all')
        for i in range(5):
            x = 25 + i * 50
            if i < len(self.otvorene):
                self.bodky.create_oval(x - 9, 3, x + 9, 21, fill=self.otvorene[i], outline='')
            else:
                self.bodky.create_oval(x - 9, 3, x + 9, 21, fill=KARTA, outline=OKRAJ)

    def zapis(self, sprava):
        self.spravy.put(('text', sprava))

    def program_print(self, *args, sep=' ', end='\n', **kwargs):
        self.zapis(sep.join(str(a) for a in args) + end)

    def program_input(self, prompt=''):
        self.zapis(str(prompt))
        self.spravy.put(('otazka', None))
        return self.odpovede.get()

    def vykonaj(self, generacia):
        try:
            cesta = Path(__file__).with_name('lovci_pokladov.py')
            runpy.run_path(str(cesta), init_globals={
                'print': self.program_print,
                'input': self.program_input,
            })
        except Exception as chyba:
            self.zapis('\nCHYBA V PROGRAME: ' + type(chyba).__name__ + ': ' + str(chyba) + '\n')
        finally:
            self.spravy.put(('hotovo', generacia))

    def start(self):
        if self.pracuje:
            return
        self.pracuje = True
        self.caka = False
        self.generacia += 1
        self.odpovede = queue.Queue()
        self.otvorene = []
        self.posledna_farba = ZLTA
        self.ano.config(state='disabled')
        self.nie.config(state='disabled')
        self.nova.config(state='disabled')
        self.skore.config(text='Skóre: 0', fg=BIELA)
        self.kolo.config(text='Truhlice: 0/5')
        self.symbol.config(text='🎁')
        self.nazov.config(text='Pripravený na lov?', fg=SIVA)
        self.kresli_bodky()
        self.log.config(state='normal')
        self.log.delete('1.0', 'end')
        self.log.config(state='disabled')
        threading.Thread(target=self.vykonaj, args=(self.generacia,), daemon=True).start()

    def odpoved(self, hodnota):
        if not self.caka:
            return
        self.caka = False
        self.ano.config(state='disabled')
        self.nie.config(state='disabled')
        self.odpovede.put(hodnota)
        self.pridaj_text('> ' + hodnota + '\n')

    def tag(self, riadok):
        r = riadok.strip()
        if r.startswith('>'):
            return 'hrac'
        if r.startswith('Nasiel si:'):
            slova = r.split()
            if len(slova) > 2 and slova[2].lower() in PREDMETY:
                return slova[2].lower()
        if r.startswith('===') or r.startswith('CHYBA'):
            return 'chyba' if r.startswith('CHYBA') else 'nadpis'
        if r.startswith('---') or r.startswith('Otvorene truhlice'):
            return 'slaby'
        return None

    def pridaj_text(self, sprava):
        self.log.config(state='normal')
        for riadok in sprava.splitlines(keepends=True):
            self.log.insert('end', riadok, self.tag(riadok))
        self.log.see('end')
        self.log.config(state='disabled')

        zhoda = re.search(r'Aktualne skore:\s*(-?\d+)', sprava)
        if zhoda:
            self.skore.config(text='Skóre: ' + zhoda.group(1))
        zhoda = re.search(r'Otvorene truhlice:\s*(\d+)\s*/\s*5', sprava)
        if zhoda:
            self.kolo.config(text='Truhlice: ' + zhoda.group(1) + '/5')
            pocet = int(zhoda.group(1))
            while len(self.otvorene) < pocet:
                self.otvorene.append(self.posledna_farba)
            self.kresli_bodky()
        zhoda = re.search(r'Nasiel si:\s*(\S+)', sprava)
        if zhoda:
            predmet = zhoda.group(1).lower()
            emoji, farba = PREDMETY.get(predmet, ('🎁', BIELA))
            self.posledna_farba = farba
            self.symbol.config(text=emoji)
            self.nazov.config(text=predmet.capitalize(), fg=farba)
        if 'KONIEC HRY' in sprava:
            self.symbol.config(text='🏆')
            self.nazov.config(text='Hra skončila', fg=ZLTA)

    def spracuj_spravy(self):
        try:
            while True:
                typ, hodnota = self.spravy.get_nowait()
                if typ == 'text':
                    self.pridaj_text(hodnota)
                elif typ == 'otazka':
                    self.caka = True
                    self.ano.config(state='normal')
                    self.nie.config(state='normal')
                elif typ == 'hotovo' and hodnota == self.generacia:
                    self.pracuje = False
                    self.caka = False
                    self.ano.config(state='disabled')
                    self.nie.config(state='disabled')
                    self.nova.config(state='normal')
        except queue.Empty:
            pass
        self.okno.after(70, self.spracuj_spravy)


if __name__ == '__main__':
    Aplikacia()
