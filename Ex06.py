while True:
    num_employees = int(input("Nhập số lượng nhân viên: "))

    for i in range(num_employees):
        print(f"\nNhân viên {i + 1}")

        name = input("Tên nhân viên: ")
        days_worked = int(input("Số ngày đi làm: "))

        print("Thông tin nhân viên:")
        print(f"Tên: {name}")
        print(f"Số ngày đi làm: {days_worked}")

        if days_worked < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

    print("")
    continue_choice = input("Tiếp tục chương trình? (y/n): ").strip().lower()
    if continue_choice == 'n':
        print("Chương trình kết thúc")
        break