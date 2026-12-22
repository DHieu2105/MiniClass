role = "admin"


def admin_required(func):
    def wrapper():
        if role != "admin":
            print("Không đủ quyền")
            return

        return func()
        
    return wrapper


@admin_required
def delete_student():
    print("Xóa sinh viên thành công")


@admin_required
def create_course():
    print("Tạo môn học thành công")


delete_student()
create_course()