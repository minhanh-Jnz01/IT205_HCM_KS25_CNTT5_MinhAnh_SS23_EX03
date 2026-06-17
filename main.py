'''
1. Tại sao chúng ta nên hạn chế dùng câu lệnh "from math import *" mà nên dùng "import math" hoặc "from math import ceil"?
-->
Việc sử dụng "from math import *" sẽ nhập toàn bộ hàm và biến của thư viện math vào chương trình, gây ô nhiễm không gian tên (namespace pollution), làm giảm tính rõ ràng và dễ phát sinh xung đột tên với các biến hoặc hàm khác. Vì vậy nên dùng "import math" hoặc chỉ import những thành phần cần thiết như "from math import ceil".

2. Tác hại cụ thể của việc dùng dấu "*" trong câu lệnh import là gì?
-->
Dấu "*" làm cho toàn bộ tên trong module được đưa vào chương trình. Điều này khiến lập trình viên khó xác định nguồn gốc của hàm hoặc biến, dễ xảy ra hiện tượng ghi đè tên đã tồn tại và gây khó khăn trong việc bảo trì, mở rộng mã nguồn.

--> Sơ đồ cấu trúc cây thư mục (Folder Tree) dự án để thể hiện rõ vị trí của tệp main.py và các package core, utils.

RikkeiAviation/

main.py

core/
   __init__.py
   logistics.py
   manager.py

utils/
    __init__.py
    time_helper.py
    file_helper.py

'''

from core.logistics import show_schedule
from core.manager import add_flight
from utils.time_helper import calculate_eta
from utils.file_helper import create_folder


flights = [
    {
        "flight_id": "RA001",
        "passengers": 154,
        "depart_time": "2026-06-15 08:00:00",
        "duration_min": 120
    },
    {
        "flight_id": "RA002",
        "passengers": 85,
        "depart_time": "2026-06-15 13:30:00",
        "duration_min": 45
    }
]


while True:

    print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Hiển thị lịch trình và Thống kê hậu cần")
    print("2. Tiếp nhận chuyến bay mới")
    print("3. Tính thời gian hạ cánh dự kiến (ETA)")
    print("4. Khởi tạo thư mục lưu trữ log hệ thống")
    print("5. Thoát chương trình")
    print("==================================================")

    try:
        choice = int(
            input("Nhập lựa chọn của bạn: ")
        )

        match choice:

            case 1:
                show_schedule(flights)

            case 2:
                add_flight(flights)

            case 3:
                calculate_eta(flights)

            case 4:
                create_folder()

            case 5:
                print(
                    "Cảm ơn kỹ sư đã sử dụng hệ thống!"
                )
                break

            case _:
                print(
                    "Vui lòng nhập từ 1 đến 5!"
                )

    except ValueError:
        print(
            "Vui lòng nhập từ 1 đến 5!"
        )