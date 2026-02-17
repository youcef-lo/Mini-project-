from abc import ABC, abstractmethod


class UnivEmployee(ABC):

    def __init__(self, emp_id, first_name, last_name, birth_date):
        self._id = emp_id
        self._first_name = first_name
        self._last_name = last_name
        self._birth_date = birth_date
        self._salary = 0.0

    def get_id(self):
        return self._id

    def get_first_name(self):
        return self._first_name

    def get_last_name(self):
        return self._last_name

    def get_birth_date(self):
        return self._birth_date

    def get_full_name(self):
        return f"{self._first_name} {self._last_name}"

    def get_salary(self):
        return self._salary

    @abstractmethod
    def get_info(self):
        pass
