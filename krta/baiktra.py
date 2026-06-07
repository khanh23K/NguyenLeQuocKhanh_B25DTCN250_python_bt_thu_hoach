import json

DATA_FILE = "data.json"
def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []


def save_data(player_list):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(player_list, file, ensure_ascii=False, indent=4)

def calculate_score(goals, assists):
    return goals * 2 + assists


def calculate_title(score):
    if score > 40:
        return "Vàng"
    elif score > 20:
        return "Bạc"
    else:
        return "Đồng"


def find_player_index(player_list, player_id):
    for index in range(len(player_list)):
        if player_list[index]["ma_ct"] == player_id:
            return index
    return -1

def display_players(player_list):
    if not player_list:
        print("Danh sách cầu thủ trống!")
        return

    print("\nDANH SÁCH CẦU THỦ")
    print("-" * 100)

    print(
        f"{'Mã':<10}"
        f"{'Tên':<25}"
        f"{'Trận':<10}"
        f"{'BT':<10}"
        f"{'KT':<10}"
        f"{'Điểm':<10}"
        f"{'Danh hiệu':<15}"
    )

    print("-" * 100)

    for player in player_list:
        print(
            f"{player['ma_ct']:<10}"
            f"{player['ten_ct']:<25}"
            f"{player['so_tran']:<10}"
            f"{player['ban_thang']:<10}"
            f"{player['kien_tao']:<10}"
            f"{player['diem_thanh_tich']:<10}"
            f"{player['danh_hieu']:<15}"
        )

def add_player(player_list):
    player_id = input("Nhập mã cầu thủ: ").strip()

    if find_player_index(player_list, player_id) != -1:
        print("Mã cầu thủ đã tồn tại!")
        return

    name = input("Nhập tên cầu thủ: ").strip()

    so_tran = int(input("Nhập số trận: "))
    ban_thang = int(input("Nhập bàn thắng: "))
    kien_tao = int(input("Nhập kiến tạo: "))

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Dữ liệu không hợp lệ!")
        return

    score = calculate_score(ban_thang, kien_tao)
    title = calculate_title(score)

    player = {
        "ma_ct": player_id,
        "ten_ct": name,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": score,
        "danh_hieu": title
    }

    player_list.append(player)
    save_data(player_list)

    print("Thêm cầu thủ thành công!")

def update_player(player_list):
    player_id = input("Nhập mã cầu thủ cần cập nhật: ")

    index = find_player_index(player_list, player_id)

    if index == -1:
        print("Không tìm thấy cầu thủ!")
        return

    goals = int(input("Nhập bàn thắng mới: "))
    assists = int(input("Nhập kiến tạo mới: "))

    player_list[index]["ban_thang"] = goals
    player_list[index]["kien_tao"] = assists

    score = calculate_score(goals, assists)

    player_list[index]["diem_thanh_tich"] = score
    player_list[index]["danh_hieu"] = calculate_title(score)

    save_data(player_list)

    print("Cập nhật thành công!")
def delete_player(player_list):
    player_id = input("Nhập mã cầu thủ cần xóa: ")

    index = find_player_index(player_list, player_id)

    if index == -1:
        print("Không tìm thấy cầu thủ!")
        return

    confirm = input("Bạn có chắc muốn xóa? (Y/N): ")

    if confirm.upper() == "Y":
        player_list.pop(index)
        save_data(player_list)
        print("Xóa thành công!")
    else:
        print("Đã hủy xóa!")

def search_player(player_list):
    keyword = input("Nhập mã hoặc tên cầu thủ: ").lower()

    found = False

    for player in player_list:
        if (
                keyword == player["ma_ct"].lower()
                or keyword in player["ten_ct"].lower()
        ):
            print(player)
            found = True

    if not found:
        print("Không tìm thấy cầu thủ!")


def sort_players(player_list):
    print("1. Sắp xếp theo điểm thành tích")
    print("2. Sắp xếp theo bàn thắng")

    choice = input("Lựa chọn: ")

    if choice == "1":
        player_list.sort(
            key=lambda x: x["diem_thanh_tich"],
            reverse=True
        )

    elif choice == "2":
        player_list.sort(
            key=lambda x: x["ban_thang"],
            reverse=True
        )

    display_players(player_list)

def statistics_title(player_list):
    gold = 0
    silver = 0
    bronze = 0

    for player in player_list:
        if player["danh_hieu"] == "Vàng":
            gold += 1
        elif player["danh_hieu"] == "Bạc":
            silver += 1
        else:
            bronze += 1

    print("\nTHỐNG KÊ DANH HIỆU")
    print("Vàng :", gold)
    print("Bạc  :", silver)
    print("Đồng :", bronze)

def count_players_by_title(player_list):
    result = {
        "Vàng": 0,
        "Bạc": 0,
        "Đồng": 0
    }

    for player in player_list:
        result[player["danh_hieu"]] += 1

    print("\nSỐ LƯỢNG THEO DANH HIỆU")

    for key, value in result.items():
        print(f"{key}: {value} cầu thủ")



def show_best_worst_player(player_list):
    if not player_list:
        print("Danh sách trống!")
        return

    best = max(
        player_list,
        key=lambda x: x["diem_thanh_tich"]
    )

    worst = min(
        player_list,
        key=lambda x: x["diem_thanh_tich"]
    )

    print("\nCẦU THỦ XUẤT SẮC NHẤT")
    print(best)

    print("\nCẦU THỦ THẤP NHẤT")
    print(worst)

def show_menu():
    print("\n===== QUẢN LÝ CẦU THỦ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng theo danh hiệu")
    print("9. Hiển thị cầu thủ nhiều và ít danh hiệu nhất")
    print("10. Thoát")


def main():
    player_list = load_data()

    while True:
        show_menu()

        choice = input("Nhập lựa chọn: ")

        if choice == "1":
            display_players(player_list)

        elif choice == "2":
            add_player(player_list)

        elif choice == "3":
            update_player(player_list)

        elif choice == "4":
            delete_player(player_list)

        elif choice == "5":
            search_player(player_list)

        elif choice == "6":
            sort_players(player_list)

        elif choice == "7":
            statistics_title(player_list)

        elif choice == "8":
            count_players_by_title(player_list)

        elif choice == "9":
            show_best_worst_player(player_list)

        elif choice == "10":
            print("Thoát chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()