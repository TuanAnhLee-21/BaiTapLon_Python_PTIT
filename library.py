from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books    = []
        self.students = []

    # ===================== HELPER =====================

    def print_book_table(self, book_list):
        col_name   = max(max(len(b.title)  for b in book_list), len("Tên sách"))
        col_author = max(max(len(b.author) for b in book_list), len("Tác giả"))

        header = f'{"Mã Sách":<7} | {"Tên sách":<{col_name}} | {"Tác giả":<{col_author}} | {"Số lượng":^8}'
        sep = "-" * len(header)
        print(sep)
        print(header)
        print(sep)
        for b in book_list:
            print(f'{b.id:<7} | {b.title:<{col_name}} | {b.author:<{col_author}} | {b.quantity:^8}')
        print(sep)

    def print_student_table(self, student_list):
        col_name  = max(max(len(s.name)       for s in student_list), len("Họ tên"))
        col_class = max(max(len(s.class_name) for s in student_list), len("Lớp"))

        header = f'{"Mã SV":<8} | {"Họ tên":<{col_name}} | {"Lớp":<{col_class}}'
        sep = "-" * len(header)
        print(sep)
        print(header)
        print(sep)
        for s in student_list:
            print(f'{s.id:<8} | {s.name:<{col_name}} | {s.class_name:<{col_class}}')
        print(sep)

    # ===================== BOOK =====================

    def add_book(self):
        while True:
            id = input("Nhập mã sách: ").strip()
            if not id:
                print("Mã sách không được để trống!")
            elif any(b.id.lower() == id.lower() for b in self.books):
                print("Mã sách đã tồn tại!")
            else:
                break

        while True:
            title = input("Nhập tên sách: ").strip()
            if not title:
                print("Tên sách không được để trống!")
            else:
                break

        while True:
            author = input("Nhập tác giả: ").strip()
            if not author:
                print("Tác giả không được để trống!")
            else:
                break

        while True:
            quantity_str = input("Nhập số lượng: ").strip()
            if not quantity_str:
                print("Số lượng không được để trống!")
            elif not quantity_str.isdigit():
                print("Số lượng phải là số nguyên dương!")
            else:
                quantity = int(quantity_str)
                break

        self.books.append(Book(id.upper(), title.title(), author.title(), quantity))
        print("Thêm sách thành công!")

    def view_books(self):
        if not self.books:
            print("Danh sách sách trống!")
            return
        self.print_book_table(self.books)

    def search_book(self):
        while True:
            id = input("Nhập mã sách cần tìm: ").strip()
            if not id:
                print("Mã sách không được để trống!")
            else:
                break

        for book in self.books:
            if book.id.lower() == id.lower():
                print("Đã tìm thấy sách:")
                self.print_book_table([book])
                return
        else:
            print("Không tìm thấy sách!")
            return

    def delete_book(self):
        while True:
            id = input("Nhập mã sách cần xóa: ").strip()
            if not id:
                print("Mã sách không được để trống!")
            else:
                break

        found = False
        for book in self.books:
            if book.id.lower() == id.lower():
                self.books.remove(book)
                print("Xóa sách thành công!")
                found = True
                break

        if not found:
            print("Không tìm thấy sách!")

    # ===================== STUDENT =====================

    def add_student(self):
        while True:
            id = input("Mã sinh viên: ").strip()
            if not id:
                print("Mã sinh viên không được để trống!")
            elif any(s.id.lower() == id.lower() for s in self.students):
                print("Mã sinh viên đã tồn tại!")
            else:
                break

        while True:
            name = input("Họ tên: ").strip()
            if not name:
                print("Họ tên không được để trống!")
            else:
                break

        while True:
            class_name = input("Lớp: ").strip()
            if not class_name:
                print("Lớp không được để trống!")
            else:
                break

        self.students.append(Student(id.upper(), name.title(), class_name.capitalize()))
        print("Thêm sinh viên thành công!")
        return

    def view_students(self):
        if not self.students:
            print("Danh sách sinh viên trống!")
            return
        self.print_student_table(self.students)

    def search_student(self):
        while True:
            id = input("Nhập mã sinh viên: ").strip()
            if not id:
                print("Mã sinh viên không được để trống!")
            else:
                break

        found = False
        for student in self.students:
            if student.id.lower() == id.lower():
                print("Đã tìm thấy sinh viên:")
                self.print_student_table([student])
                found = True
                break

        if not found:
            print("Không tìm thấy sinh viên!")

    def delete_student(self):
        while True:
            id = input("Nhập mã sinh viên cần xóa: ").strip()
            if not id:
                print("Mã sinh viên không được để trống!")
            else:
                break

        found = False
        for student in self.students:
            if student.id.lower() == id.lower():
                self.students.remove(student)
                print("Xóa sinh viên thành công!")
                found = True
                break

        if not found:
            print("Không tìm thấy sinh viên!")

    # ===================== BORROW / RETURN =====================

    def borrow_book(self):
        while True:
            student_id = input("Nhập mã sinh viên: ").strip()
            if not student_id:
                print("Mã sinh viên không được để trống!")
            else:
                found_student = next((s for s in self.students if s.id.lower() == student_id.lower()), None)
                if not found_student:
                    print("Không tìm thấy sinh viên! Vui lòng nhập lại.")
                else:
                    break

        while True:
            book_id = input("Nhập mã sách: ").strip()
            if not book_id:
                print("Mã sách không được để trống!")
            else:
                found_book = next((b for b in self.books if b.id.lower() == book_id.lower()), None)
                if not found_book:
                    print("Không tìm thấy sách! Vui lòng nhập lại.")
                elif found_book.quantity <= 0:
                    print("Sách đã hết, không thể mượn! Vui lòng chọn sách khác.")
                else:
                    break

        found_book.decrease_quantity()
        print(f"Sinh viên {found_student.name} đã mượn sách '{found_book.title}' thành công!")

    def return_book(self):
        while True:
            student_id = input("Nhập mã sinh viên: ").strip()
            if not student_id:
                print("Mã sinh viên không được để trống!")
            else:
                found_student = next((s for s in self.students if s.id.lower() == student_id.lower()), None)
                if not found_student:
                    print("Không tìm thấy sinh viên! Vui lòng nhập lại.")
                else:
                    break

        while True:
            book_id = input("Nhập mã sách: ").strip()
            if not book_id:
                print("Mã sách không được để trống!")
            else:
                found_book = next((b for b in self.books if b.id.lower() == book_id.lower()), None)
                if not found_book:
                    print("Không tìm thấy sách! Vui lòng nhập lại.")
                else:
                    break

        found_book.increase_quantity()
        print(f"Sinh viên {found_student.name} đã trả sách '{found_book.title}' thành công!")