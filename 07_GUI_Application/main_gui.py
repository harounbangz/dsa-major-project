
import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
import heapq

# =====================================================
# 1. GRAPH DATA
# =====================================================

GRAPH1 = {
    "A": {"D": 4},
    "B": {"D": 8, "C": 2},
    "C": {"B": 2, "E": 5, "J": 10},
    "D": {"A": 4, "B": 8, "F": 6, "G": 3,
          "H": 9, "K": 6},
    "E": {"C": 5, "H": 4, "I": 9, "J": 2},
    "F": {"D": 6, "G": 1, "K": 7},
    "G": {"D": 3, "F": 1, "K": 4},
    "H": {"D": 9, "E": 4, "I": 3, "K": 6},
    "I": {"E": 9, "H": 3, "J": 7},
    "J": {"C": 10, "E": 2, "I": 7, "L": 1},
    "K": {"D": 6, "F": 7, "G": 4, "H": 6},
    "L": {"J": 1}
}

GRAPH2 = {
    "A": {"B": 2, "D": 15, "I": 9},
    "B": {"A": 2, "C": 3, "D": 5, "E": 17},
    "C": {"B": 3, "E": 12, "F": 18},
    "D": {"A": 15, "B": 5, "E": 4, "G": 6},
    "E": {"B": 17, "C": 12, "D": 4,
          "F": 13, "G": 11, "H": 7},
    "F": {"C": 18, "E": 13, "H": 14},
    "G": {"D": 6, "E": 11, "H": 19,
          "I": 8, "J": 1},
    "H": {"E": 7, "F": 14, "G": 19, "J": 16},
    "I": {"A": 9, "G": 8, "J": 1},
    "J": {"G": 1, "H": 16, "I": 1}
}

# =====================================================
# 2. BINARY TREE
# =====================================================

class Node:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def build_tree(index=1):

    if index > 31:
        return None

    node = Node(index)
    node.left = build_tree(index * 2)
    node.right = build_tree(index * 2 + 1)

    return node

def preorder(root):

    if root is None:
        return []

    return (
        [root.data]
        + preorder(root.left)
        + preorder(root.right)
    )

def inorder(root):

    if root is None:
        return []

    return (
        inorder(root.left)
        + [root.data]
        + inorder(root.right)
    )

def postorder(root):

    if root is None:
        return []

    return (
        postorder(root.left)
        + postorder(root.right)
        + [root.data]
    )

def levelorder(root):

    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:

        node = queue.popleft()
        result.append(node.data)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return result

# =====================================================
# 3. HUFFMAN CODING
# =====================================================

class HuffmanNode:

    def __init__(self, symbol, frequency):
        self.symbol = symbol
        self.frequency = frequency
        self.left = None
        self.right = None

def build_huffman(frequencies):

    heap = []
    counter = 0

    for symbol, frequency in frequencies.items():

        node = HuffmanNode(symbol, frequency)

        heapq.heappush(
            heap,
            (frequency, counter, node)
        )

        counter += 1

    while len(heap) > 1:

        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)

        parent = HuffmanNode(
            None,
            freq1 + freq2
        )

        parent.left = left
        parent.right = right

        heapq.heappush(
            heap,
            (parent.frequency, counter, parent)
        )

        counter += 1

    root = heap[0][2]
    codes = {}

    def generate(node, code=""):

        if node.symbol is not None:
            codes[node.symbol] = code or "0"
            return

        generate(node.left, code + "0")
        generate(node.right, code + "1")

    generate(root)

    return codes

# =====================================================
# 4. DIJKSTRA'S ALGORITHM
# =====================================================

def dijkstra(graph, start):

    distances = {
        vertex: float("inf")
        for vertex in graph
    }

    previous = {
        vertex: None
        for vertex in graph
    }

    distances[start] = 0

    queue = [(0, start)]

    while queue:

        distance, current = heapq.heappop(queue)

        if distance > distances[current]:
            continue

        for neighbour, weight in graph[current].items():

            new_distance = distance + weight

            if new_distance < distances[neighbour]:

                distances[neighbour] = new_distance
                previous[neighbour] = current

                heapq.heappush(
                    queue,
                    (new_distance, neighbour)
                )

    return distances, previous

def reconstruct_path(previous, start, destination):

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if path[0] != start:
        return []

    return path

# =====================================================
# 5. PRIM'S ALGORITHM
# =====================================================

