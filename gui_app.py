import tkinter as tk
from tkinter import ttk, scrolledtext
import math

from wait_for_graph import WaitForGraph
from deadlock_detection import detect_deadlocks, random_edges
from constants import *


class DeadlockSimulatorApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Deadlock Detection Simulator")
        self.root.configure(bg=COLOR_BG)

        self.wfg = WaitForGraph(PROCESS_IDS)

        self.compute_positions()
        self.build_ui()
        self.draw_graph()

    def compute_positions(self):
        cx, cy, r = 300, 220, 160
        self.pos = {}
        n = len(PROCESS_IDS)
        for i, pid in enumerate(PROCESS_IDS):
            angle = (2 * math.pi * i / n) - math.pi / 2
            self.pos[pid] = (
                int(cx + r * math.cos(angle)),
                int(cy + r * math.sin(angle))
            )

    def build_ui(self):

        frame = tk.Frame(self.root, bg=COLOR_BG)
        frame.pack()

        self.canvas = tk.Canvas(frame, width=600, height=450,
                                bg=COLOR_CANVAS, highlightthickness=0)
        self.canvas.pack(side=tk.LEFT)

        ctrl = tk.Frame(frame, bg="#111")
        ctrl.pack(side=tk.LEFT, padx=10)

        self.from_var = tk.StringVar(value=PROCESS_IDS[0])
        self.to_var = tk.StringVar(value=PROCESS_IDS[1])

        ttk.Combobox(ctrl, textvariable=self.from_var,
                     values=PROCESS_IDS, width=5).pack(pady=2)
        ttk.Combobox(ctrl, textvariable=self.to_var,
                     values=PROCESS_IDS, width=5).pack(pady=2)

        tk.Button(ctrl, text="Add Edge", command=self.add_edge).pack(pady=3)
        tk.Button(ctrl, text="Remove Edge", command=self.remove_edge).pack(pady=3)
        tk.Button(ctrl, text="Random", command=self.random).pack(pady=3)
        tk.Button(ctrl, text="Detect", command=self.detect).pack(pady=3)
        tk.Button(ctrl, text="Reset", command=self.reset).pack(pady=3)

        self.log = scrolledtext.ScrolledText(self.root, height=8)
        self.log.pack(fill=tk.BOTH, expand=True)

    def draw_graph(self, involved=None):

        self.canvas.delete("all")

        for s, t in self.wfg.get_edges():
            if involved and s in involved and t in involved:
                self.draw_arrow(s, t, True)
            else:
                self.draw_arrow(s, t, False)

        for pid in PROCESS_IDS:
            x, y = self.pos[pid]

            if involved and pid in involved:
                color = COLOR_DEADLOCK_NODE
            elif involved:
                color = COLOR_SAFE_NODE
            else:
                color = COLOR_NORMAL_NODE

            self.canvas.create_oval(x-30, y-30, x+30, y+30,
                                    fill=color,
                                    outline="#000",
                                    width=3)

            self.canvas.create_text(x, y,
                                    text=pid,
                                    fill="black",
                                    font=("Arial", 13, "bold"))

    def draw_arrow(self, s, t, cycle):

        x1, y1 = self.pos[s]
        x2, y2 = self.pos[t]

        dx = x2 - x1
        dy = y2 - y1

        dist = (dx**2 + dy**2) ** 0.5
        ux = dx / dist
        uy = dy / dist

        startx = x1 + ux * NODE_RADIUS
        starty = y1 + uy * NODE_RADIUS

        endx = x2 - ux * NODE_RADIUS
        endy = y2 - uy * NODE_RADIUS

        self.canvas.create_line(
            startx, starty,
            endx, endy,
            arrow=tk.LAST,
            width=3 if cycle else 2,
            fill=COLOR_CYCLE_EDGE if cycle else COLOR_EDGE
        )

    def add_edge(self):
        msg = self.wfg.add_edge(self.from_var.get(), self.to_var.get())
        self.log.insert(tk.END, msg+"\n")
        self.draw_graph()

    def remove_edge(self):
        msg = self.wfg.remove_edge(self.from_var.get(), self.to_var.get())
        self.log.insert(tk.END, msg+"\n")
        self.draw_graph()

    def random(self):
        self.wfg.clear_all_edges()
        for s, t in random_edges(PROCESS_IDS):
            self.wfg.add_edge(s, t)
        self.draw_graph()

    def detect(self):
        res = detect_deadlocks(self.wfg)
        self.log.insert(tk.END,
                        "Deadlock Found\n" if res["deadlock_found"]
                        else "System Safe\n")
        self.draw_graph(res["involved"])

    def reset(self):
        self.wfg.clear_all_edges()
        self.log.delete("1.0", tk.END)
        self.draw_graph()