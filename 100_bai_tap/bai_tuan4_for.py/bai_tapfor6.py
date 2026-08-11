# Cho một chuỗi. Duyệt từng ký tự:
# •        Nếu là chữ số thì bỏ qua
# •        Nếu là dấu # thì dừng vòng lặp
# •        Ngược lại thì in ký tự đó
chuoi = "a1b2c#d3e"

for ky_tu in chuoi:
    if ky_tu.isdigit():
        continue  # bỏ qua ký tự là số
    if ky_tu == '#':
        break     # dừng vòng lặp khi gặp #
    print(ky_tu)

 
