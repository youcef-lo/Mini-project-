from models.employee import UnivEmployee


class UnivAdministrator(UnivEmployee):

    def __init__(self, emp_id, first_name, last_name, birth_date, job_title):
        super().__init__(emp_id, first_name, last_name, birth_date)
        self._job_title = job_title
        self._salary = 70000

    def get_job_title(self):
        return self._job_title

    def get_info(self):
        return f"Administrator {self.get_full_name()} - {self._job_title}"
