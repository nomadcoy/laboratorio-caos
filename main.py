import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class BifurcationApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Laboratório do Mapa Logístico")

        self.r_min = tk.DoubleVar(value=2.5)
        self.r_max = tk.DoubleVar(value=4.0)
        self.iterations = tk.IntVar(value=1200)
        self.r_points = tk.IntVar(value=6000)

        self.create_layout()
        self.create_plot()

    def create_layout(self):

        self.root.columnconfigure(0, weight=0)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Painel esquerdo
        control = ttk.Frame(self.root)
        control.grid(row=0, column=0, sticky="ns", padx=10, pady=10)

        def add_control(label, variable, from_, to_):
            ttk.Label(control, text=label).pack()
            ttk.Scale(control, from_=from_, to=to_,
                      variable=variable).pack(fill=tk.X)
            ttk.Entry(control, textvariable=variable).pack()

        add_control("r mínimo", self.r_min, 0, 4)
        add_control("r máximo", self.r_max, 0, 4)
        add_control("Iterações", self.iterations, 200, 4000)
        add_control("Resolução", self.r_points, 2000, 15000)

        ttk.Button(control, text="Gerar Diagrama",
                   command=self.generate).pack(pady=10)

        # Painel explicativo
        explanation = tk.Text(control, width=40, height=22, wrap="word")
        explanation.pack(pady=10)

        explanation.insert(tk.END,
            "MAPA LOGÍSTICO\n\n"
            "x(n+1) = r x(n)(1 - x(n))\n\n"
            "0 < r < 1 → Extinção\n"
            "1 < r < 3 → Ponto fixo\n"
            "r = 3 → Bifurcação\n"
            "3 → 3.5699 → Cascata\n"
            "r ≈ 3.5699 → Caos\n"
            "3.57 < r < 4 → Caos\n"
            "r = 4 → Caos máximo\n\n"
            "Use zoom no gráfico."
        )

        explanation.config(state=tk.DISABLED)

    def create_plot(self):
        self.fig, self.ax = plt.subplots(figsize=(9, 7), dpi=150)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().grid(row=0, column=1, sticky="nsew")

    def generate(self):
        self.root.config(cursor="wait")
        self.root.after(50, self.plot_bifurcation)

    def plot_bifurcation(self):

        try:
            r_min = float(self.r_min.get())
            r_max = float(self.r_max.get())
            iterations = int(self.iterations.get())
            r_points = int(self.r_points.get())
        except ValueError:
            messagebox.showerror("Erro", "Valores inválidos.")
            return

        if r_min >= r_max:
            messagebox.showerror("Erro", "r mínimo deve ser menor que r máximo.")
            return

        self.ax.clear()

        r = np.linspace(r_min, r_max, r_points)
        x = np.random.rand(r_points)

        last = 250

        for i in range(iterations):
            x = r * x * (1 - x)

        # Apenas regime estacionário
        xs = []
        for _ in range(last):
            x = r * x * (1 - x)
            xs.append(x.copy())

        xs = np.array(xs).flatten()
        rs = np.tile(r, last)

        self.ax.scatter(rs, xs, s=0.08)

        self.ax.set_title("Diagrama de Bifurcação - Mapa Logístico")
        self.ax.set_xlabel("r")
        self.ax.set_ylabel("x")
        self.ax.set_xlim(r_min, r_max)
        self.ax.set_ylim(0, 1)

        self.canvas.draw()
        self.root.config(cursor="")



if __name__ == "__main__":
    root = tk.Tk()
    app = BifurcationApp(root)
    root.mainloop()