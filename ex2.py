class MemberCard:

    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng không hợp lệ!")

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Le Van C", 100)

print("=== THONG TIN BAN DAU ===")
print(f"Khach hang: {card1.customer_name}")
print(f"Diem hien tai: {card1.points}")

print("\n=== THU GAN DIEM AM ===")
card1.points = -50

print(f"Diem hien tai: {card1.points}")

print("\n=== CONG THEM DIEM ===")
card1.add_points(50)

print(f"Diem hien tai: {card1.points}")

print("\n=== KIEM TRA VOUCHER ===")

result = MemberCard.is_eligible_for_voucher(250000)

print(f"Hoa don 250000 VNĐ du dieu kien voucher: {result}")