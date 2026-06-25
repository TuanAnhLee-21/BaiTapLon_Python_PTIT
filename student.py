from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, id, name):
        self.id = id
        self.name = name

    @abstractmethod
    def show_info(self):
        pass


class Student(Person):
    def __init__(self, id, name, class_name):
        super().__init__(id, name)
        self.class_name = class_name

    def show_info(self):
        print(f"Mã sinh viên: {self.id}")
        print(f"Tên sinh viên: {self.name}")
        print(f"Tên lớp: {self.class_name}")
