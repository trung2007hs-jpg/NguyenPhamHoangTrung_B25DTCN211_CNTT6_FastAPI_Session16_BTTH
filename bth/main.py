# 1. Xác định loại quan hệ:
#    - Fleet - Driver: Quan hệ 1-Nhiều (1-N). Một đội xe có nhiều tài xế, một tài xế 
#      chỉ thuộc về duy nhất một đội xe.
#    - Driver - Car: Quan hệ Nhiều-Nhiều (N-N). Được cấu hình gián tiếp thông qua 
#      bảng trung gian "bookings" (Đại diện bởi model Booking).
#
# 2. Vị trí đặt khóa ngoại (ForeignKey) của Fleet - Driver:
#    - Khóa ngoại `fleet_id` bắt buộc phải đặt ở bảng `drivers` (phía "Nhiều" - N).
#    - Giải thích: Theo nguyên tắc thiết kế CSDL quan hệ, để biểu diễn mối quan hệ 1-N 
#      mà không vi phạm chuẩn hóa dữ liệu (tránh lưu danh sách dạng mảng/chuỗi trong 
#      một ô), khóa ngoại luôn phải nằm ở bảng con (bảng phía Nhiều) để tham chiếu ngược 
#      về khóa chính của bảng cha (bảng phía Một).

from database import Base, engine
from fastapi import FastAPI
from models.fleets import Fleet
from models.drivers import Driver
from models.cars import Car
from models.bookings import Booking

Base.metadata.create_all(engine)

app = FastAPI()