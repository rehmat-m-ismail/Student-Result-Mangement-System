import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
import heapq

# ==========================================
# STUDENT RESULT MANAGEMENT SYSTEM
# ==========================================

DB_NAME = "student_results.db"

SUBJECTS = [
    "English",
    "Mathematics",
    "Programming",
    "Database",
    "Computer Networks"
]

PASS_MARKS = 40
MAX_MARKS = 100
TOTAL_MARKS = len(SUBJECTS) * MAX_MARKS  # 500

COLUMN_NAMES = [
    "roll_no", "name", "english", "mathematics", "programming",
    "database_marks", "computer_networks", "total", "percentage",
    "grade", "status"
]


# ==========================================
# DATABASE
# ==========================================

connection = sqlite3.connect(DB_NAME)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    english INTEGER,
    mathematics INTEGER,
    programming INTEGER,
    database_marks INTEGER,
    computer_networks INTEGER,
    total INTEGER,
    percentage REAL,
    grade TEXT,
    status TEXT
)
""")

connection.commit()


# ==========================================
# DSA: STACK
# ==========================================

class Stack:

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        return self.items[::-1]


# ==========================================
# DSA: QUEUE
# ==========================================

class Queue:

    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.popleft()

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        return list(self.items)


# ==========================================
# DSA: CIRCULAR QUEUE
# ==========================================

class CircularQueue:

    def __init__(self, capacity=5):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = -1
        self.rear = -1

    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front

    def enqueue(self, item):

        if self.is_full():
            return False

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.items[self.rear] = item

        return True

    def dequeue(self):

        if self.front == -1:
            return None

        item = self.items[self.front]
        self.items[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        return item

    def display(self):
        return self.items


# ==========================================
# DSA: LINKED LIST
# ==========================================

class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def clear(self):
        self.head = None

    def insert(self, data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def search(self, roll_no):

        current = self.head

        while current:
            if current.data["roll_no"] == roll_no:
                return current.data
            current = current.next

        return None

    def display(self):

        result = []
        current = self.head

        while current:
            result.append(current.data["roll_no"])
            current = current.next

        return result


# ==========================================
# DSA: BINARY SEARCH TREE
# ==========================================

class BSTNode:

    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:

    def __init__(self):
        self.root = None

    def clear(self):
        self.root = None

    def insert(self, key, data):
        self.root = self._insert(self.root, key, data)

    def _insert(self, root, key, data):

        if root is None:
            return BSTNode(key, data)

        if key < root.key:
            root.left = self._insert(root.left, key, data)

        elif key > root.key:
            root.right = self._insert(root.right, key, data)

        return root

    def search(self, key):

        current = self.root

        while current:

            if key == current.key:
                return current.data

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return None

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, root, result):

        if root:
            self._inorder(root.left, result)
            result.append(root.key)
            self._inorder(root.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, root, result):

        if root:
            result.append(root.key)
            self._preorder(root.left, result)
            self._preorder(root.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, root, result):

        if root:
            self._postorder(root.left, result)
            self._postorder(root.right, result)
            result.append(root.key)


# ==========================================
# DSA: GRAPH
# ==========================================

class Graph:

    def __init__(self):
        self.graph = {
            "English": ["Mathematics"],
            "Mathematics": ["Programming"],
            "Programming": ["Database"],
            "Database": ["Computer Networks"],
            "Computer Networks": []
        }

    def bfs(self, start):

        visited = []
        queue = deque([start])

        while queue:

            node = queue.popleft()

            if node not in visited:
                visited.append(node)

                for neighbour in self.graph.get(node, []):
                    if neighbour not in visited:
                        queue.append(neighbour)

        return visited

    def dfs(self, start):

        visited = []

        def visit(node):

            if node not in visited:
                visited.append(node)

                for neighbour in self.graph.get(node, []):
                    visit(neighbour)

        visit(start)
        return visited


# ==========================================
# DSA: HEAP
# ==========================================

def create_min_heap(students):

    heap = []

    for student in students:
        heapq.heappush(
            heap,
            (student["total"], student["roll_no"])
        )

    return heap


def create_max_heap(students):

    heap = []

    for student in students:
        heapq.heappush(
            heap,
            (-student["total"], student["roll_no"])
        )

    return heap


# ==========================================
# DSA: MERGE SORT (used for "Sort by Total")
# ==========================================

def merge_sort(items, key, reverse=False):

    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left = merge_sort(items[:mid], key, reverse)
    right = merge_sort(items[mid:], key, reverse)

    merged = []
    i = j = 0

    while i < len(left) and j < len(right):

        if reverse:
            take_left = key(left[i]) >= key(right[j])
        else:
            take_left = key(left[i]) <= key(right[j])

        if take_left:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


# ==========================================
# MAIN APPLICATION
# ==========================================

class StudentManagementSystem:

    def __init__(self, root):

        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1450x850")
        self.root.minsize(1100, 700)
        self.root.configure(bg="#101827")

        self.stack = Stack()
        self.queue = Queue()
        self.circular_queue = CircularQueue(5)
        self.linked_list = LinkedList()
        self.bst = BinarySearchTree()
        self.graph = Graph()

        self.students = []
        self.selected_roll = None
        self.sort_descending = True

        self.create_styles()
        self.create_interface()
        self.load_students()

    # ======================================
    # STYLES
    # ======================================

    def create_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1e293b",
            foreground="white",
            fieldbackground="#1e293b",
            rowheight=30,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Segoe UI", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563eb")]
        )

    # ======================================
    # INTERFACE
    # ======================================

    def create_interface(self):

        header = tk.Frame(
            self.root,
            bg="#172554",
            height=75
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="STUDENT RESULT MANAGEMENT SYSTEM",
            font=("Segoe UI", 22, "bold"),
            bg="#172554",
            fg="white"
        ).pack(pady=18)

        main = tk.Frame(
            self.root,
            bg="#101827"
        )
        main.pack(fill="both", expand=True, padx=15, pady=12)

        left = tk.Frame(
            main,
            bg="#1e293b",
            width=350
        )
        left.pack(side="left", fill="y", padx=(0, 12))
        left.pack_propagate(False)

        right = tk.Frame(
            main,
            bg="#101827"
        )
        right.pack(side="right", fill="both", expand=True)

        self.create_form(left)

        # FIX: DSA panel pehle bottom pe pack hota hai, warna expanding
        # table poori jagah le leti hai aur panel chhupa/dab jata hai.
        self.create_dsa_panel(right)
        self.create_table(right)

    # ======================================
    # STUDENT FORM
    # ======================================

    def create_form(self, parent):

        tk.Label(
            parent,
            text="STUDENT INFORMATION",
            font=("Segoe UI", 15, "bold"),
            bg="#1e293b",
            fg="#38bdf8"
        ).pack(pady=12)

        self.entries = {}

        fields = [
            "Roll Number",
            "Student Name"
        ] + SUBJECTS

        for field in fields:

            tk.Label(
                parent,
                text=field,
                bg="#1e293b",
                fg="white",
                font=("Segoe UI", 10)
            ).pack(anchor="w", padx=20, pady=(5, 2))

            entry = tk.Entry(
                parent,
                font=("Segoe UI", 11),
                bg="#334155",
                fg="white",
                insertbackground="white",
                relief="flat"
            )

            entry.pack(fill="x", padx=20, ipady=6)

            self.entries[field] = entry

        buttons = [
            ("ADD STUDENT", self.add_student, "#2563eb"),
            ("UPDATE STUDENT", self.update_student, "#0f766e"),
            ("DELETE STUDENT", self.delete_student, "#dc2626"),
            ("CLEAR FORM", self.clear_form, "#475569")
        ]

        for title, command, color in buttons:

            tk.Button(
                parent,
                text=title,
                command=command,
                bg=color,
                fg="white",
                activebackground=color,
                activeforeground="white",
                font=("Segoe UI", 10, "bold"),
                relief="flat",
                cursor="hand2"
            ).pack(fill="x", padx=20, pady=5, ipady=5)

    # ======================================
    # STUDENT TABLE
    # ======================================

    def create_table(self, parent):

        search_frame = tk.Frame(
            parent,
            bg="#101827"
        )
        search_frame.pack(fill="x", pady=(0, 10))

        tk.Label(
            search_frame,
            text="Search Roll Number:",
            bg="#101827",
            fg="white"
        ).pack(side="left")

        self.search_entry = tk.Entry(
            search_frame,
            font=("Segoe UI", 11),
            bg="#334155",
            fg="white",
            insertbackground="white"
        )
        self.search_entry.pack(side="left", padx=8, ipady=5)

        tk.Button(
            search_frame,
            text="LINEAR SEARCH",
            command=self.linear_search,
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2"
        ).pack(side="left", padx=3)

        tk.Button(
            search_frame,
            text="BINARY SEARCH",
            command=self.binary_search,
            bg="#0f766e",
            fg="white",
            relief="flat",
            cursor="hand2"
        ).pack(side="left", padx=3)

        tk.Button(
            search_frame,
            text="SORT BY TOTAL",
            command=self.sort_students,
            bg="#7c3aed",
            fg="white",
            relief="flat",
            cursor="hand2"
        ).pack(side="left", padx=3)

        tk.Button(
            search_frame,
            text="RESET",
            command=self.load_students,
            bg="#475569",
            fg="white",
            relief="flat",
            cursor="hand2"
        ).pack(side="left", padx=3)

        columns = (
            "roll",
            "name",
            "english",
            "math",
            "programming",
            "database",
            "network",
            "total",
            "percentage",
            "grade",
            "status"
        )

        table_frame = tk.Frame(parent, bg="#101827")
        table_frame.pack(fill="both", expand=True)

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = [
            "Roll No",
            "Name",
            "English",
            "Math",
            "Programming",
            "Database",
            "Networks",
            "Total",
            "Percentage",
            "Grade",
            "Status"
        ]

        widths = [
            85, 130, 65, 65, 85, 70, 75, 65, 85, 60, 75
        ]

        for column, heading, width in zip(
            columns, headings, widths
        ):

            self.table.heading(column, text=heading)
            self.table.column(
                column,
                width=width,
                anchor="center"
            )

        self.table.tag_configure("fail", foreground="#fca5a5")
        self.table.tag_configure("pass", foreground="#86efac")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.table.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

    # ======================================
    # DSA PANEL
    # ======================================

    def create_dsa_panel(self, parent):

        panel = tk.Frame(
            parent,
            bg="#1e293b"
        )
        panel.pack(side="bottom", fill="x", pady=10)

        tk.Label(
            panel,
            text="DSA OPERATIONS",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 14, "bold")
        ).pack(pady=7)

        buttons = [
            ("STACK PUSH", self.stack_push),
            ("STACK POP", self.stack_pop),
            ("QUEUE ENQUEUE", self.queue_enqueue),
            ("QUEUE DEQUEUE", self.queue_dequeue),
            ("CIRCULAR ENQUEUE", self.circular_enqueue),
            ("CIRCULAR DEQUEUE", self.circular_dequeue),
            ("LINKED LIST", self.show_linked_list),
            ("BST TRAVERSALS", self.show_bst),
            ("MIN HEAP", self.show_min_heap),
            ("MAX HEAP", self.show_max_heap),
            ("GRAPH BFS", self.graph_bfs),
            ("GRAPH DFS", self.graph_dfs)
        ]

        button_frame = tk.Frame(panel, bg="#1e293b")
        button_frame.pack(fill="x", padx=5)

        for index, (title, command) in enumerate(buttons):

            tk.Button(
                button_frame,
                text=title,
                command=command,
                bg="#334155",
                fg="white",
                activebackground="#2563eb",
                activeforeground="white",
                relief="flat",
                font=("Segoe UI", 9, "bold"),
                cursor="hand2"
            ).grid(
                row=index // 6,
                column=index % 6,
                padx=4,
                pady=5,
                sticky="ew"
            )

        for column in range(6):
            button_frame.columnconfigure(column, weight=1)

        text_frame = tk.Frame(panel, bg="#1e293b")
        text_frame.pack(fill="x", padx=10, pady=8)

        self.explanation = tk.Text(
            text_frame,
            height=8,
            bg="#0f172a",
            fg="#a7f3d0",
            font=("Consolas", 10),
            wrap="word",
            relief="flat"
        )

        log_scroll = ttk.Scrollbar(
            text_frame,
            orient="vertical",
            command=self.explanation.yview
        )
        self.explanation.configure(yscrollcommand=log_scroll.set)

        self.explanation.pack(side="left", fill="x", expand=True)
        log_scroll.pack(side="right", fill="y")

        self.log(
            "SYSTEM READY\n"
            "Add student records to begin DSA operations."
        )

    # ======================================
    # EXPLANATION LOG
    # ======================================

    def log(self, message):

        self.explanation.insert("end", message + "\n\n")
        self.explanation.see("end")

    # ======================================
    # RESULT CALCULATION
    # ======================================

    def calculate_result(self, marks):

        total = sum(marks)
        percentage = (total / TOTAL_MARKS) * 100

        if percentage >= 80:
            grade = "A+"
        elif percentage >= 70:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 50:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "F"

        if all(mark >= PASS_MARKS for mark in marks):
            status = "PASS"
        else:
            status = "FAIL"
            # FIX: agar kisi subject me fail hai to grade F honi chahiye
            grade = "F"

        return total, percentage, grade, status

    # ======================================
    # GET FORM DATA
    # ======================================

    def get_form_data(self):

        roll = self.entries["Roll Number"].get().strip()
        name = self.entries["Student Name"].get().strip()

        if not roll or not name:
            messagebox.showwarning(
                "Missing Information",
                "Enter roll number and student name."
            )
            return None

        try:

            marks = [
                int(self.entries[subject].get().strip())
                for subject in SUBJECTS
            ]

            for mark in marks:

                if mark < 0 or mark > MAX_MARKS:
                    raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Marks",
                "Enter whole-number marks between 0 and 100."
            )
            return None

        total, percentage, grade, status = (
            self.calculate_result(marks)
        )

        # Order: roll, name, 5 marks, total, percentage, grade, status
        return (
            roll,
            name,
            *marks,
            total,
            round(percentage, 2),
            grade,
            status
        )

    # ======================================
    # LOAD / REFRESH
    # ======================================

    def load_students(self):

        cursor.execute(
            "SELECT * FROM students ORDER BY roll_no"
        )

        rows = cursor.fetchall()

        self.students = [
            dict(zip(COLUMN_NAMES, row)) for row in rows
        ]

        # Rebuild linked list and BST from database
        self.linked_list.clear()
        self.bst.clear()

        for student in self.students:
            self.linked_list.insert(student)
            self.bst.insert(student["roll_no"], student)

        self.refresh_table(self.students)

    def refresh_table(self, students):

        self.table.delete(*self.table.get_children())

        for s in students:

            # FIX: iid = roll_no, kyunke Treeview values ko int bana deta
            # hai ("001" -> 1). iid string hi rehti hai.
            self.table.insert(
                "",
                "end",
                iid=s["roll_no"],
                values=(
                    s["roll_no"],
                    s["name"],
                    s["english"],
                    s["mathematics"],
                    s["programming"],
                    s["database_marks"],
                    s["computer_networks"],
                    s["total"],
                    f"{s['percentage']:.1f}%",
                    s["grade"],
                    s["status"]
                ),
                tags=("pass" if s["status"] == "PASS" else "fail",)
            )

    def find_student(self, roll):

        for s in self.students:
            if s["roll_no"] == roll:
                return s

        return None

    # ======================================
    # ADD STUDENT
    # ======================================

    def add_student(self):

        data = self.get_form_data()

        if not data:
            return

        try:

            cursor.execute("""
            INSERT INTO students VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """, data)

            connection.commit()

            self.stack.push(data[0])

            self.load_students()

            # FIX: total index 7 hai (pehle data[8] tha jo percentage hai)
            self.log(
                f"STUDENT ADDED\n"
                f"Roll Number: {data[0]}\n"
                f"Name: {data[1]}\n"
                f"Total Marks: {data[7]}\n"
                f"Stack PUSH: {data[0]} added to stack.\n"
                f"Database: Record saved successfully."
            )

            messagebox.showinfo(
                "Success",
                "Student added successfully."
            )

            self.clear_form()

        except sqlite3.IntegrityError:

            messagebox.showerror(
                "Duplicate Roll Number",
                "A student with this roll number already exists."
            )

    # ======================================
    # UPDATE STUDENT
    # ======================================

    def update_student(self):

        if not self.selected_roll:
            messagebox.showwarning(
                "No Selection",
                "Select a student from the table first."
            )
            return

        data = self.get_form_data()

        if not data:
            return

        if data[0] != self.selected_roll:
            messagebox.showwarning(
                "Roll Number Locked",
                "Roll number cannot be changed. "
                "Delete and add a new student instead."
            )
            return

        cursor.execute("""
        UPDATE students SET
            name = ?, english = ?, mathematics = ?, programming = ?,
            database_marks = ?, computer_networks = ?,
            total = ?, percentage = ?, grade = ?, status = ?
        WHERE roll_no = ?
        """, (*data[1:], data[0]))

        connection.commit()

        self.load_students()

        self.log(
            f"STUDENT UPDATED\n"
            f"Roll Number: {data[0]}\n"
            f"New Total: {data[7]}  Grade: {data[9]}  "
            f"Status: {data[10]}"
        )

        messagebox.showinfo(
            "Success",
            "Student updated successfully."
        )

        self.clear_form()

    # ======================================
    # DELETE STUDENT
    # ======================================

    def delete_student(self):

        if not self.selected_roll:
            messagebox.showwarning(
                "No Selection",
                "Select a student from the table first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete student {self.selected_roll}?"
        )

        if not confirm:
            return

        roll = self.selected_roll

        cursor.execute(
            "DELETE FROM students WHERE roll_no = ?",
            (roll,)
        )
        connection.commit()

        self.load_students()

        self.log(
            f"STUDENT DELETED\n"
            f"Roll Number: {roll}\n"
            f"Database: Record removed.\n"
            f"Linked List and BST rebuilt."
        )

        self.clear_form()

    # ======================================
    # FORM HELPERS
    # ======================================

    def clear_form(self):

        for entry in self.entries.values():
            entry.delete(0, "end")

        self.selected_roll = None

        if self.table.selection():
            self.table.selection_remove(self.table.selection())

    def select_student(self, event=None):

        selection = self.table.selection()

        if not selection:
            return

        roll = selection[0]  # iid = roll_no (string)
        student = self.find_student(roll)

        if not student:
            return

        self.selected_roll = roll

        values = {
            "Roll Number": student["roll_no"],
            "Student Name": student["name"],
            "English": student["english"],
            "Mathematics": student["mathematics"],
            "Programming": student["programming"],
            "Database": student["database_marks"],
            "Computer Networks": student["computer_networks"]
        }

        for field, value in values.items():
            self.entries[field].delete(0, "end")
            self.entries[field].insert(0, str(value))

    # ======================================
    # SEARCH AND SORT
    # ======================================

    def show_student_in_table(self, roll):

        self.table.selection_set(roll)
        self.table.focus(roll)
        self.table.see(roll)

    def linear_search(self):

        roll = self.search_entry.get().strip()

        if not roll:
            messagebox.showwarning(
                "Search", "Enter a roll number to search."
            )
            return

        steps = 0
        found = None

        for student in self.students:
            steps += 1
            if student["roll_no"] == roll:
                found = student
                break

        if found:
            self.show_student_in_table(roll)
            self.log(
                f"LINEAR SEARCH\n"
                f"Roll {roll} found: {found['name']}\n"
                f"Comparisons: {steps}\n"
                f"Time Complexity: O(n)"
            )
        else:
            self.log(
                f"LINEAR SEARCH\n"
                f"Roll {roll} not found after {steps} comparisons.\n"
                f"Time Complexity: O(n)"
            )
            messagebox.showinfo("Not Found", "Student not found.")

    def binary_search(self):

        roll = self.search_entry.get().strip()

        if not roll:
            messagebox.showwarning(
                "Search", "Enter a roll number to search."
            )
            return

        # Binary search ke liye list sorted honi chahiye
        sorted_list = sorted(
            self.students, key=lambda s: s["roll_no"]
        )

        low, high = 0, len(sorted_list) - 1
        steps = 0
        found = None

        while low <= high:

            steps += 1
            mid = (low + high) // 2
            current = sorted_list[mid]["roll_no"]

            if current == roll:
                found = sorted_list[mid]
                break
            elif roll < current:
                high = mid - 1
            else:
                low = mid + 1

        if found:
            self.show_student_in_table(roll)
            self.log(
                f"BINARY SEARCH\n"
                f"Roll {roll} found: {found['name']}\n"
                f"Steps: {steps}\n"
                f"List sorted by roll number first.\n"
                f"Time Complexity: O(log n)"
            )
        else:
            self.log(
                f"BINARY SEARCH\n"
                f"Roll {roll} not found after {steps} steps.\n"
                f"Time Complexity: O(log n)"
            )
            messagebox.showinfo("Not Found", "Student not found.")

    def sort_students(self):

        if not self.students:
            messagebox.showinfo("Sort", "No students to sort.")
            return

        sorted_students = merge_sort(
            self.students,
            key=lambda s: s["total"],
            reverse=self.sort_descending
        )

        self.refresh_table(sorted_students)

        order = "highest to lowest" if self.sort_descending \
            else "lowest to highest"

        self.log(
            f"MERGE SORT\n"
            f"Students sorted by total marks ({order}).\n"
            f"Time Complexity: O(n log n)"
        )

        self.sort_descending = not self.sort_descending

    # ======================================
    # DSA HELPERS
    # ======================================

    def get_target_roll(self):

        candidates = [
            self.selected_roll,
            self.entries["Roll Number"].get().strip(),
            self.search_entry.get().strip()
        ]

        for roll in candidates:
            if roll and self.find_student(roll):
                return roll

        messagebox.showwarning(
            "No Student",
            "Select a student (or type an existing roll number) first."
        )
        return None

    # ======================================
    # STACK
    # ======================================

    def stack_push(self):

        roll = self.get_target_roll()

        if not roll:
            return

        self.stack.push(roll)

        self.log(
            f"STACK PUSH\n"
            f"Pushed: {roll}\n"
            f"Stack (top first): {self.stack.display()}\n"
            f"Rule: LIFO (Last In, First Out)"
        )

    def stack_pop(self):

        item = self.stack.pop()

        if item is None:
            self.log("STACK POP\nStack is empty (underflow).")
            return

        self.log(
            f"STACK POP\n"
            f"Popped: {item}\n"
            f"Stack (top first): {self.stack.display()}\n"
            f"Rule: LIFO (Last In, First Out)"
        )

    # ======================================
    # QUEUE
    # ======================================

    def queue_enqueue(self):

        roll = self.get_target_roll()

        if not roll:
            return

        self.queue.enqueue(roll)

        self.log(
            f"QUEUE ENQUEUE\n"
            f"Added to rear: {roll}\n"
            f"Queue (front to rear): {self.queue.display()}\n"
            f"Rule: FIFO (First In, First Out)"
        )

    def queue_dequeue(self):

        item = self.queue.dequeue()

        if item is None:
            self.log("QUEUE DEQUEUE\nQueue is empty (underflow).")
            return

        self.log(
            f"QUEUE DEQUEUE\n"
            f"Removed from front: {item}\n"
            f"Queue (front to rear): {self.queue.display()}\n"
            f"Rule: FIFO (First In, First Out)"
        )

    # ======================================
    # CIRCULAR QUEUE
    # ======================================

    def circular_enqueue(self):

        roll = self.get_target_roll()

        if not roll:
            return

        if self.circular_queue.enqueue(roll):
            self.log(
                f"CIRCULAR ENQUEUE\n"
                f"Added: {roll}\n"
                f"Slots: {self.circular_queue.display()}\n"
                f"Front: {self.circular_queue.front}  "
                f"Rear: {self.circular_queue.rear}"
            )
        else:
            self.log(
                f"CIRCULAR ENQUEUE\n"
                f"Queue is full (capacity "
                f"{self.circular_queue.capacity}). Dequeue first."
            )

    def circular_dequeue(self):

        item = self.circular_queue.dequeue()

        if item is None:
            self.log("CIRCULAR DEQUEUE\nCircular queue is empty.")
            return

        self.log(
            f"CIRCULAR DEQUEUE\n"
            f"Removed: {item}\n"
            f"Slots: {self.circular_queue.display()}\n"
            f"Front: {self.circular_queue.front}  "
            f"Rear: {self.circular_queue.rear}"
        )

    # ======================================
    # LINKED LIST / BST
    # ======================================

    def show_linked_list(self):

        items = self.linked_list.display()

        if not items:
            self.log("LINKED LIST\nList is empty.")
            return

        chain = " -> ".join(items) + " -> None"

        self.log(
            f"LINKED LIST\n"
            f"{chain}\n"
            f"Nodes: {len(items)}"
        )

    def show_bst(self):

        if self.bst.root is None:
            self.log("BST TRAVERSALS\nTree is empty.")
            return

        self.log(
            f"BST TRAVERSALS (key = roll number)\n"
            f"Inorder   (L, Root, R): {self.bst.inorder()}\n"
            f"Preorder  (Root, L, R): {self.bst.preorder()}\n"
            f"Postorder (L, R, Root): {self.bst.postorder()}"
        )

    # ======================================
    # HEAPS
    # ======================================

    def show_min_heap(self):

        if not self.students:
            self.log("MIN HEAP\nNo students available.")
            return

        heap = create_min_heap(self.students)
        order = []

        while heap:
            total, roll = heapq.heappop(heap)
            order.append(f"{roll}({total})")

        self.log(
            f"MIN HEAP (lowest total first)\n"
            f"Lowest scorer: {order[0]}\n"
            f"Extraction order: {', '.join(order)}"
        )

    def show_max_heap(self):

        if not self.students:
            self.log("MAX HEAP\nNo students available.")
            return

        heap = create_max_heap(self.students)
        order = []

        while heap:
            neg_total, roll = heapq.heappop(heap)
            order.append(f"{roll}({-neg_total})")

        self.log(
            f"MAX HEAP (highest total first)\n"
            f"Topper: {order[0]}\n"
            f"Extraction order: {', '.join(order)}"
        )

    # ======================================
    # GRAPH
    # ======================================

    def graph_bfs(self):

        result = self.graph.bfs("English")

        self.log(
            f"GRAPH BFS (subject order from English)\n"
            f"{' -> '.join(result)}"
        )

    def graph_dfs(self):

        result = self.graph.dfs("English")

        self.log(
            f"GRAPH DFS (subject order from English)\n"
            f"{' -> '.join(result)}"
        )


# ==========================================
# RUN
# ==========================================

def main():

    root = tk.Tk()
    app = StudentManagementSystem(root)

    def on_close():
        connection.close()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)
    root.mainloop()


if __name__ == "__main__":
    main()