def prim(graph, start):

    visited = {start}
    queue = []

    edges = []
    total = 0

    for neighbour, weight in graph[start].items():

        heapq.heappush(
            queue,
            (weight, start, neighbour)
        )

    while queue and len(visited) < len(graph):

        weight, source, destination = heapq.heappop(queue)

        if destination in visited:
            continue

        visited.add(destination)
        edges.append((source, destination, weight))
        total += weight

        for neighbour, edge_weight in graph[destination].items():

            if neighbour not in visited:

                heapq.heappush(
                    queue,
                    (edge_weight, destination, neighbour)
                )

    if len(visited) != len(graph):
        return None, None

    return edges, total

# =====================================================
# 6. TOWER OF HANOI
# =====================================================

def hanoi(n, source, auxiliary, destination, moves):

    if n == 1:

        moves.append(
            f"Move disk 1 from {source} to {destination}"
        )

        return

    hanoi(
        n - 1,
        source,
        destination,
        auxiliary,
        moves
    )

    moves.append(
        f"Move disk {n} from {source} to {destination}"
    )

    hanoi(
        n - 1,
        auxiliary,
        source,
        destination,
        moves
    )

# =====================================================
# 7. MAIN GUI APPLICATION
# =====================================================

class DSAApplication:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "DSA Major Project - Algorithm System"
        )

        self.root.geometry("1100x750")
        self.root.minsize(850, 600)

        self.stack = []
        self.stack_capacity = 5

        self.setup_style()
        self.create_interface()

    # -------------------------------------------------
    # GUI STYLE
    # -------------------------------------------------

    def setup_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "TNotebook.Tab",
            padding=(15, 10),
            font=("Arial", 10, "bold")
        )

        style.configure(
            "TButton",
            padding=7,
            font=("Arial", 10)
        )

        style.configure(
            "TLabel",
            font=("Arial", 10)
        )

    # -------------------------------------------------
    # MAIN INTERFACE
    # -------------------------------------------------

    def create_interface(self):

        header = tk.Frame(
            self.root,
            bg="#172554",
            height=100
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="DATA STRUCTURES AND ALGORITHMS",
            bg="#172554",
            fg="white",
            font=("Arial", 19, "bold")
        ).pack(pady=(20, 5))

        tk.Label(
            header,
            text="MAJOR PROJECT - PYTHON GUI APPLICATION",
            bg="#172554",
            fg="#BFDBFE",
            font=("Arial", 10)
        ).pack()

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        self.stack_tab = ttk.Frame(self.notebook)
        self.tree_tab = ttk.Frame(self.notebook)
        self.huffman_tab = ttk.Frame(self.notebook)
        self.graph_tab = ttk.Frame(self.notebook)
        self.hanoi_tab = ttk.Frame(self.notebook)

        self.notebook.add(
            self.stack_tab,
            text="Stack"
        )

        self.notebook.add(
            self.tree_tab,
            text="Binary Trees"
        )

        self.notebook.add(
            self.huffman_tab,
            text="Huffman Coding"
        )

        self.notebook.add(
            self.graph_tab,
            text="Graph Algorithms"
        )

        self.notebook.add(
            self.hanoi_tab,
            text="Tower of Hanoi"
        )

        self.create_stack_tab()
        self.create_tree_tab()
        self.create_huffman_tab()
        self.create_graph_tab()
        self.create_hanoi_tab()

        footer = tk.Label(
            self.root,
            text="DSA Major Project | Python Implementation",
            bg="#172554",
            fg="white",
            pady=8
        )

        footer.pack(fill="x")

    # -------------------------------------------------
    # OUTPUT AREA HELPER
    # -------------------------------------------------

    def create_output(self, parent, height=16):

        output = tk.Text(
            parent,
            height=height,
            font=("Consolas", 11),
            wrap="word",
            padx=10,
            pady=10
        )

        output.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

        return output

    def show_output(self, output, content):

        output.config(state="normal")
        output.delete("1.0", tk.END)
        output.insert(tk.END, content)
        output.config(state="disabled")

    # =================================================
    # STACK TAB
    # =================================================

    def create_stack_tab(self):

        ttk.Label(
            self.stack_tab,
            text="STACK DATA STRUCTURE",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        controls = ttk.Frame(self.stack_tab)
        controls.pack(pady=10)

        self.stack_entry = ttk.Entry(
            controls,
            width=20,
            font=("Arial", 12)
        )

        self.stack_entry.grid(
            row=0,
            column=0,
            padx=5
        )

        ttk.Button(
            controls,
            text="Push",
            command=self.push
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            controls,
            text="Pop",
            command=self.pop
        ).grid(row=0, column=2, padx=5)

        ttk.Button(
            controls,
            text="Peek",
            command=self.peek
        ).grid(row=0, column=3, padx=5)

        ttk.Button(
            controls,
            text="Display",
            command=self.display_stack
        ).grid(row=0, column=4, padx=5)

        ttk.Button(
            controls,
            text="Clear",
            command=self.clear_stack
        ).grid(row=0, column=5, padx=5)

        self.stack_output = self.create_output(
            self.stack_tab
        )

        self.display_stack()

    def push(self):

        value = self.stack_entry.get().strip()

        if not value:
            messagebox.showwarning(
                "Input Required",
                "Please enter a value."
            )
            return

        if len(self.stack) >= self.stack_capacity:

            messagebox.showerror(
                "Stack Overflow",
                "The stack is full!"
            )

            return

        self.stack.append(value)
        self.stack_entry.delete(0, tk.END)

        self.display_stack()

    def pop(self):

        if not self.stack:

            messagebox.showerror(
                "Stack Underflow",
                "The stack is empty!"
            )

            return

        removed = self.stack.pop()

        messagebox.showinfo(
            "Pop Operation",
            f"Removed element: {removed}"
        )

        self.display_stack()

    def peek(self):

        if not self.stack:

            messagebox.showwarning(
                "Empty Stack",
                "There is no top element."
            )

            return

        messagebox.showinfo(
            "Peek Operation",
            f"Top element: {self.stack[-1]}"
        )

    def display_stack(self):

        lines = [
            "STACK DATA STRUCTURE",
            "=" * 35,
            f"Capacity: {self.stack_capacity}",
            f"Current size: {len(self.stack)}",
            "",
            "TOP"
        ]

        if self.stack:

            for item in reversed(self.stack):
                lines.append(f" | {item} |")
                lines.append(" --------")

        else:
            lines.append(" [ EMPTY STACK ]")

        lines.append("")
        lines.append("BOTTOM")

        self.show_output(
            self.stack_output,
            "\n".join(lines)
        )

    def clear_stack(self):

        self.stack.clear()
        self.display_stack()

    # =================================================
    # BINARY TREE TAB
    # =================================================

    def create_tree_tab(self):

        ttk.Label(
            self.tree_tab,
            text="BINARY TREE TRAVERSALS",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        controls = ttk.Frame(self.tree_tab)
        controls.pack(pady=10)

        buttons = [
            ("Pre-order", preorder),
            ("In-order", inorder),
            ("Post-order", postorder),
            ("Level-order", levelorder)
        ]

        self.tree_root = build_tree()

        for name, function in buttons:

            ttk.Button(
                controls,
                text=name,
                command=lambda f=function, n=name:
                self.run_traversal(f, n)
            ).pack(
                side="left",
                padx=5
            )

        self.tree_output = self.create_output(
            self.tree_tab
        )

        self.show_output(
            self.tree_output,
            "The binary tree contains 31 nodes.\n\n"
            "Select a traversal button to display the result."
        )

    def run_traversal(self, function, name):

        result = function(self.tree_root)

        content = (
            f"{name.upper()} TRAVERSAL\n"
            + "=" * 45
            + "\n\n"
            + " -> ".join(map(str, result))
            + f"\n\nTotal nodes visited: {len(result)}"
        )

        self.show_output(
            self.tree_output,
            content
        )

    # =================================================
    # HUFFMAN CODING TAB
    # =================================================

    def create_huffman_tab(self):

        ttk.Label(
            self.huffman_tab,
            text="HUFFMAN CODING",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        ttk.Label(
            self.huffman_tab,
            text="Provided symbol frequencies: a=2, b=4, c=8, d=16, e=16"
        ).pack(pady=5)

        ttk.Button(
            self.huffman_tab,
            text="Generate Huffman Codes",
            command=self.run_huffman
        ).pack(pady=10)

        self.huffman_output = self.create_output(
            self.huffman_tab
        )

    def run_huffman(self):

        frequencies = {
            "a": 2,
            "b": 4,
            "c": 8,
            "d": 16,
            "e": 16
        }

        codes = build_huffman(frequencies)

        total_bits = 0

        lines = [
            "HUFFMAN CODING RESULTS",
            "=" * 45,
            ""
        ]

        for symbol, frequency in frequencies.items():

            code = codes[symbol]
            bits = frequency * len(code)

            total_bits += bits

            lines.append(
                f"{symbol} | Frequency: {frequency} "
                f"| Code: {code} | Bits: {bits}"
            )

        lines.extend([
            "",
            "=" * 45,
            f"Total symbols: {sum(frequencies.values())}",
            f"Total encoded length: {total_bits} bits"
        ])

        self.show_output(
            self.huffman_output,
            "\n".join(lines)
        )

    # =================================================
    # GRAPH ALGORITHMS TAB
    # =================================================

    def create_graph_tab(self):

        ttk.Label(
            self.graph_tab,
            text="GRAPH ALGORITHMS",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        controls = ttk.Frame(self.graph_tab)
        controls.pack(pady=10)

        self.graph_choice = ttk.Combobox(
            controls,
            values=["Figure 1", "Figure 2"],
            state="readonly",
            width=15
        )

        self.graph_choice.current(0)

        self.graph_choice.grid(
            row=0,
            column=0,
            padx=5
        )

        ttk.Button(
            controls,
            text="Run Dijkstra",
            command=self.run_dijkstra
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            controls,
            text="Run Prim",
            command=self.run_prim
        ).grid(row=0, column=2, padx=5)

        self.graph_output = self.create_output(
            self.graph_tab
        )

        self.show_output(
            self.graph_output,
            "Select a graph and an algorithm to begin."
        )

    def selected_graph(self):

        if self.graph_choice.get() == "Figure 1":
            return GRAPH1

        return GRAPH2

    def run_dijkstra(self):

        graph = self.selected_graph()

        distances, previous = dijkstra(graph, "A")

        lines = [
            f"DIJKSTRA RESULTS - {self.graph_choice.get()}",
            "=" * 50,
            ""
        ]

        for vertex in graph:

            path = reconstruct_path(
                previous,
                "A",
                vertex
            )

            lines.append(
                f"A -> {vertex}: Cost = {distances[vertex]}, "
                f"Path = {' -> '.join(path)}"
            )

        if self.graph_choice.get() == "Figure 1":

            path = reconstruct_path(
                previous,
                "A",
                "L"
            )

            lines.extend([
                "",
                "SHORTEST PATH FROM A TO L",
                " -> ".join(path),
                f"Total cost: {distances['L']}"
            ])

        self.show_output(
            self.graph_output,
            "\n".join(lines)
        )

    def run_prim(self):

        graph = self.selected_graph()

        edges, total = prim(graph, "A")

        if edges is None:

            self.show_output(
                self.graph_output,
                "The graph is disconnected. "
                "A spanning tree cannot connect every vertex."
            )

            return

        lines = [
            f"PRIM'S MINIMUM SPANNING TREE - "
            f"{self.graph_choice.get()}",
            "=" * 50,
            ""
        ]

        for source, destination, weight in edges:

            lines.append(
                f"{source} -- {destination}: {weight}"
            )

        lines.extend([
            "",
            "=" * 50,
            f"Total MST cost: {total}",
            f"Number of selected edges: {len(edges)}"
        ])

        self.show_output(
            self.graph_output,
            "\n".join(lines)
        )

    # =================================================
    # TOWER OF HANOI TAB
    # =================================================

    def create_hanoi_tab(self):

        ttk.Label(
            self.hanoi_tab,
            text="TOWER OF HANOI",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        controls = ttk.Frame(self.hanoi_tab)
        controls.pack(pady=10)

        ttk.Label(
            controls,
            text="Enter number of disks:"
        ).grid(row=0, column=0, padx=5)

        self.disk_entry = ttk.Entry(
            controls,
            width=10
        )

        self.disk_entry.grid(
            row=0,
            column=1,
            padx=5
        )

        ttk.Button(
            controls,
            text="Solve Puzzle",
            command=self.run_hanoi
        ).grid(row=0, column=2, padx=5)

        self.hanoi_output = self.create_output(
            self.hanoi_tab
        )

    def run_hanoi(self):

        try:
            disks = int(self.disk_entry.get())

            if disks < 1 or disks > 10:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Enter a whole number between 1 and 10."
            )

            return

        moves = []

        hanoi(
            disks,
            "A",
            "B",
            "C",
            moves
        )

        lines = [
            "TOWER OF HANOI SOLUTION",
            "=" * 45,
            f"Number of disks: {disks}",
            "",
            "MOVEMENT STEPS:"
        ]

        for index, move in enumerate(moves, start=1):

            lines.append(f"{index}. {move}")

        lines.extend([
            "",
            "=" * 45,
            f"Total movements: {len(moves)}",
            f"Formula: 2^{disks} - 1"
        ])

        self.show_output(
            self.hanoi_output,
            "\n".join(lines)
        )

# =====================================================
# 8. START THE APPLICATION
# =====================================================

if __name__ == "__main__":

    window = tk.Tk()

    application = DSAApplication(window)

    window.mainloop()