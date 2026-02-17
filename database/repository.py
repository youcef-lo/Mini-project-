from database.connection import get_connection
from models import professor
from models.professor import UnivProfessor
from models.administrator import UnivAdministrator


class EmployeeRepository:

    @staticmethod
    def add_employee(employee):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO employees (id, first_name, last_name, birth_date, type, salary)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            employee.get_id(),
            employee.get_first_name(),
            employee.get_last_name(),
            employee.get_birth_date(),
            employee.__class__.__name__,
            employee.get_salary()
        ))

        if isinstance(employee, UnivProfessor):
            cur.execute("""
                INSERT INTO professors (emp_id, specialty, rank, courses, admin_position)
                VALUES (?, ?, ?, ?, ?)
            """, (
                employee.get_id(),
                employee.get_specialty(),
                employee.get_rank(),
                employee.get_courses(),
                employee.get_admin_position()
            ))

        elif isinstance(employee, UnivAdministrator):
            cur.execute("""
                INSERT INTO administrators (emp_id, job_title)
                VALUES (?, ?)
            """, (
                employee.get_id(),
                employee.get_job_title()
            ))

        conn.commit()
        conn.close()
