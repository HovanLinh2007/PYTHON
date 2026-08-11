ds_diem_py= []
so_luong = -1 
while so_luong <= 0:
    so_luong = int(input("Nhập số lượng sinh viên: "))
for i in range(so_luong):
    diem = float(input(f"Nhập điểm thị sinh {i+1}: "))
    ds_diem_py.append(diem)
for i in range(len(ds_diem_py)):
    print(f"Sinh viên {i+1}: {ds_diem_py[i]}")
diem_cao_nhat = ds_diem_py[0]
diem_thap_nhat = ds_diem_py[0]
for i in range(1,len(ds_diem_py)):
    if diem_cao_nhat < ds_diem_py[i]:
        diem_cao_nhat = ds_diem_py[i]
for i in range(1, len(ds_diem_py)):
    if diem_thap_nhat > ds_diem_py[i]:
        diem_thap_nhat = ds_diem_py[i]
print("Điểm cao nhất:",diem_cao_nhat)
print("Điểm thấp nhất:",diem_thap_nhat)
