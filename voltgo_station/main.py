
"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì 'trống'."""
    return ", ".join(ds) if ds else "trống"



def main():
    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()

        try:
            lua_chon = int(lua_chon)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            print()
            continue

        if lua_chon < 0 or lua_chon > 10:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            print()
            continue

        if lua_chon == 0:
            print("Tạm biệt!")
            print()
            break

        try:
            if lua_chon == 1:
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")

                loai, bs = tram.xe_den(bien_so, pin)

                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")

            elif lua_chon == 2:
                bs = tram.goi_xe()

                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif lua_chon == 3:
                bien_so = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so)

                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")

            elif lua_chon == 4:
                uu_tien, thuong = tram.so_xe_cho()

                print(
                    f"Ưu tiên ({uu_tien}): "
                    f"{noi(tram.hang_uu_tien.to_list())}"
                )
                print(
                    f"Thường ({thuong}): "
                    f"{noi(tram.hang_thuong.to_list())}"
                )
                print(f"Vừa gọi: {noi(list(tram.gan_day))}")

            elif lua_chon == 5:
                bien_so = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so)
                lich.dat_lich(bs)

                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 6:
                bien_so = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so)

                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 7:
                bs = lich.hoan_tac()

                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 8:
                bs = lich.lam_lai()

                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 9:
                kwh_text = input("Số kWh: ")

                try:
                    kwh = int(kwh_text)
                except ValueError:
                    raise ValueError(
                        "Số kWh phải là số nguyên từ 1 đến 200"
                    )

                if (str(kwh) != kwh_text.strip()
                        or kwh < 1 or kwh > 200):
                    raise ValueError(
                        "Số kWh phải là số nguyên từ 1 đến 200"
                    )

                tien = tien_sac(kwh)
                print(
                    f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}"
                )

            elif lua_chon == 10:
                bang = do_goi_het([20000, 40000, 80000])

                print(
                    "n | list.pop(0) (ms) | "
                    "LinkedQueue (ms) | deque (ms)"
                )

                for n, a, b, c in bang:
                    print(f"{n} | {a:.1f} | {b:.1f} | {c:.1f}")

        except ValueError as loi:
            print(f"Lỗi: {loi}")

        print()



if __name__ == "__main__":
    main()
