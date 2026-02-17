import tkinter as tk
from tkinter import messagebox
from database.connection import get_connection


class EditEmployeeWindow:

    def __init__(self, root, emp_id):
        self.emp_id = emp_id
        self.win = tk.Toplevel(root)
        self.win.title("Edit Employee")
        self.win.geometry("400x500")

        self.load_data()

    def create_field(self, label, value):
        tk.Label(self.win, text=label).pack()
        entry = tk.Entry(self.win)
        entry.insert(0, value)
        entry.pack()
        return entry

    def load_data(self):

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT first_name, last_name, birth_date, type FROM employees WHERE id=?",
                    (self.emp_id,))
        data = cur.fetchone()

        if not data:
            messagebox.showerror("Error", "Employee not found")
            self.win.destroy()
            return

        self.emp_type = data[3]

        self.first_entry = self.create_field("First Name", data[0])
        self.last_entry = self.create_field("Last Name", data[1])
        self.birth_entry = self.create_field("Birth Date", data[2])

        conn.close()

        tk.Button(self.win, text="Update", command=self.update).pack(pady=20)

    def update(self):
        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                UPDATE employees
                SET first_name=?, last_name=?, birth_date=?
                WHERE id=?
            """, (
                self.first_entry.get(),
                self.last_entry.get(),
                self.birth_entry.get(),
                self.emp_id
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Updated successfully")
            self.win.destroy()

        except Exception as e:
            messagebox.showerror("Error", str(e))
