from abc import ABC, abstractmethod

# Tạo class mẫu để làm Abstraction
class Entity(ABC):
    @abstractmethod
    def show_info(self):
        pass


class Book(Entity):
    def __init__(self, id, title, author, quantity):
        self.id = id
        self.title = title
        self.author = author
        self.__quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    def show_info(self):
        print(f"Mã sách: {self.id}")
        print(f"Tên sách: {self.title}")
        print(f"Tác giả: {self.author}")
        print(f"Số lượng: {self.quantity}")

    def decrease_quantity(self):
        if self.__quantity > 0:
            self.__quantity -= 1

    def increase_quantity(self):
        self.__quantity += 1