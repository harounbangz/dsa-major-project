"""
DSA EXPLORER — Professional Visual Learning Application
Coursework modules: Stack, Binary Tree Traversals, Huffman Coding,
Dijkstra, Prim's Minimum Spanning Tree, and Tower of Hanoi.

Requirements: Python 3.x (Tkinter is included with most Python installations).
Run: python main_gui.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import math
from collections import deque

# ----------------------------- THEME -----------------------------
BG = "#F3F6FB"
NAVY = "#14213D"
NAVY_LIGHT = "#203557"
BLUE = "#3478F6"
TEAL = "#12A890"
PURPLE = "#8758D8"
ORANGE = "#E99A22"
RED = "#E05252"
GREEN = "#239B68"
WHITE = "#FFFFFF"
TEXT = "#243247"
MUTED = "#718096"
BORDER = "#DCE4EF"
PALE_BLUE = "#EAF1FF"
PALE_TEAL = "#E5F7F3"
PALE_PURPLE = "#F1ECFC"
PALE_ORANGE = "#FFF4E2"


def heading(parent, title, subtitle):
    tk.Label(parent, text=title, bg=BG, fg=NAVY,
             font=("Segoe UI", 20, "bold")).pack(anchor="w")
    tk.Label(parent, text=subtitle, bg=BG, fg=MUTED,
             font=("Segoe UI", 9), wraplength=1050,
             justify="left").pack(anchor="w", pady=(3, 15))


def button(parent, label, command, color=BLUE):
    return tk.Button(parent, text=label, command=command, bg=color, fg=WHITE,
                     activebackground=color, activeforeground=WHITE,
                     relief="flat", bd=0, padx=13, pady=9,
                     font=("Segoe UI", 9, "bold"), cursor="hand2")


def panel(parent, width=None):
    f = tk.Frame(parent, bg=WHITE, highlightbackground=BORDER, highlightthickness=1)
    if width:
        f.config(width=width)
        f.pack_propagate(False)
    return f


# ----------------------------- ALGORITHMS -----------------------------
class TreeNode:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None


def make_tree():
    nodes = {i: TreeNode(i) for i in range(1, 32)}
    for i in range(1, 16):
        nodes[i].left, nodes[i].right = nodes[2*i], nodes[2*i+1]
    return nodes[1]


def traversals(root):
    result = {"Preorder": [], "Inorder": [], "Postorder": [], "Level-order": []}

    def pre(n):
        if n:
            result["Preorder"].append(n.value)
            pre(n.left)
            pre(n.right)

    def ino(n):
        if n:
            ino(n.left)
            result["Inorder"].append(n.value)
            ino(n.right)

    def post(n):
        if n:
            post(n.left)
            post(n.right)
            result["Postorder"].append(n.value)

    pre(root)
    ino(root)
    post(root)
    q = deque([root])
    while q:
        n = q.popleft()
        result["Level-order"].append(n.value)
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)
    return result


class HuffmanNode:
    def __init__(self, symbol=None, freq=0, left=None, right=None):
        self.symbol, self.freq = symbol, freq
        self.left, self.right = left, right


def huffman_tree(freqs):
    heap, order = [], 0
    for symbol, freq in freqs.items():
        heapq.heappush(heap, (freq, order, HuffmanNode(symbol, freq)))
        order += 1
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        parent = HuffmanNode(None, f1+f2, left, right)
        heapq.heappush(heap, (parent.freq, order, parent))
        order += 1
    return heap[0][2]


def huffman_codes(root):
    codes = {}
    def visit(node, code):
        if node.symbol is not None:
            codes[node.symbol] = code or "0"
        else:
            visit(node.left, code+"0")
            visit(node.right, code+"1")
    visit(root, "")
    return codes


GRAPH_1 = {
    "A":{"D":4}, "B":{"D":8,"C":2}, "C":{"B":2,"E":5,"J":10},
    "D":{"A":4,"B":8,"F":6,"G":3,"H":9,"K":6},
    "E":{"C":5,"H":4,"I":9,"J":2}, "F":{"D":6,"G":1,"K":7},
    "G":{"D":3,"F":1,"K":4}, "H":{"D":9,"E":4,"I":3,"K":6},
    "I":{"H":3,"E":9,"J":7}, "J":{"C":10,"E":2,"I":7,"L":1},
    "K":{"D":6,"F":7,"G":4,"H":6}, "L":{"J":1}
}
GRAPH_2 = {
    "A":{"B":2,"D":15,"I":9}, "B":{"A":2,"C":3,"D":5,"E":17},
    "C":{"B":3,"E":12,"F":18}, "D":{"A":15,"B":5,"E":4,"G":6},
    "E":{"B":17,"C":12,"D":4,"F":13,"G":11,"H":7},
    "F":{"C":18,"E":13,"H":14}, "G":{"D":6,"E":11,"H":19,"I":8,"J":1},
    "H":{"E":7,"F":14,"G":19,"J":16}, "I":{"A":9,"G":8,"J":1},
    "J":{"G":1,"H":16,"I":1}
}


def dijkstra(graph, start):
    dist = {v: math.inf for v in graph}
    prev = {v: None for v in graph}
    dist[start] = 0
    queue = [(0, start)]
    done = set()
    while queue:
        cost, u = heapq.heappop(queue)
        if u in done:
            continue
        done.add(u)
        for v, weight in graph[u].items():
            new_cost = cost + weight
            if new_cost < dist[v]:
                dist[v], prev[v] = new_cost, u
                heapq.heappush(queue, (new_cost, v))
    return dist, prev


def trace_path(previous, target):
    path = []
    while target is not None:
        path.append(target)
        target = previous[target]
    return path[::-1]


def prim(graph, start):
    visited, chosen, total = {start}, [], 0
    while len(visited) < len(graph):
        options = [(w, u, v) for u in visited
                   for v, w in graph[u].items() if v not in visited]
        if not options:
            break
        w, u, v = min(options)
        visited.add(v)
        chosen.append((u, v, w))
        total += w
    return chosen, total


def solve_hanoi(n):
    moves = []
    def solve(k, source, helper, target):
        if k == 0:
            return
        solve(k-1, source, target, helper)
        moves.append((source, target, k))
        solve(k-1, helper, source, target)
    solve(n, "A", "B", "C")
    return moves


# ----------------------------- APPLICATION -----------------------------
class DSAExplorer:
    def __init__(self, root):
        self.root = root
        root.title("DSA Explorer | Visual Learning Studio")
        root.geometry("1360x850")
        root.minsize(1080, 700)
        root.configure(bg=BG)
        self.pages = {}
        self.active = None
        self.nav = {}
        self.build_layout()
        self.show("Dashboard")

    def build_layout(self):
        sidebar = tk.Frame(self.root, bg=NAVY, width=235)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        brand = tk.Frame(sidebar, bg=NAVY)
        brand.pack(fill="x", padx=20, pady=(24, 28))
        tk.Label(brand, text="DSA", bg=TEAL, fg=NAVY,
                 font=("Segoe UI", 18, "bold"), padx=12, pady=5).pack(anchor="w")
        tk.Label(brand, text="EXPLORER", bg=NAVY, fg=WHITE,
                 font=("Segoe UI", 16, "bold")).pack(anchor="w", pady=(12, 1))
        tk.Label(brand, text="Visual Learning Studio", bg=NAVY,
                 fg="#AFC0D8", font=("Segoe UI", 9)).pack(anchor="w")

        tk.Label(sidebar, text="PROJECT MODULES", bg=NAVY, fg="#91A5C4",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=20, pady=(0, 9))
        for name, icon in [
            ("Dashboard", "▦"), ("Stack", "▤"), ("Binary Tree", "⑂"),
            ("Huffman Coding", "◈"), ("Graph Algorithms", "◎"),
            ("Tower of Hanoi", "△")
        ]:
            b = tk.Button(sidebar, text=f"   {icon}    {name}",
                          command=lambda n=name: self.show(n),
                          anchor="w", bg=NAVY, fg="#D5DFEF",
                          activebackground=NAVY_LIGHT, activeforeground=WHITE,
                          relief="flat", bd=0, padx=13, pady=13,
                          font=("Segoe UI", 10), cursor="hand2")
            b.pack(fill="x", padx=12, pady=2)
            self.nav[name] = b

        foot = tk.Frame(sidebar, bg=NAVY)
        foot.pack(side="bottom", fill="x", padx=20, pady=20)
        tk.Frame(foot, bg="#354967", height=1).pack(fill="x", pady=(0, 12))
        tk.Label(foot, text="DATA STRUCTURES & ALGORITHMS",
                 bg=NAVY, fg="#91A5C4", font=("Segoe UI", 7, "bold")).pack(anchor="w")
        tk.Label(foot, text="Python  •  Tkinter  •  Visualisation",
                 bg=NAVY, fg="#D5DFEF", font=("Segoe UI", 8)).pack(anchor="w", pady=4)

        main = tk.Frame(self.root, bg=BG)
        main.pack(side="left", fill="both", expand=True)
        top = tk.Frame(main, bg=WHITE, height=60,
                       highlightbackground=BORDER, highlightthickness=1)
        top.pack(fill="x")
        top.pack_propagate(False)
        self.breadcrumb = tk.Label(top, text="DSA Explorer  /  Dashboard",
                                   bg=WHITE, fg=NAVY,
                                   font=("Segoe UI", 10, "bold"))
        self.breadcrumb.pack(side="left", padx=22)
        tk.Label(top, text="INTERACTIVE PROJECT DEMONSTRATION",
                 bg=WHITE, fg=MUTED, font=("Segoe UI", 8, "bold")).pack(side="right", padx=22)
        self.content = tk.Frame(main, bg=BG)
        self.content.pack(fill="both", expand=True, padx=24, pady=20)

        builders = {
            "Dashboard": self.dashboard,
            "Stack": self.stack_page,
            "Binary Tree": self.tree_page,
            "Huffman Coding": self.huffman_page,
            "Graph Algorithms": self.graph_page,
            "Tower of Hanoi": self.hanoi_page
        }
        for name, builder in builders.items():
            frame = tk.Frame(self.content, bg=BG)
            self.pages[name] = frame
            builder(frame)

    def show(self, name):
        if self.active:
            self.pages[self.active].pack_forget()
        self.pages[name].pack(fill="both", expand=True)
        self.active = name
        self.breadcrumb.config(text=f"DSA Explorer  /  {name}")
        for key, b in self.nav.items():
            active = key == name
            b.config(bg=TEAL if active else NAVY,
                     fg=NAVY if active else "#D5DFEF",
                     font=("Segoe UI", 10, "bold" if active else "normal"))

    # ---------------- Dashboard ----------------
    def dashboard(self, p):
        heading(p, "Project Overview",
                "Explore the core Data Structures and Algorithms topics using interactive controls, diagrams and clear explanations.")
        hero = tk.Frame(p, bg=NAVY, height=145)
        hero.pack(fill="x", pady=(0, 16))
        hero.pack_propagate(False)
        inner = tk.Frame(hero, bg=NAVY)
        inner.pack(side="left", fill="both", expand=True, padx=25, pady=22)
        tk.Label(inner, text="Understand algorithms by seeing them in action.",
                 bg=NAVY, fg=WHITE, font=("Segoe UI", 18, "bold")).pack(anchor="w")
        tk.Label(inner, text="An interactive visual companion for your DSA major project.",
                 bg=NAVY, fg="#C8D5E7", font=("Segoe UI", 10)).pack(anchor="w", pady=(8, 0))
        tk.Label(hero, text="DSA\nLAB", bg=TEAL, fg=NAVY,
                 font=("Segoe UI", 17, "bold"), padx=24, pady=17).pack(side="right", padx=28, pady=22)

        modules = [
            ("STACK", "LIFO • Push • Pop", BLUE, "Stack"),
            ("BINARY TREE", "Four traversal methods", TEAL, "Binary Tree"),
            ("HUFFMAN CODING", "Prefix codes • Compression", PURPLE, "Huffman Coding"),
            ("GRAPH ALGORITHMS", "Dijkstra • Prim MST", ORANGE, "Graph Algorithms"),
            ("TOWER OF HANOI", "Recursion • Move sequence", RED, "Tower of Hanoi")
        ]
        grid = tk.Frame(p, bg=BG)
        grid.pack(fill="x")
        for i, (title, desc, color, target) in enumerate(modules):
            r, col = divmod(i, 3)
            tile = tk.Frame(grid, bg=WHITE, highlightbackground=BORDER,
                            highlightthickness=1, padx=16, pady=14)
            tile.grid(row=r, column=col, sticky="nsew", padx=6, pady=6)
            tk.Frame(tile, bg=color, height=5).pack(fill="x")
            tk.Label(tile, text=title, bg=WHITE, fg=NAVY,
                     font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(12, 3))
            tk.Label(tile, text=desc, bg=WHITE, fg=MUTED,
                     font=("Segoe UI", 8)).pack(anchor="w")
            tk.Button(tile, text="Open module  →", command=lambda n=target: self.show(n),
                      bg=WHITE, fg=color, activebackground=WHITE,
                      relief="flat", bd=0, font=("Segoe UI", 8, "bold"),
                      cursor="hand2").pack(anchor="w", pady=(11, 0))
            grid.grid_columnconfigure(col, weight=1)
        note = tk.Frame(p, bg=PALE_BLUE, padx=16, pady=13)
        note.pack(fill="x", pady=(14, 0))
        tk.Label(note, text="HOW TO USE", bg=PALE_BLUE, fg=BLUE,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(note, text="Choose a module from the left menu. Run its operations and watch the diagram update. "
                 "The explanation area describes the result and the algorithm's behaviour.",
                 bg=PALE_BLUE, fg=TEXT, font=("Segoe UI", 9),
                 wraplength=1000, justify="left").pack(anchor="w", pady=(4, 0))

    # ---------------- Stack ----------------
    def stack_page(self, p):
        heading(p, "Stack Visualizer",
                "A stack follows LIFO (Last In, First Out): the last item inserted is the first item removed.")
        self.stack_data, self.stack_limit = [], 5
        row = tk.Frame(p, bg=BG)
        row.pack(fill="both", expand=True)
        visual = panel(row)
        visual.pack(side="left", fill="both", expand=True, padx=(0, 12))
        controls = panel(row, 300)
        controls.pack(side="right", fill="y")
        tk.Label(visual, text="STACK MEMORY", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=18, pady=(15, 2))
        tk.Label(visual, text="The TOP pointer identifies the most recently pushed item.",
                 bg=WHITE, fg=MUTED, font=("Segoe UI", 8)).pack(anchor="w", padx=18)
        self.stack_canvas = tk.Canvas(visual, bg=WHITE, highlightthickness=0)
        self.stack_canvas.pack(fill="both", expand=True, padx=10, pady=8)
        tk.Label(controls, text="OPERATIONS", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=17, pady=(17, 12))
        self.stack_entry = tk.Entry(controls, font=("Segoe UI", 11), relief="solid", bd=1)
        self.stack_entry.pack(fill="x", padx=17, ipady=7)
        self.stack_entry.insert(0, "Type a value")
        button(controls, "＋  PUSH", self.stack_push, BLUE).pack(fill="x", padx=17, pady=(12, 5))
        button(controls, "－  POP", self.stack_pop, RED).pack(fill="x", padx=17, pady=5)
        button(controls, "PEEK TOP", self.stack_peek, TEAL).pack(fill="x", padx=17, pady=5)
        button(controls, "CLEAR STACK", self.stack_clear, NAVY_LIGHT).pack(fill="x", padx=17, pady=5)
        self.stack_message = tk.Label(controls, text="Ready. The stack is empty.",
                                      bg=PALE_BLUE, fg=TEXT, padx=10, pady=10,
                                      wraplength=250, justify="left",
                                      font=("Segoe UI", 8))
        self.stack_message.pack(fill="x", padx=17, pady=16)
        tk.Label(controls, text="CAPACITY: 5 ITEMS", bg=WHITE, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=17)
        self.draw_stack()

    def draw_stack(self):
        c = self.stack_canvas
        c.delete("all")
        c.update_idletasks()
        x, boxw, boxh, y0 = max(c.winfo_width(), 500)//2, 210, 47, 38
        c.create_text(x, 15, text="TOP  ↓", fill=RED, font=("Segoe UI", 9, "bold"))
        for row in range(self.stack_limit):
            idx = self.stack_limit - 1 - row
            y = y0 + row*55
            c.create_rectangle(x-boxw/2, y, x+boxw/2, y+boxh,
                               outline=BORDER, width=2, fill="#F8FAFD")
            if idx < len(self.stack_data):
                top_item = idx == len(self.stack_data)-1
                c.create_rectangle(x-boxw/2+2, y+2, x+boxw/2-2, y+boxh-2,
                                   outline="", fill=TEAL if top_item else PALE_BLUE)
                c.create_text(x, y+boxh/2, text=str(self.stack_data[idx]),
                              fill=WHITE if top_item else NAVY,
                              font=("Segoe UI", 12, "bold"))
                if top_item:
                    c.create_text(x+boxw/2+42, y+boxh/2, text="← TOP",
                                  fill=RED, font=("Segoe UI", 8, "bold"))
            else:
                c.create_text(x, y+boxh/2, text="EMPTY", fill="#A8B4C5",
                              font=("Segoe UI", 8))
        c.create_text(x, y0+5*55+7,
                      text=f"{len(self.stack_data)} of {self.stack_limit} positions used",
                      fill=MUTED, font=("Segoe UI", 9))

    def stack_push(self):
        value = self.stack_entry.get().strip()
        if not value or value == "Type a value":
            self.stack_message.config(text="Enter a value before selecting PUSH.")
        elif len(self.stack_data) == self.stack_limit:
            self.stack_message.config(text="STACK OVERFLOW: the stack is full; no more items can be added.")
        else:
            self.stack_data.append(value)
            self.stack_message.config(text=f"PUSH successful: '{value}' was added to the TOP.")
            self.draw_stack()

    def stack_pop(self):
        if not self.stack_data:
            self.stack_message.config(text="STACK UNDERFLOW: the stack is empty; there is nothing to remove.")
        else:
            value = self.stack_data.pop()
            self.stack_message.config(text=f"POP successful: '{value}' was removed from the TOP.")
            self.draw_stack()

    def stack_peek(self):
        msg = f"PEEK: current TOP value is '{self.stack_data[-1]}'. It remains in the stack." if self.stack_data else "The stack is empty. There is no TOP item."
        self.stack_message.config(text=msg)

    def stack_clear(self):
        self.stack_data.clear()
        self.stack_message.config(text="Stack cleared. All positions are now empty.")
        self.draw_stack()

    # ---------------- Binary tree ----------------
    def tree_page(self, p):
        heading(p, "Binary Tree Traversal",
                "A binary tree node has at most two children. Select a traversal to highlight the visit order.")
        row = tk.Frame(p, bg=BG)
        row.pack(fill="both", expand=True)
        visual, side = panel(row), panel(row, 330)
        visual.pack(side="left", fill="both", expand=True, padx=(0, 12))
        side.pack(side="right", fill="y")
        tk.Label(visual, text="BINARY TREE STRUCTURE  •  31 NODES",
                 bg=WHITE, fg=NAVY, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=15, pady=(13, 0))
        self.tree_canvas = tk.Canvas(visual, bg=WHITE, highlightthickness=0)
        self.tree_canvas.pack(fill="both", expand=True, padx=8, pady=8)
        tk.Label(side, text="TRAVERSAL METHODS", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=15, pady=(15, 8))
        self.tree_text = tk.Text(side, height=10, wrap="word", bg="#F8FAFD",
                                 fg=TEXT, font=("Consolas", 8), relief="flat",
                                 padx=10, pady=10)
        self.tree_text.pack(fill="both", expand=True, padx=14, pady=(0, 10))
        self.tree_text.insert("1.0", "Choose a traversal.\n\nPreorder: Root → Left → Right\nInorder: Left → Root → Right\nPostorder: Left → Right → Root\nLevel-order: Level by level")
        self.tree_text.config(state="disabled")
        for name, color in [("Preorder", BLUE), ("Inorder", TEAL),
                            ("Postorder", PURPLE), ("Level-order", ORANGE)]:
            button(side, name, lambda n=name: self.show_traversal(n), color).pack(fill="x", padx=14, pady=3)
        self.tree_result = traversals(make_tree())
        self.draw_tree()

    def draw_tree(self, highlighted=None):
        c = self.tree_canvas
        c.delete("all")
        c.update_idletasks()
        w, h = max(c.winfo_width(), 720), max(c.winfo_height(), 480)
        positions = {}
        for v in range(1, 32):
            level = int(math.log2(v))
            index = v - 2**level
            count = 2**level
            positions[v] = ((index+.5)*w/count, 35+level*(h-85)/4)
        for v in range(1, 16):
            x, y = positions[v]
            for child in (2*v, 2*v+1):
                xx, yy = positions[child]
                c.create_line(x, y+12, xx, yy-12, fill="#C8D3E2", width=1.5)
        highlighted = set(highlighted or [])
        for v, (x, y) in positions.items():
            active = v in highlighted
            c.create_oval(x-13, y-13, x+13, y+13,
                          fill=TEAL if active else PALE_BLUE,
                          outline=TEAL if active else BLUE, width=1.5)
            c.create_text(x, y, text=str(v), fill=NAVY,
                          font=("Segoe UI", 7, "bold"))

    def show_traversal(self, name):
        descriptions = {
            "Preorder": "Root → Left → Right. Visit the parent node before its subtrees.",
            "Inorder": "Left → Root → Right. Visit the left subtree, parent, then right subtree.",
            "Postorder": "Left → Right → Root. Visit both child subtrees before the parent.",
            "Level-order": "Visit every node on one level before moving to the next level."
        }
        values = self.tree_result[name]
        self.draw_tree(values)
        self.tree_text.config(state="normal")
        self.tree_text.delete("1.0", "end")
        self.tree_text.insert("end", name.upper()+"\n\n"+descriptions[name]+"\n\nVISIT ORDER\n")
        self.tree_text.insert("end", " → ".join(map(str, values)))
        self.tree_text.insert("end", f"\n\nNodes visited: {len(values)}")
        self.tree_text.config(state="disabled")

    # ---------------- Huffman coding ----------------
    def huffman_page(self, p):
        heading(p, "Huffman Coding Visualizer",
                "Huffman coding uses shorter binary codes for frequent symbols and longer codes for less frequent symbols.")
        self.freqs = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}
        self.hroot = huffman_tree(self.freqs)
        self.hcodes = huffman_codes(self.hroot)
        row = tk.Frame(p, bg=BG)
        row.pack(fill="both", expand=True)
        visual, side = panel(row), panel(row, 330)
        visual.pack(side="left", fill="both", expand=True, padx=(0, 12))
        side.pack(side="right", fill="y")
        self.huff_metric = tk.Label(p, text="", bg=PALE_PURPLE, fg=PURPLE,
                                    font=("Segoe UI", 10, "bold"), padx=12, pady=10)
        self.huff_metric.pack(fill="x", pady=(0, 12))
        # Reorder the metric above the visual row.
        self.huff_metric.pack_forget()
        self.huff_metric.pack(before=row, fill="x", pady=(0, 12))
        tk.Label(visual, text="HUFFMAN TREE  •  LEFT = 0  /  RIGHT = 1",
                 bg=WHITE, fg=NAVY, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=15, pady=(13, 0))
        self.huff_canvas = tk.Canvas(visual, bg=WHITE, highlightthickness=0)
        self.huff_canvas.pack(fill="both", expand=True, padx=8, pady=8)
        tk.Label(side, text="FREQUENCY & CODE TABLE", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=15, pady=(15, 9))
        self.huff_table = tk.Text(side, height=11, bg="#F8FAFD", fg=TEXT,
                                  font=("Consolas", 9), relief="flat", padx=10, pady=10)
        self.huff_table.pack(fill="both", expand=True, padx=14, pady=(0, 10))
        tk.Label(side, text="HOW IT WORKS", bg=WHITE, fg=PURPLE,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=15)
        tk.Label(side, text="1. Select the two lowest frequencies.\n2. Combine them into a parent node.\n3. Repeat until one tree remains.\n4. Read branch labels to get each code.",
                 bg=WHITE, fg=MUTED, font=("Segoe UI", 8), justify="left").pack(anchor="w", padx=15, pady=(5, 14))
        self.refresh_huffman()

    def refresh_huffman(self):
        bits = sum(self.freqs[s]*len(self.hcodes[s]) for s in self.freqs)
        self.huff_metric.config(text=f"ENCODED LENGTH: {bits} BITS     •     SYMBOLS: {len(self.freqs)}     •     TOTAL FREQUENCY: {sum(self.freqs.values())}")
        self.huff_table.delete("1.0", "end")
        self.huff_table.insert("end", "SYMBOL    FREQ.    CODE\n")
        self.huff_table.insert("end", "──────────────────────\n")
        for s in sorted(self.hcodes):
            self.huff_table.insert("end", f"  {s}         {self.freqs[s]:<5}  {self.hcodes[s]}\n")
        self.huff_table.insert("end", "\nCodes are prefix-free: no code\nis the prefix of another code.")
        self.draw_huffman()

    def draw_huffman(self):
        c = self.huff_canvas
        c.delete("all")
        c.update_idletasks()
        w, h = max(c.winfo_width(), 650), max(c.winfo_height(), 450)
        positions, leaf_index = {}, [0]
        def depth(n):
            if n.symbol is not None:
                return 1
            return 1 + max(depth(n.left), depth(n.right))
        max_depth = depth(self.hroot)
        def assign(n, level):
            if n.symbol is not None:
                x = (leaf_index[0]+.5)*w/len(self.freqs)
                leaf_index[0] += 1
            else:
                assign(n.left, level+1)
                assign(n.right, level+1)
                x = (positions[id(n.left)][0]+positions[id(n.right)][0])/2
            y = 35+(level-1)*(h-85)/max(1, max_depth-1)
            positions[id(n)] = (x, y)
        assign(self.hroot, 1)
        def render(n):
            x, y = positions[id(n)]
            for child, bit in ((n.left, "0"), (n.right, "1")):
                if child:
                    xx, yy = positions[id(child)]
                    c.create_line(x, y+17, xx, yy-17, fill="#AEBBD0", width=2)
                    c.create_text((x+xx)/2-8, (y+yy)/2, text=bit,
                                  fill=PURPLE, font=("Segoe UI", 9, "bold"))
                    render(child)
            label = n.symbol if n.symbol is not None else str(n.freq)
            c.create_oval(x-22, y-18, x+22, y+18,
                          fill=PALE_PURPLE if n.symbol is not None else NAVY_LIGHT,
                          outline=PURPLE, width=2)
            c.create_text(x, y, text=label,
                          fill=NAVY if n.symbol is not None else WHITE,
                          font=("Segoe UI", 9, "bold"))
            if n.symbol is not None:
                c.create_text(x, y+30, text=f"freq {n.freq}",
                              fill=MUTED, font=("Segoe UI", 7))
        render(self.hroot)

    # ---------------- Graph algorithms ----------------
    def graph_page(self, p):
        heading(p, "Graph Algorithms",
                "Dijkstra calculates shortest routes from a selected start vertex. Prim selects edges for a Minimum Spanning Tree.")
        bar = panel(p)
        bar.pack(fill="x", pady=(0, 12))
        tk.Label(bar, text="GRAPH", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=(14, 7), pady=11)
        self.graph_name = tk.StringVar(value="Figure 1")
        self.graph_combo = ttk.Combobox(bar, textvariable=self.graph_name,
                                        values=["Figure 1", "Figure 2"],
                                        state="readonly", width=11)
        self.graph_combo.pack(side="left", padx=4)
        tk.Label(bar, text="START", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=(17, 7))
        self.start_vertex = tk.StringVar(value="A")
        self.start_combo = ttk.Combobox(bar, textvariable=self.start_vertex,
                                        values=list(GRAPH_1), state="readonly", width=6)
        self.start_combo.pack(side="left", padx=4)
        button(bar, "RUN DIJKSTRA", self.run_dijkstra, BLUE).pack(side="left", padx=(16, 5), pady=6)
        button(bar, "RUN PRIM MST", self.run_prim, TEAL).pack(side="left", padx=5, pady=6)
        self.graph_name.trace_add("write", self.graph_changed)

        row = tk.Frame(p, bg=BG)
        row.pack(fill="both", expand=True)
        visual, side = panel(row), panel(row, 350)
        visual.pack(side="left", fill="both", expand=True, padx=(0, 12))
        side.pack(side="right", fill="y")
        tk.Label(visual, text="WEIGHTED UNDIRECTED GRAPH",
                 bg=WHITE, fg=NAVY, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=15, pady=(13, 0))
        self.graph_canvas = tk.Canvas(visual, bg=WHITE, highlightthickness=0)
        self.graph_canvas.pack(fill="both", expand=True, padx=8, pady=8)
        tk.Label(side, text="ALGORITHM RESULTS", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=15, pady=(15, 9))
        self.graph_output = tk.Text(side, bg="#F8FAFD", fg=TEXT, wrap="word",
                                    font=("Consolas", 8), relief="flat", padx=10, pady=10)
        self.graph_output.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        self.graph_edges, self.graph_mode = [], ""
        self.draw_graph()

    def graph(self):
        return GRAPH_1 if self.graph_name.get() == "Figure 1" else GRAPH_2

    def graph_changed(self, *_):
        g = self.graph()
        self.start_combo.config(values=list(g))
        if self.start_vertex.get() not in g:
            self.start_vertex.set(list(g)[0])
        self.graph_edges, self.graph_mode = [], ""
        self.draw_graph()

    def draw_graph(self):
        if not hasattr(self, "graph_canvas"):
            return
        c = self.graph_canvas
        c.delete("all")
        c.update_idletasks()
        g = self.graph()
        w, h = max(c.winfo_width(), 660), max(c.winfo_height(), 460)
        if len(g) == 12:
            raw = {"A":(.08,.45),"B":(.24,.12),"C":(.43,.08),"D":(.25,.43),
                   "E":(.61,.23),"F":(.42,.65),"G":(.52,.48),"H":(.69,.55),
                   "I":(.82,.36),"J":(.79,.78),"K":(.42,.88),"L":(.96,.72)}
        else:
            raw = {"A":(.10,.48),"B":(.28,.19),"C":(.48,.10),"D":(.35,.48),
                   "E":(.58,.45),"F":(.79,.20),"G":(.58,.78),"H":(.83,.60),
                   "I":(.17,.82),"J":(.94,.89)}
        pos = {v:(raw[v][0]*(w-70)+35, raw[v][1]*(h-70)+35) for v in g}
        selected = {frozenset((u,v)) for u,v,_ in self.graph_edges}
        for u in g:
            for v, weight in g[u].items():
                if u < v:
                    x1,y1 = pos[u]
                    x2,y2 = pos[v]
                    active = frozenset((u,v)) in selected
                    color = TEAL if active and self.graph_mode == "prim" else BLUE if active else "#C5D0DE"
                    c.create_line(x1,y1,x2,y2,fill=color,width=4 if active else 1.5)
                    mx,my=(x1+x2)/2,(y1+y2)/2
                    c.create_oval(mx-11,my-10,mx+11,my+10,fill=WHITE,outline="")
                    c.create_text(mx,my,text=str(weight),fill=TEXT,font=("Segoe UI",8,"bold"))
        active_vertices = {v for edge in self.graph_edges for v in edge[:2]}
        for v,(x,y) in pos.items():
            c.create_oval(x-17,y-17,x+17,y+17,
                          fill=TEAL if v in active_vertices else NAVY_LIGHT,
                          outline=WHITE,width=2)
            c.create_text(x,y,text=v,fill=WHITE,font=("Segoe UI",10,"bold"))
        c.create_text(14,h-17,anchor="w",
                      text="Edge labels represent weights. Coloured edges indicate the algorithm result.",
                      fill=MUTED,font=("Segoe UI",8))

    def run_dijkstra(self):
        g, start = self.graph(), self.start_vertex.get()
        dist, prev = dijkstra(g, start)
        self.graph_edges, self.graph_mode = [], "dijkstra"
        lines = [f"DIJKSTRA FROM {start}", "─"*25]
        for v in g:
            lines.append(f"{v}: {dist[v]}  ({' → '.join(trace_path(prev,v))})")
        if start == "A" and "L" in g:
            path = trace_path(prev, "L")
            self.graph_edges = [(u,v,g[u][v]) for u,v in zip(path,path[1:])]
            lines += ["", f"SHORTEST PATH TO L: {' → '.join(path)}",
                      f"TOTAL PATH COST: {dist['L']}"]
        lines += ["", "Dijkstra repeatedly selects the unvisited vertex with the smallest known distance and relaxes its outgoing edges."]
        self.graph_output.delete("1.0","end")
        self.graph_output.insert("end","\n".join(lines))
        self.draw_graph()

    def run_prim(self):
        g, start = self.graph(), self.start_vertex.get()
        self.graph_edges, total = prim(g,start)
        self.graph_mode = "prim"
        lines = ["PRIM MINIMUM SPANNING TREE", f"START VERTEX: {start}", "─"*25]
        lines += [f"{u} — {v}    weight {w}" for u,v,w in self.graph_edges]
        lines += ["", f"TOTAL MST WEIGHT: {total}", "",
                  "Prim grows a tree by repeatedly selecting the lowest-weight edge that connects the visited set to an unvisited vertex."]
        self.graph_output.delete("1.0","end")
        self.graph_output.insert("end","\n".join(lines))
        self.draw_graph()

    # ---------------- Tower of Hanoi ----------------
    def hanoi_page(self, p):
        heading(p, "Tower of Hanoi Simulator",
                "Move every disk from rod A to rod C. Move one disk at a time, and never place a larger disk on a smaller disk.")
        bar = panel(p)
        bar.pack(fill="x", pady=(0, 12))
        tk.Label(bar, text="NUMBER OF DISKS", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=(14, 8), pady=10)
        self.disk_count = tk.IntVar(value=3)
        tk.Spinbox(bar, from_=1, to=8, textvariable=self.disk_count,
                   width=5, font=("Segoe UI", 10), relief="solid", bd=1).pack(side="left", padx=4)
        button(bar, "RESET", self.hanoi_reset, NAVY_LIGHT).pack(side="left", padx=(15,5), pady=6)
        button(bar, "NEXT MOVE  →", self.hanoi_next, BLUE).pack(side="left", padx=5, pady=6)
        button(bar, "AUTO PLAY", self.hanoi_auto, TEAL).pack(side="left", padx=5, pady=6)
        self.hanoi_count_label = tk.Label(bar, text="Move 0 / 7",
                                           bg=PALE_BLUE, fg=NAVY,
                                           font=("Segoe UI", 9, "bold"), padx=12, pady=8)
        self.hanoi_count_label.pack(side="right", padx=14)

        row = tk.Frame(p, bg=BG)
        row.pack(fill="both", expand=True)
        visual, side = panel(row), panel(row, 325)
        visual.pack(side="left", fill="both", expand=True, padx=(0,12))
        side.pack(side="right", fill="y")
        tk.Label(visual, text="DISK MOVEMENT", bg=WHITE, fg=NAVY,
                 font=("Segoe UI",10,"bold")).pack(anchor="w", padx=15, pady=(13,0))
        self.hanoi_canvas = tk.Canvas(visual, bg=WHITE, highlightthickness=0)
        self.hanoi_canvas.pack(fill="both", expand=True, padx=8, pady=8)
        tk.Label(side, text="RECURSION EXPLANATION", bg=WHITE, fg=NAVY,
                 font=("Segoe UI",10,"bold")).pack(anchor="w", padx=15, pady=(15,9))
        self.hanoi_explain = tk.Label(side, text="", bg=PALE_ORANGE, fg=TEXT,
                                      wraplength=270, justify="left",
                                      padx=12, pady=12, font=("Segoe UI",9))
        self.hanoi_explain.pack(fill="x", padx=14)
        self.hanoi_formula = tk.Label(side, text="", bg=PALE_TEAL, fg="#0F766E",
                                      padx=12, pady=12, font=("Segoe UI",10,"bold"))
        self.hanoi_formula.pack(fill="x", padx=14, pady=10)
        self.hanoi_log = tk.Text(side, height=12, bg="#F8FAFD", fg=TEXT,
                                 font=("Consolas",8), relief="flat", padx=9, pady=9)
        self.hanoi_log.pack(fill="both", expand=True, padx=14, pady=(0,14))
        self.hanoi_reset()

    def hanoi_reset(self):
        n = max(1,min(8,int(self.disk_count.get())))
        self.disk_count.set(n)
        self.moves = solve_hanoi(n)
        self.move_index = 0
        self.rods = {"A":list(range(n,0,-1)), "B":[], "C":[]}
        self.hanoi_count_label.config(text=f"Move 0 / {len(self.moves)}")
        self.hanoi_explain.config(text=f"Start with {n} disks on rod A. The objective is to transfer the complete stack to rod C, using rod B as the helper.")
        self.hanoi_formula.config(text=f"Minimum moves = 2ⁿ − 1 = {2**n-1}")
        self.hanoi_log.delete("1.0","end")
        self.hanoi_log.insert("end","Move history will appear here.")
        self.draw_hanoi()

    def hanoi_next(self):
        if self.move_index >= len(self.moves):
            self.hanoi_explain.config(text="Completed! All disks have reached rod C using the minimum number of moves.")
            return
        source,target,disk = self.moves[self.move_index]
        moved = self.rods[source].pop()
        self.rods[target].append(moved)
        self.move_index += 1
        self.hanoi_count_label.config(text=f"Move {self.move_index} / {len(self.moves)}")
        self.hanoi_explain.config(text=f"Move disk {disk} from rod {source} to rod {target}. Recursion first solves the smaller stack, moves the largest remaining disk, then solves the smaller stack again.")
        self.hanoi_log.insert("end",f"\n{self.move_index:02}. Disk {disk}: {source} → {target}")
        self.hanoi_log.see("end")
        self.draw_hanoi()

    def hanoi_auto(self):
        if self.move_index >= len(self.moves):
            self.hanoi_reset()
        def step():
            if self.move_index < len(self.moves):
                self.hanoi_next()
                self.root.after(550,step)
        step()

    def draw_hanoi(self):
        c = self.hanoi_canvas
        c.delete("all")
        c.update_idletasks()
        w,h = max(c.winfo_width(),620),max(c.winfo_height(),440)
        base = h-55
        centers = [w*.2,w*.5,w*.8]
        colors = [BLUE,TEAL,PURPLE,ORANGE,RED,"#0EA5E9","#84CC16","#D946A6"]
        c.create_line(35,base,w-35,base,fill="#718096",width=4)
        for i,rod in enumerate(("A","B","C")):
            x = centers[i]
            c.create_line(x,base-220,x,base,fill="#A4B1C3",width=7)
            c.create_text(x,base+22,text=f"ROD {rod}",fill=NAVY,
                          font=("Segoe UI",9,"bold"))
            for level,disk in enumerate(self.rods[rod]):
                width = 38+disk*24
                y2 = base-level*25
                y1 = y2-22
                c.create_rectangle(x-width/2,y1,x+width/2,y2,
                                   fill=colors[(disk-1)%len(colors)],
                                   outline=WHITE,width=1)
                c.create_text(x,(y1+y2)/2,text=str(disk),
                              fill=WHITE,font=("Segoe UI",8,"bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = DSAExplorer(root)
    root.mainloop()
