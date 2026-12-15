"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]



def tien_sac(kwh, bang_gia=BANG_GIA):
    if not isinstance(kwh, int) or isinstance(kwh, bool) or kwh < 0:
        raise ValueError("Số kWh không hợp lệ")

    if not bang_gia:
        if kwh == 0:
            return 0
        raise ValueError("Bảng giá không hợp lệ")

    def tinh_tien(con_lai, bac):
        if con_lai == 0:
            return 0

        if bac >= len(bang_gia):
            raise ValueError("Bảng giá không hợp lệ")

        gioi_han, don_gia = bang_gia[bac]

        if gioi_han is None:
            return con_lai * don_gia

        if gioi_han <= 0:
            raise ValueError("Bảng giá không hợp lệ")

        so_kwh = min(con_lai, gioi_han)

        return so_kwh * don_gia + tinh_tien(
            con_lai - so_kwh, bac + 1
        )

    return tinh_tien(kwh, 0)



def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
