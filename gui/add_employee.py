import tkinter as tk
from tkinter import messagebox,ttk
from database.repository import EmployeeRepository
from models.professor import UnivProfessor
from models.administrator import UnivAdministrator


class AddEmployeeWindow:

    def __init__(self, root, emp_type):
        self.emp_type = emp_type
        self.win = tk.Toplevel(root)
        self.win.title(f"Add {emp_type}")
        self.win.geometry("450x650")
        self.win.configure(bg="#f4f6f7")

        self.create_form()

    def create_form(self):

        container = tk.Frame(self.win, bg="#f4f6f7")
        container.pack(pady=10)

        # ===== TITLE =====
        tk.Label(container,
                 text=f"Add {self.emp_type}",
                 font=("Segoe UI", 20, "bold"),
                 bg="#f4f6f7").pack(pady=5)

        # ===== COMMON FIELDS =====
        self.id_entry = self.create_field(container, "ID")
        self.first_entry = self.create_field(container, "First Name")
        self.last_entry = self.create_field(container, "Last Name")
        self.birth_entry = self.create_field(container, "Birth Date (YYYY-MM-DD)")

        # ===== PROFESSOR FIELDS =====
        if self.emp_type == "Professor":

            self.rank_entry = self.create_combobox(
                container,
                "Rank",
                ["Professor", "Doctor", "Magister"]
            )


            # rank = ["Professor", "Doctor", "Magister"]
            # self.rank_entry = ttk.Combobox(container, values=rank)
            # self.rank_entry.set("Select a rank")  # قيمة افتراضية
            # self.rank_entry.pack(pady=20)

            self.specialty_entry = self.create_combobox(
                container,
                "Specialty",
                ["Math", "Computer Science"]
            )


            self.courses_entry = self.create_field(
                container,
                "Courses (comma separated)"
            )

            self.admin_entry = self.create_field(
                container,
                "Admin Position (optional)"
            )

        # ===== ADMINISTRATOR FIELDS =====
        else:
            self.job_entry = self.create_field(
                container,
                "Job Title"
            )

        # ===== SAVE BUTTON =====
        tk.Button(container,
                  text="Save",
                  font=("Segoe UI", 11),
                  width=15,
                  command=self.save).pack(pady=10)

    def create_field(self, parent, label_text):
        tk.Label(parent,
                 text=label_text,
                 font=("Segoe UI", 11),
                 bg="#f4f6f7").pack(pady=5)

        entry = tk.Entry(parent, width=35)
        entry.pack(pady=5)
        return entry

    def create_combobox(self, parent, label_text, values):
        tk.Label(parent,
                text=label_text,
                font=("Segoe UI", 11),
                bg="#f4f6f7").pack(pady=5)

        combo = ttk.Combobox(
            parent,
            values=values,
            state="readonly",
            width=32
        )
        combo.pack(pady=5)
        combo.current(0)  # default value
        return combo


    # ================= SAVE =================
    def save(self):
        try:
            emp_id = int(self.id_entry.get())
            first = self.first_entry.get().strip()
            last = self.last_entry.get().strip()
            birth = self.birth_entry.get().strip()

            if not first or not last:
                messagebox.showerror("Error", "Name fields cannot be empty")
                return

            if self.emp_type == "Professor":

                rank = self.rank_entry.get().strip()
                specialty = self.specialty_entry.get().strip()
                courses = self.courses_entry.get().strip()
                admin_pos = self.admin_entry.get().strip()

                employee = UnivProfessor(
                    emp_id,
                    first,
                    last,
                    birth,
                    specialty,
                    rank,
                    courses,
                    admin_pos
                )

            else:
                job = self.job_entry.get().strip()

                employee = UnivAdministrator(
                    emp_id,
                    first,
                    last,
                    birth,
                    job
                )

            EmployeeRepository.add_employee(employee)

            messagebox.showinfo("Success", "Employee added successfully")
            self.win.destroy()

        except ValueError:
            messagebox.showerror("Error", "ID must be a number")
        except Exception as e:
            messagebox.showerror("Error", str(e))
