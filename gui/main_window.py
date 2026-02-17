import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from database.connection import get_connection
from gui.add_employee import AddEmployeeWindow
from gui.edit_employee import EditEmployeeWindow
from gui.search_employee import SearchEmployeeWindow


class MainWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("Personnel Management System")
        self.root.geometry("1000x600")
        self.root.configure(bg="#ecf0f1")

        self.setup_ui()
        self.load_employees()   # ← هذه موجودة الآن

    # ================= UI =================
    def setup_ui(self):

        style = ttk.Style()
        style.theme_use("clam")

        base_path = Path(__file__).resolve().parent.parent / "assets"

        self.logo = tk.PhotoImage(file=base_path / "logo.png")
        self.icon_add = tk.PhotoImage(file=base_path / "add.png")
        self.icon_edit = tk.PhotoImage(file=base_path / "edit.png")
        self.icon_search = tk.PhotoImage(file=base_path / "search.png")
        self.icon_delete = tk.PhotoImage(file=base_path / "delete.png")

        header = tk.Frame(self.root, bg="#2c3e50", pady=10)
        header.pack(fill="x")

        tk.Label(header, image=self.logo, bg="#2c3e50").pack(side="left", padx=15)
        tk.Label(header,
                 text="University Personnel Management System",
                 bg="#2c3e50",
                 fg="white",
                 font=("Segoe UI", 20, "bold")
                 ).pack(side="left")

        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(main_frame, bg="#34495e", width=220)
        self.sidebar.pack(side="left", fill="y")

        self.content = tk.Frame(main_frame, bg="white")
        self.content.pack(side="right", fill="both", expand=True)

        ttk.Button(self.sidebar, text=" Add Professor",
                   image=self.icon_add, compound="left",
                   command=self.add_professor).pack(fill="x", padx=15, pady=6)

        ttk.Button(self.sidebar, text=" Add Administrator",
                   image=self.icon_add, compound="left",
                   command=self.add_administrator).pack(fill="x", padx=15, pady=6)

        ttk.Button(self.sidebar, text=" Edit",
                   image=self.icon_edit, compound="left",
                   command=self.edit_employee).pack(fill="x", padx=15, pady=6)

        ttk.Button(self.sidebar, text=" Search",
                   image=self.icon_search, compound="left",
                   command=self.search_employee).pack(fill="x", padx=15, pady=6)

        ttk.Button(self.sidebar, text=" Delete",
                   image=self.icon_delete, compound="left",
                   command=self.delete_employee).pack(fill="x", padx=15, pady=6)

        columns = ("ID", "Full Name", "rank", "Salary")
        self.table = ttk.Treeview(self.content,
                                  columns=columns,
                                  show="headings")

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, anchor="center", width=150)

        self.table.pack(fill="both", expand=True, padx=20, pady=10)

    # ================= LOAD DATA =================
    def load_employees(self):

        for item in self.table.get_children():
            self.table.delete(item)

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
                        SELECT 
                        e.id,
                        e.first_name,
                        e.last_name,
                        e.type,
                        e.salary
                    FROM employees e
                    INNER JOIN administrators a
                    ON e.id = a.emp_id;
                """)
        rows = cur.fetchall()

        for row in rows:
            self.table.insert("", "end",
                              values=(row[0],
                                      f"{row[1]} {row[2]}",
                                      row[3],
                                      row[4]))

        cur.execute("""
                SELECT 
                e.id,
                e.first_name,
                e.last_name,
                p.rank,
                e.salary
            FROM employees e
            INNER JOIN professors p
            ON e.id = p.emp_id;
        """)

        rows = cur.fetchall()

        for row in rows:
            self.table.insert("", "end",
                              values=(row[0],
                                      f"{row[1]} {row[2]}",
                                      row[3],
                                      row[4]))

        conn.close()

    # ================= BUTTON ACTIONS =================
    def add_professor(self):
        win = AddEmployeeWindow(self.root, "Professor")
        self.root.wait_window(win.win)
        self.load_employees()

    def add_administrator(self):
        win = AddEmployeeWindow(self.root, "Administrator")
        self.root.wait_window(win.win)
        self.load_employees()

    def edit_employee(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select an employee")
            return

        emp_id = self.table.item(selected[0])["values"][0]
        win = EditEmployeeWindow(self.root, emp_id)
        self.root.wait_window(win.win)
        self.load_employees()

    def search_employee(self):
        SearchEmployeeWindow(self.root)

    def delete_employee(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select an employee")
            return

        emp_id = self.table.item(selected[0])["values"][0]

        if not messagebox.askyesno("Confirm", "Delete this employee?"):
            return

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM employees WHERE id=?", (emp_id,))
        conn.commit()
        conn.close()

        self.load_employees()
        messagebox.showinfo("Success", "Deleted successfully")
