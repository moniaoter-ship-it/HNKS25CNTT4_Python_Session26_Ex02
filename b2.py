from abc import ABC, abstractmethod

# Lớp cha: Khuôn mẫu Tướng
class Hero(ABC):

    @abstractmethod
    def use_ultimate(self):
        pass

# Lớp con 1: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ
class Assassin(Hero):
    def use_ultimate(self): 
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [Mage(), Assassin()]

print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

for hero in team_heroes:
    hero.use_ultimate()

# Dùng ABC và @abstractmethod để buộc lớp con phải cài đặt use_ultimate().