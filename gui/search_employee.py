import tkinter as tk
from tkinter import ttk, messagebox
from database.connection import get_connection
from gui.edit_employee import EditEmployeeWindow


class SearchEmployeeWindow:

    def __init__(self, root):
        self.root = root
        self.win = tk.Toplevel(root)
        self.win.title("Search Employee")
        self.win.geometry("900x500")
        self.win.configure(bg="#f4f6f7")

        self.setup_ui()

    # ================= UI =================
    def setup_ui(self):

        # ===== Top Search Bar =====
        top_frame = tk.Frame(self.win, bg="#f4f6f7")
        top_frame.pack(pady=10)

        tk.Label(top_frame,
                 text="Search by ID or Name:",
                 font=("Segoe UI", 11),
                 bg="#f4f6f7").pack(side="left", padx=5)

        self.search_entry = tk.Entry(top_frame, width=30)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(top_frame,
                  text="Search",
                  command=self.search).pack(side="left", padx=5)

        # ===== Table =====
        columns = ("ID", "First", "Last", "Type")

        self.table = ttk.Treeview(self.win,
                                  columns=columns,
                                  show="headings")

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=150, anchor="center")

        self.table.pack(fill="both", expand=True, padx=20, pady=10)

        # ===== Bottom Buttons =====
        bottom_frame = tk.Frame(self.win, bg="#f4f6f7")
        bottom_frame.pack(pady=10)

        tk.Button(bottom_frame,
                  text="Edit",
                  width=10,
                  command=self.edit_employee).pack(side="left", padx=10)

        tk.Button(bottom_frame,
                  text="Delete",
                  width=10,
                  command=self.delete_employee).pack(side="left", padx=10)

    # ================= SEARCH =================
    def search(self):

        for item in self.table.get_children():
            self.table.delete(item)

        value = self.search_entry.get().strip()

        conn = get_connection()
        cur = conn.cursor()

        if value.isdigit():
            cur.execute("""
                SELECT id, first_name, last_name, type
                FROM employees
                WHERE id=?
            """, (int(value),))
        else:
            cur.execute("""
                SELECT id, first_name, last_name, type
                FROM employees
                WHERE first_name LIKE ? OR last_name LIKE ?
            """, (f"%{value}%", f"%{value}%"))

        rows = cur.fetchall()
        conn.close()

        if not rows:
            messagebox.showinfo("Info", "No results found")
            return

        for row in rows:
            self.table.insert("", "end", values=row)

    # ================= EDIT =================
    def edit_employee(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select an employee")
            return

        emp_id = self.table.item(selected[0])["values"][0]

        win = EditEmployeeWindow(self.root, emp_id)
        self.root.wait_window(win.win)

        self.search()

    # ================= DELETE =================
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

        self.search()
        messagebox.showinfo("Success", "Deleted successfully")
