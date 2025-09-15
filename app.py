from tkinter import *
import tkinter as tk
from tkinter import ttk, filedialog
from loader import DataLoader
from separator import DataSplitter
from plotting import Plotter
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tkinter import Toplevel, Entry, Button, StringVar


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.geometry('1200x800')
        self.title('Data Analyser')
        main_menu = tk.Menu(self)

        # File menu
        file = tk.Menu(main_menu, tearoff=False)
        main_menu.add_cascade(label='File', menu=file)
        file.add_command(label='Import', command=lambda: DataLoader.import_data(self))
        file.add_command(label='Save', command=self.save)

        # Edit menu
        edit = tk.Menu(main_menu, tearoff=False)
        main_menu.add_cascade(label='Edit', menu=edit)
        edit.add_command(label='T Tolerance', command=lambda: self.edit_params("T"))
        edit.add_command(label='B Tolerance', command=lambda: self.edit_params("B"))
        edit.add_command(label='Interpolation Points', command=lambda: self.edit_params("I"))
        edit.add_command(label='Fontsize', compound=tk.LEFT, command=self.edit_fs)
        self.config(menu=main_menu)

        # Frame 1: Raw Data
        self.frame1 = tk.LabelFrame(self, text='Data')
        self.frame1.place(height=500, width=500)
        columns = ('first_name', 'last_name', 'email')
        self.tv1 = ttk.Treeview(self.frame1, columns=columns, show='headings')
        self.tv1.heading('first_name', text='Temperature')
        self.tv1.heading('last_name', text='Magnetic Field')
        self.tv1.heading('email', text='Data')
        self.tv1.place(relheight=0.9, relwidth=1)
        self.tv1.column('first_name', width=20)
        self.tv1.column('last_name', width=20)
        self.tv1.column('email', width=50)
        treescrolly = tk.Scrollbar(self.frame1, orient="vertical", command=self.tv1.yview)
        self.tv1.configure(yscrollcommand=treescrolly.set)
        treescrolly.pack(side="right", fill="y")
        ttk.Button(self.frame1, text="Update", command=lambda: DataSplitter.temp(self)).place(relx=0.6, rely=0.95, anchor=CENTER)
        ttk.Button(self.frame1, text="Delete", command=self.delete).place(relx=0.4, rely=0.95, anchor=CENTER)

        # Frame 2: Fields
        self.frame2 = tk.LabelFrame(self, text='Fields')
        self.frame2.place(height=250, width=400, x=650)
        self.tv2 = ttk.Treeview(self.frame2, columns=columns, show='headings')
        self.tv2.heading('first_name', text='Fields')
        self.tv2.heading('last_name', text='T_Start')
        self.tv2.heading('email', text='T_End')
        self.tv2.place(relheight=0.9, relwidth=1)
        self.tv2.column('first_name', width=50)
        self.tv2.column('last_name', width=50)
        self.tv2.column('email', width=50)
        ttk.Button(self.frame2, text="Plot", command=lambda: Plotter.plot_data(self.tv2, self.output1)).place(relx=0.4, rely=0.95, anchor=CENTER)
        ttk.Button(self.frame2, text="Export", command=lambda: self.export(self.tv2, self.output1)).place(relx=0.8,rely=0.95,anchor=CENTER)
        self.tv2.bind("<Double-1>", lambda event: self.focus(event, self.tv2, self.index1))

        # Frame 3: Temperatures
        self.frame3 = tk.LabelFrame(self, text='Temperatures')
        self.frame3.place(height=300, width=400, x=650, y=300)
        self.tv3 = ttk.Treeview(self.frame3, columns=columns, show='headings')
        self.tv3.heading('first_name', text='Temperatures')
        self.tv3.heading('last_name', text='B_Start')
        self.tv3.heading('email', text='B_End')
        self.tv3.place(relheight=0.8, relwidth=1)
        self.tv3.column('first_name', width=50)
        self.tv3.column('last_name', width=50)
        self.tv3.column('email', width=50)
        ttk.Button(self.frame3, text="Plot", command=lambda: Plotter.plot_data(self.tv3, self.output2)).place(relx=0.18, rely=0.85, anchor=CENTER)
        ttk.Button(self.frame3, text="MR", command=lambda: Plotter.symmetry_plot("MR", 2, self.tv3, self.output2, self.inter)).place(relx=0.5, rely=0.85, anchor=CENTER)
        ttk.Button(self.frame3, text="Sym", command=lambda: Plotter.symmetry_plot("Sym", 2, self.tv3, self.output2, self.inter)).place(relx=0.83, rely=0.85, anchor=CENTER)
        ttk.Button(self.frame3, text="Asym", command=lambda: Plotter.symmetry_plot("Asym", 1, self.tv3, self.output2, self.inter)).place(relx=0.83, rely=0.95, anchor=CENTER)
        ttk.Button(self.frame3, text="Export", command=lambda: self.export(self.tv3, self.output2)).place(relx=0.18,rely=0.95,anchor=CENTER)
        self.tv3.bind("<Double-1>", lambda event: self.focus(event, self.tv3, self.index2))

        # defaults
        self.B_tol = 1
        self.T_tol = 0.05
        self.inter = 501
        self.output1, self.output2, self.index1, self.index2 = [], [], [], []
    
    def edit_fs(self):
        self.window2 = Toplevel(self)
        self.window2.geometry('300x100')
        self.window2.attributes('-topmost', 'true')
        self.fontsize = tk.StringVar(value=10)
        tk.Entry(self.window2, textvariable=self.fontsize).grid(row=0, column=0,padx=30)
        tk.Button(self.window2, text='ok', command=self.change_fs).grid(row=1, column=0, pady=20)
    def change_fs(self):
        self.window2.destroy()
        plt.rcParams['xtick.labelsize'] = float(self.fontsize.get())
        plt.rcParams['ytick.labelsize'] = float(self.fontsize.get())
        plt.rcParams['axes.labelsize'] = float(self.fontsize.get())
        plt.rcParams['legend.fontsize'] = float(self.fontsize.get())

    def focus(self, event, tv, ind):
        T = tv.index(tv.selection())
        ids = ind[int(T)]
        self.tv1.selection_set(self.tv1.get_children()[ids[0]:ids[-1] + 1])
        self.tv1.see(self.tv1.get_children()[ids[0]])

    def delete(self):
        for record in self.tv1.selection():
            self.tv1.delete(record)

    def edit_params(self, type):
        self.window2 = Toplevel(self)
        self.window2.geometry('300x100')
        self.window2.attributes('-topmost', 'true')
        if type == 'T':
            self.n6 = StringVar(value=self.T_tol)
        elif type == 'B':
            self.n6 = StringVar(value=self.B_tol)
        elif type == 'I':
            self.n6 = StringVar(value=self.inter)
        Entry(self.window2, textvariable=self.n6).grid(row=0, column=0, padx=30)
        Button(self.window2, text='ok', command=lambda: self.change_params(type)).grid(row=1, column=0, pady=20)

    def change_params(self, type):
        if type == 'T':
            self.T_tol = float(self.n6.get())
        elif type == 'B':
            self.B_tol = float(self.n6.get())
        elif type == 'I':
            self.inter = int(self.n6.get())
        self.window2.destroy()


    def save(self):
        d = np.empty((0, 3), float)
        for each in self.tv1.get_children():
            d = np.vstack((d, np.array(self.tv1.item(each)['values']).astype(float)))
        file = filedialog.asksaveasfile(filetypes=[("text file", ".txt")], defaultextension=".txt")
        if file:
            filepath = os.path.abspath(file.name)
            np.savetxt(filepath, d, delimiter='\t')
    def export(self, tv, data):
        fst_col = [tv.item(i, "values")[0] for i in tv.get_children()]
        headers = []
        for v in fst_col:
            headers.extend([v, ''])
        dfs = []
        col_index = 0
        for arr in data:
            num_cols = arr.shape[1]
            col_names = headers[col_index: col_index + num_cols]
            dfs.append(pd.DataFrame(arr, columns=col_names))
            col_index += num_cols

        final_df = pd.concat(dfs, axis=1)
        file = filedialog.asksaveasfile(filetypes=[("text file", ".txt")], defaultextension=".txt")
        if file:
            filepath = os.path.abspath(file.name)
            final_df.to_csv(filepath, sep="\t", index=False)


if __name__ == "__main__":
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["mathtext.fontset"] = "stix"
    plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
    plt.rcParams['xtick.labelsize'] = 10
    plt.rcParams['ytick.labelsize'] = 10
    plt.rcParams['axes.labelsize'] = 10
    plt.rcParams['legend.fontsize'] = 10

    app = App()
    app.mainloop()
