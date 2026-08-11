# # Menu
# def menu (): 
#     print("*" * 45)
#     print("CHƯƠNG TRÌNH HỌC THÔNG MINH".center(45))
#     print("*" * 45)
#     print("MENU".center(45, "="))
#     print("1. Xem lịch")
#     print("2. Tính lương")
#     print("3. Xem lương")
#     print("4. Xem thông tin nhân viên")
#     print("5. Tính điểm học sinh")
#     print("6. Thoát chương trình")
#     print("=" * 49)
# #=======XEM LỊCH =====
# def xem_lich (thang):
#     if thang in (1,3,5,7,8,10,12):
#         return 31
#     elif thang in (4,6,9,11):
#         return 30
#     else:
#         if (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
#             return 29
#         else:
#             return 28
# #===== TÍNH LƯƠNG=====
# def tinh_luong(gio,luong):
#     if gio <= 40:
#         return gio * luong
#     else:
#        return 40 * luong + (gio - 40) * luong * 1.5

