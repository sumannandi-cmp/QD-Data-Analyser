
import numpy as np
import os
from tkinter import filedialog

class DataLoader:
    @classmethod
    def import_data(cls, app):
        file = filedialog.askopenfile(
            mode='r',
            filetypes=[('Text File', '*.dat'), ('Text File', '*.txt'), ('All files', '*.*')]
        )
        if not file:
            return

        app.filepath = os.path.abspath(file.name)
        from tkinter import Toplevel, Label, Entry, Button, StringVar, ttk

        window = Toplevel(app)
        window.geometry('500x200')
        window.attributes('-topmost', 'true')

        Label(window, text='Data Source').grid(row=0, column=0, padx=20, pady=5)
        app.n1 = StringVar()
        source = ttk.Combobox(window, textvariable=app.n1)
        source['values'] = ('PPMS Ch1', 'PPMS Ch2', 'VSM', 'SQUID', 'SQUID VSM', '3 Column(T,B,R/M)')
        source.grid(column=1, row=0)

        Label(window, text='Skip').grid(row=1, column=0, padx=20, pady=10)
        Label(window, text='T').grid(row=1, column=1, padx=20, pady=10)
        Label(window, text='B').grid(row=1, column=2, padx=20, pady=10)
        Label(window, text='Data').grid(row=1, column=3, padx=60, pady=10)

        app.n2 = StringVar(); Entry(window, textvariable=app.n2, width=10).grid(row=2, column=0)
        app.n3 = StringVar(); Entry(window, textvariable=app.n3, width=10).grid(row=2, column=1)
        app.n4 = StringVar(); Entry(window, textvariable=app.n4, width=10).grid(row=2, column=2)
        app.n5 = StringVar(); Entry(window, textvariable=app.n5, width=10).grid(row=2, column=3)

        preset_values = {
            'PPMS Ch1': (26, 3, 4, 12),
            'PPMS Ch2': (26, 3, 4, 13),
            'VSM': (23, 2, 3, 4),
            'SQUID': (25, 2, 3, 6),
            'SQUID VSM': (37, 2, 3, 37),
            '3 Column(T,B,R/M)': (0, 0, 1, 2)
        }

        def update_entries(event):
            selection = app.n1.get()
            if selection in preset_values:
                s, t, b, d = preset_values[selection]
                app.n2.set(s); app.n3.set(t); app.n4.set(b); app.n5.set(d)
        source.bind("<<ComboboxSelected>>", update_entries)
        Button(window, text='ok', command=lambda: cls.add_file(app, window)).grid(row=3, column=1, pady=20)

    @classmethod
    def add_file(cls, app, window=None):
        for item in app.tv1.get_children():
            app.tv1.delete(item)
        if app.n1.get() != '3 Column(T,B,R/M)':
            data = np.genfromtxt(app.filepath, skip_header=int(app.n2.get()), dtype=float, delimiter=',')
        else:
            data = np.genfromtxt(app.filepath, skip_header=int(app.n2.get()), dtype=float, delimiter='\t')
        for row in data[np.isfinite(data[:, int(app.n5.get())])]:
            app.tv1.insert("", "end", values=(row[int(app.n3.get())], row[int(app.n4.get())], row[int(app.n5.get())]))

