
import numpy as np
import pandas as pd
from scipy.interpolate import interp1d
from tkinter import Toplevel, Frame, Button,filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import os


class Plotter:
    @classmethod
    def plot_data(cls, tv, data):
        cls.window = Toplevel()
        cls.window.geometry('600x500')
        cls.window.attributes('-topmost', 'true')
        toolbarFrame = Frame(cls.window)
        toolbarFrame.pack(side='bottom', fill='both', expand=True)

        figure = plt.figure(figsize=(6, 5))
        canvas = FigureCanvasTkAgg(figure, cls.window)
        NavigationToolbar2Tk(canvas, toolbarFrame).pack(side='left', fill='x', expand=True)
        axes = figure.add_subplot()

        dfs = []
        for i in tv.selection():
            idx = list(tv.get_children()).index(i)
            axes.plot(data[idx][:, 0], data[idx][:, 1], label=tv.item(i)['values'][0], lw=2)
            dfs.append(pd.DataFrame({tv.item(i)['values'][0]: data[idx][:, 0],"": data[idx][:, 1]}))

        axes.legend(fontsize=13)
        figure.tight_layout()
        canvas.get_tk_widget().pack(side='top', fill='both', expand=True)

        Button(toolbarFrame, text='Export', command=lambda: cls.save_data(dfs)).pack(side='right', padx=10, pady=5)


    @classmethod
    def symmetry_plot(cls, type, n, tv, data, inter):
        cls.window = Toplevel()
        cls.window.geometry('600x500')
        cls.window.attributes('-topmost', 'true')
        toolbarFrame = Frame(cls.window)
        toolbarFrame.pack(side='bottom', fill='both', expand=True)

        figure = plt.figure(figsize=(6, 5))
        canvas = FigureCanvasTkAgg(figure, cls.window)
        NavigationToolbar2Tk(canvas, toolbarFrame).pack(side='left', fill='x', expand=True)
        axes = figure.add_subplot()

        dfs = []
        items = tv.get_children()
        selected_items = tv.selection()
        indices = [items.index(item) for item in selected_items]

        for i in indices:
            fields = data[i][:, 0]
            res = data[i][:, 1]
            min_abs, max_abs = abs(fields.min()), abs(fields.max())
            new_entries = []

            if max_abs > min_abs:
                for f, r in zip(fields, res):
                    if f > 0 and abs(f) > min_abs:
                        new_entries.append([-f, r * (-1) ** n])
            elif min_abs > max_abs:
                for f, r in zip(fields, res):
                    if f < 0 and abs(f) > max_abs:
                        new_entries.append([-f, r * (-1) ** n])

            if new_entries:
                data1 = np.vstack([data[i], new_entries])
                data1 = data1[np.argsort(data1[:, 0])]
            else:
                data1 = data[i]

            field_i = np.linspace(np.min(data1[:, 0]), np.max(data1[:, 0]), inter)
            res_i = interp1d(data1[:, 0], data1[:, 1],kind='linear',bounds_error=False,fill_value="extrapolate")(field_i)
            data1 = np.column_stack((field_i, res_i))
            data2 = np.zeros_like(data1[:, 1])
            for j in range(np.size(data1[:, 0])):
                data2[j] = (data1[j, 1] + data1[inter - 1 - j, 1] * (-1) ** n) / 2

            if type == "MR":
                baseline = data2[int((inter - 1) / 2)]
                yplot = (data2 - baseline) * 100 / baseline
                axes.plot(data1[:, 0], yplot, label=tv.item(tv.get_children()[i])['values'][0], lw=2)
                dfs.append(pd.DataFrame({tv.item(tv.get_children()[i])['values'][0]: data1[:, 0],"": yplot}))
            else:
                axes.plot(data1[:, 0], data2, label=tv.item(tv.get_children()[i])['values'][0], lw=2)
                dfs.append(pd.DataFrame({tv.item(tv.get_children()[i])['values'][0]: data1[:, 0],"": data2}))

        axes.legend(fontsize=13)
        figure.tight_layout()
        canvas.get_tk_widget().pack(side='top', fill='both', expand=True)

        Button(toolbarFrame, text='Export', command=lambda: cls.save_data(dfs)).pack(side='right', padx=10, pady=5)

    @classmethod
    def save_data(cls, dfs):
        if len(dfs) == 0:
            return
        data = pd.concat(dfs, axis=1)
        file = filedialog.asksaveasfile(parent=cls.window,filetypes=[("text file", ".txt")], defaultextension=".txt")
        if file:
            filepath = os.path.abspath(file.name)
            data.to_csv(filepath, sep="\t", index=False)
