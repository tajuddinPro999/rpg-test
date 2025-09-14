print("\n========program rpg========\n")

class Karakter:
    def __init__(self, nama, job, hp, atk):
        self.nama = nama
        self.hp = hp
        self.job = job
        self.atk = atk

    def serang(self, target):
        target.hp -= self.atk
        if target.hp < 0:
            target.hp = 0
        print(f"{self.nama}({self.job}) memberikan {self.atk} damage pada {target.nama}({target.job})!")
        print(f"HP {target.nama}({target.job}) tersisa: {target.hp}")
        print("-----")

karakter1 = Karakter("udin", "hero", 100, 5)
karakter2 = Karakter("jeki", "monk", 120, 50)

print("===pertarungan dimulai!===")
print(f"{karakter1.nama}({karakter1.job}) vs {karakter2.nama}({karakter2.job})\n")
while karakter1.hp > 0 and karakter2.hp > 0:
    karakter1.serang(karakter2)
    if karakter2.hp <= 0:
        print(f"{karakter2.nama} kalah!")
        break

    karakter2.serang(karakter1)
    if karakter1.hp <= 0:
        print(f"dengan kekuatan plot armor {karakter1.nama} bangkit dan mengalahkan {karakter2.nama}")
        break