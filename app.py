HOC_PHI = 40000
lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"] or ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False

def xem_lop():
    tong_sv = 0
    for item in lop:
        so_dk = len(item["ds_sv"])
        tong_sv += so_dk
        print(f"{item['ma']} - {item['ten']}: {so_dk}/{item['si_so']}")
    return tong_sv * HOC_PHI

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    obj_cu = None
    obj_moi = None
    for item in lop:
        if item["ma"] == lop_cu:
            obj_cu = item
        if item["ma"] == lop_moi:
            obj_moi = item
    if obj_cu is None or obj_moi is None:
        return False
    if ma_sv not in obj_cu["ds_sv"]:
        return False
    if len(obj_moi["ds_sv"]) >= obj_moi["si_so"] or ma_sv in obj_moi["ds_sv"]:
        return False
    obj_cu["ds_sv"].remove(ma_sv)
    obj_moi["ds_sv"].append(ma_sv)
    return True

if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print(dang_ky("L01", "25S1020001"))  # True
    print(dang_ky("L01", "25S1020001"))  # False (đã có trong lớp)
    print(dang_ky("L01", "25S1020002"))  # True (đủ sĩ số 2)
    print(dang_ky("L01", "25S1020003"))  # False (lớp đầy)
    print(dang_ky("L99", "25S1020001"))  # False (lớp không tồn tại)
    print("Tổng học phí:", xem_lop())
    print("Chuyển lớp hợp lệ:", chuyen_lop("25S1020001", "L01", "L02"))  # True
    print("Chuyển lớp sai SV:", chuyen_lop("25S1020099", "L01", "L02"))  # False
