""" 
Phân tích:
1. SofM chỉ có 2 phần tử nên khi truy cập p[2] để lấy MMR, Python phát sinh lỗi IndexError do vị trí này không tồn tại trong Tuple
2. Optimus sẽ gặp lỗi ValueError vì chuỗi "N/A" không thể chuyển đổi sang số nguyên bằng hàm int()
3. Lệnh này giúp xác định bản ghi nào đang được xử lý để nhanh chóng tìm ra dữ liệu gây lỗi
4. Các biến ds, p, t, m, r, b không rõ nghĩa nên nên đổi thành player_records, record, name, matches, mmr, bonus để code dễ hiểu hơn

"""
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


def process_player_records(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:
        name = record[0]

        try:
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(matches, mmr)

            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


process_player_records(player_records)