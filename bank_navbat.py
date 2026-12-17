from collections import deque
from datetime import datetime


class Talon:
    def __init__(self, raqam, ism):
        self.raqam = raqam
        self.ism = ism
        self.kelgan_vaqt = datetime.now()

    def kutish_vaqti(self):
        """Mijoz kutgan vaqt (soniyada)."""
        return (datetime.now() - self.kelgan_vaqt).total_seconds()

    def __str__(self):
        return f"Talon #{self.raqam} - {self.ism}"


class Navbat:
    XIZMAT_DAQIQASI = 5  # bitta mijozga o'rtacha vaqt

    def __init__(self):
        self.mijozlar = deque()
        self.oxirgi_raqam = 0
        self.kutishlar = []

    def talon_olish(self, ism):
        taxminiy = len(self.mijozlar) * self.XIZMAT_DAQIQASI
        self.oxirgi_raqam += 1
        talon = Talon(self.oxirgi_raqam, ism)
        self.mijozlar.append(talon)
        print(f"{talon}. Taxminiy kutish: {taxminiy} daqiqa")

    def chaqirish(self):
        if not self.mijozlar:
            print("Navbat bo'sh.")
            return
        talon = self.mijozlar.popleft()
        kutdi = talon.kutish_vaqti()
        self.kutishlar.append(kutdi)
        print(f"Kassaga: {talon}. Kutgan vaqti: {kutdi / 60:.1f} daqiqa")

    def korsatish(self):
        if not self.mijozlar:
            print("Navbat bo'sh.")
        for talon in self.mijozlar:
            print(talon)

    def ortacha_kutish(self):
        if not self.kutishlar:
            print("Hali hech kim chaqirilmagan.")
            return
        ortacha = sum(self.kutishlar) / len(self.kutishlar)
        print(f"O'rtacha kutish: {ortacha / 60:.1f} daqiqa")


def main():
    navbat = Navbat()
    while True:
        print("\n1) Talon olish  2) Chaqirish  3) Navbat  4) O'rtacha kutish  0) Chiqish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            ism = input("Ismingiz: ").strip()
            if ism:
                navbat.talon_olish(ism)
            else:
                print("Ism bo'sh bo'lmasin.")
        elif tanlov == "2":
            navbat.chaqirish()
        elif tanlov == "3":
            navbat.korsatish()
        elif tanlov == "4":
            navbat.ortacha_kutish()
        elif tanlov == "0":
            break
        else:
            print("Noto'g'ri tanlov.")


if __name__ == "__main__":
    main()
