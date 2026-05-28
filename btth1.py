video_data = {
    "username": "",
    "title": "",
    "description": "",
    "hashtags": []
}

def show_menu():
    print("\n" + "=" * 50)
    print("HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK")
    print("=" * 50)
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")
    print("=" * 50)


def input_video_data():
    global video_data

    username = input("Nhập tên tài khoản: ").strip()

    if username == "":
        print("Tên tài khoản không được rỗng")
        return

    title = input("Nhập tiêu đề video: ").strip()

    description = input("Nhập mô tả video: ").strip()

    if description == "":
        print("Mô tả video không được rỗng")
        return

    hashtags_input = input("Nhập hashtag (cách nhau bằng dấu phẩy): ")

    hashtags = [tag.strip() for tag in hashtags_input.split(",") if tag.strip() != ""]

    video_data["username"] = username
    video_data["title"] = title
    video_data["description"] = description
    video_data["hashtags"] = hashtags

    formatted_username = username.strip()

    formatted_title = title.strip().title()

    formatted_description = description.strip()

    desc_length = len(formatted_description)

    word_count = len(formatted_description.split())

    hashtag_count = len(hashtags)

    print("\n===== BÁO CÁO THỐNG KÊ =====")

    print(f"Tài khoản: {formatted_username}")

    print(f"Tiêu đề chuẩn hóa: {formatted_title}")

    print(f"Mô tả: {formatted_description}")

    print(f"Độ dài mô tả: {desc_length}")

    print(f"Số lượng từ: {word_count}")

    print(f"Hashtag: {hashtags}")

    print(f"Số lượng hashtag: {hashtag_count}")

    print(f"Mô tả chữ thường: {formatted_description.lower()}")

    print(f"Mô tả chữ hoa: {formatted_description.upper()}")


def normalize_username():
    username = input("Nhập tên tài khoản: ").strip()

    if username == "":
        print("Tên tài khoản không được rỗng")
        return

    normalized = "@" + username.lower()

    print(f"Tài khoản chuẩn hóa: {normalized}")


def is_valid_hashtag(hashtag):

    if hashtag == "":
        return False, "Hashtag không được rỗng"

    if not hashtag.startswith("#"):
        return False, "Hashtag phải bắt đầu bằng ký tự #"

    if " " in hashtag:
        return False, "Hashtag không được chứa khoảng trắng"

    if len(hashtag) < 2:
        return False, "Hashtag phải có ít nhất 2 ký tự"

    content = hashtag[1:]

    for char in content:
        if not (char.isalnum() or char == "_"):
            return False, "Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới"

    return True, "Hashtag hợp lệ"


def check_hashtag():
    global video_data

    hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

    valid, message = is_valid_hashtag(hashtag)

    print(message)

    if valid:
        video_data["hashtags"].append(hashtag)
        print("Đã thêm hashtag vào danh sách hiện tại")


def replace_keyword():
    global video_data

    description = video_data["description"]

    if description == "":
        print("Chưa có mô tả video")
        return

    old_word = input("Nhập từ khóa cần tìm: ").strip()

    new_word = input("Nhập từ khóa thay thế: ").strip()

    if old_word in description:

        count = description.count(old_word)

        updated_description = description.replace(old_word, new_word)

        print("\nMô tả sau khi thay thế:")
        print(updated_description)

        print(f"Số lần xuất hiện: {count}")

    else:
        print("Không tìm thấy từ khóa trong mô tả")


while True:

    show_menu()

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice == 1:
        input_video_data()

    elif choice == 2:
        normalize_username()

    elif choice == 3:
        check_hashtag()

    elif choice == 4:
        replace_keyword()

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn phải từ 1 đến 5")