from models.employee import UnivEmployee


class UnivProfessor(UnivEmployee):

    def __init__(self, emp_id, first_name, last_name, birth_date,
                 specialty, rank, courses="", admin_position=""):
        super().__init__(emp_id, first_name, last_name, birth_date)

        self._specialty = specialty
        self._rank = rank
        self._courses = courses
        self._admin_position = admin_position

        self.set_salary_by_rank()

    def set_salary_by_rank(self):
        if self._rank == "Professor":
            self._salary = 150000
        elif self._rank == "Doctor":
            self._salary = 120000
        else:
            self._salary = 100000

    def get_rank(self):
        return self._rank

    def get_specialty(self):
        return self._specialty

    def get_courses(self):
        return self._courses

    def get_admin_position(self):
        return self._admin_position

    def get_info(self):
        return f"Professor {self.get_full_name()} ({self._rank})"
