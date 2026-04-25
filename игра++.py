import random
import os


R = '\033[91m'
G = '\033[92m'
Y = '\033[93m'
B = '\033[94m'
C = '\033[96m'
M = '\033[95m'
RESET = '\033[0m'


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def question(level, boss=False):
    if boss:
        a, b = random.randint(20, 99), random.randint(10, 99)
        op = random.choice(['+', '-', '×'])
        if op == '+':
            return f"{a} + {b}", a + b
        if op == '-':
            return f"{max(a, b)} - {min(a, b)}", abs(a - b)
        a, b = random.randint(5, 15), random.randint(5, 15)
        return f"{a} × {b}", a * b
    if level == 1:
        a, b = random.randint(1, 10), random.randint(1, 10)
        return f"{a} + {b}", a + b
    if level == 2:
        a, b = random.randint(10, 30), random.randint(1, 30)
        return f"{max(a, b)} - {min(a, b)}", abs(a - b)
    a, b = random.randint(2, 10), random.randint(2, 10)
    return f"{a} × {b}", a * b


def check(a, c):
    try:
        return int(a) == c
    except:
        return False



class Player:
    def __init__(self, name):
        self.name = name
        self.world_level = 1
        self.hero_level = 1
        self.lives = 3
        self.score = 0
        self.tasks_done = 0

    def level_up(self):
        self.hero_level += 1
        return True

    def dead(self):
        return self.lives <= 0


class Maze:
    def __init__(self, level):
        self.size = 13
        self.map = [['.' for _ in range(self.size)] for _ in range(self.size)]


        for i in range(self.size):
            self.map[0][i] = self.map[self.size - 1][i] = self.map[i][0] = self.map[i][self.size - 1] = '#'


        for _ in range(random.randint(10, 15)):
            x, y = random.randint(1, 11), random.randint(1, 11)
            if self.map[y][x] == '.':

                neighbors = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]


                wall_count = 0
                for nx, ny in neighbors:
                    if 0 <= nx < self.size and 0 <= ny < self.size:
                        if self.map[ny][nx] == '#':
                            wall_count += 1


                if wall_count <= 1:
                    self.map[y][x] = '#'


        self.px = self.py = 6
        self.map[6][6] = '.'


        empty = []
        for y in range(1, 12):
            for x in range(1, 12):
                if self.map[y][x] == '.':
                    empty.append((x, y))
        random.shuffle(empty)


        self.tasks = []
        for i in range(3):
            if empty:
                x, y = empty.pop()
                self.map[y][x] = str(i + 1)
                self.tasks.append((x, y))


        if empty:
            x, y = empty.pop()
            self.map[y][x] = 'B'

    def move(self, dx, dy):
        nx, ny = self.px + dx, self.py + dy
        if 0 <= nx < self.size and 0 <= ny < self.size and self.map[ny][nx] != '#':
            self.px, self.py = nx, ny
            return self.map[ny][nx]
        return None

    def cell(self, x, y):
        if x == self.px and y == self.py:
            return '@'
        return self.map[y][x]

class Game:
    def __init__(self, name):
        self.p = Player(name)
        self.maze = None
        self.boss_ready = False

    def draw(self):
        clear()
        print(f"{C}{'=' * 55}{RESET}")
        print(
            f"{G}{self.p.name}  |  {Y}Мир:{self.p.world_level}/3  |  {C}Уровень:{self.p.hero_level}  |  {R}Жизни:{self.p.lives}  |  {B}Очки:{self.p.score}{RESET}")
        print(f"{C}{'=' * 55}{RESET}")

        for y in range(self.maze.size):
            line = ""
            for x in range(self.maze.size):
                c = self.maze.cell(x, y)
                if c == '@':
                    line += f"{G}@ {RESET}"
                elif c == '#':
                    line += f"{Y}# {RESET}"
                elif c == 'B':
                    line += f"{R}B {RESET}" if self.boss_ready else f"{Y}# {RESET}"
                elif c.isdigit():
                    line += f"{B}{c} {RESET}"
                else:
                    line += ". "
            print(line)

        print(f"\n{C}{'=' * 55}{RESET}")
        print(f"{Y}WASD - движение | Q - выход{RESET}")
        if self.boss_ready:
            print(f"{G}Иди к BOSS (B){RESET}")
        else:
            print(f"{B}Заданий в этом мире: {self.p.tasks_done}/3{RESET}")

    def task(self, num):
        print(f"\n{B}{'=' * 50}{RESET}")
        print(f"{B}ЗАДАНИЕ {num}/3{RESET}")
        print(f"{C}Нужно ответить на 3 вопроса{RESET}")
        input("Enter...")

        correct = 0

        for i in range(3):
            q, a = question(self.p.world_level)
            print(f"\n{G}Вопрос {i + 1}: {q} = ?{RESET}")
            ans = input(f"{Y}Ответ: {RESET}")

            if check(ans, a):
                print(f"{G}Верно!{RESET}")
                correct += 1
            else:
                print(f"{R}Ошибка! Правильно: {a}{RESET}")

        if correct >= 2:
            self.p.tasks_done += 1
            self.p.score += correct * 15
            self.p.level_up()

            print(f"\n{G}{'=' * 50}{RESET}")
            print(f"{G}ЗАДАНИЕ ВЫПОЛНЕНО!{RESET}")
            print(f"{C}Уровень героя повышен до {self.p.hero_level}{RESET}")
            print(f"{B}Очки: +{correct * 15}{RESET}")

            if self.p.tasks_done == 3:
                self.boss_ready = True
                print(f"\n{M}ВСЕ ЗАДАНИЯ ВЫПОЛНЕНЫ!{RESET}")
                print(f"{G}Теперь иди к BOSS{RESET}")
        else:
            self.p.lives -= 1
            print(f"\n{R}{'=' * 50}{RESET}")
            print(f"{R}ЗАДАНИЕ ПРОВАЛЕНО!{RESET}")
            print(f"{R}-1 жизнь! Осталось: {self.p.lives}{RESET}")

        input("\nEnter...")

    def boss(self):
        print(f"\n{R}{'=' * 50}{RESET}")
        print(f"{R}ФИНАЛЬНЫЙ БОСС МИРА {self.p.world_level}{RESET}")
        print(f"{C}Твой уровень: {self.p.hero_level}{RESET}")
        print(f"{Y}Нужно ответить на 5 сложных вопросов{RESET}")
        print(f"{R}Ошибка = потеря жизни{RESET}")
        input("Enter...")

        for i in range(5):
            clear()
            print(f"{R}{'=' * 50}{RESET}")
            print(f"{R}БОСС | Вопрос {i + 1}/5{RESET}")
            print(f"{R}{'=' * 50}{RESET}\n")

            q, a = question(self.p.world_level, boss=True)
            print(f"{M}{q} = ?{RESET}")
            ans = input(f"{Y}Ответ: {RESET}")

            if check(ans, a):
                dmg = 1 + (self.p.hero_level - 1) // 2
                dmg = max(1, dmg)
                print(f"{G}Урон: {dmg}{RESET}")
                self.p.score += 20
            else:
                print(f"{R}Ошибка! Правильно: {a}{RESET}")
                self.p.lives -= 1
                print(f"{R}-1 жизнь! Осталось: {self.p.lives}{RESET}")
                if self.p.dead():
                    return False

        bonus = 100
        self.p.score += bonus
        print(f"\n{G}{'=' * 50}{RESET}")
        print(f"{G}ПОБЕДА НАД БОССОМ! +{bonus} очков{RESET}")
        return True

    def play(self):
        while not self.p.dead() and self.p.world_level <= 3:
            self.maze = Maze(self.p.world_level)
            self.boss_ready = False
            self.p.tasks_done = 0

            print(f"\n{G}{'=' * 55}{RESET}")
            print(f"{G}МИР {self.p.world_level}{RESET}")
            print(f"{C}Найди 3 задания (цифры 1,2,3) и выполни их{RESET}")
            print(f"{Y}После 3 заданий откроется путь к БОССУ{RESET}")
            input("Enter...")

            while not self.p.dead():
                self.draw()
                key = input().lower()
                if key == 'q':
                    return

                dx = dy = 0
                if key == 'w':
                    dy = -1
                elif key == 's':
                    dy = 1
                elif key == 'a':
                    dx = -1
                elif key == 'd':
                    dx = 1
                else:
                    continue

                cell = self.maze.move(dx, dy)
                if not cell:
                    continue

                if cell.isdigit():
                    self.task(int(cell))
                    self.maze.map[self.maze.py][self.maze.px] = '.'

                elif cell == 'B' and self.boss_ready:
                    self.draw()
                    print(f"\n{R}Ты встретил БОССА{RESET}")
                    input("Enter...")

                    if self.boss():
                        if self.p.world_level == 3:
                            clear()
                            print(f"{G}{'=' * 55}{RESET}")
                            print(f"{G}ПОБЕДА{RESET}")
                            print(f"{C}Ты прошёл все 3 мира{RESET}")
                            print(f"{B}Итоговые очки: {self.p.score}{RESET}")
                            print(f"{C}Финальный уровень героя: {self.p.hero_level}{RESET}")
                            print(f"{G}{'=' * 55}{RESET}")
                            return
                        else:
                            self.p.world_level += 1
                            print(f"\n{G}ПЕРЕХОД В МИР {self.p.world_level}{RESET}")
                            print(f"{C}Генерируем новый лабиринт...{RESET}")
                            input("Enter...")
                            break
                    elif self.p.dead():
                        clear()
                        print(f"{R}{'=' * 55}{RESET}")
                        print(f"{R}ИГРА ОКОНЧЕНА{RESET}")
                        print(f"{Y}Пройдено миров: {self.p.world_level - 1}/3{RESET}")
                        print(f"{Y}Очки: {self.p.score} | Уровень: {self.p.hero_level}{RESET}")
                        print(f"{R}{'=' * 55}{RESET}")
                        return

        clear()
        print(f"{R}{'=' * 55}{RESET}")
        print(f"{R}ИГРА ОКОНЧЕНА{RESET}")
        print(f"{Y}Пройдено миров: {self.p.world_level - 1}/3{RESET}")
        print(f"{Y}Очки: {self.p.score} | Уровень: {self.p.hero_level}{RESET}")
        print(f"{R}{'=' * 55}{RESET}")


if __name__ == "__main__":
    clear()
    print(f"{C}{'=' * 55}{RESET}")
    print(f"{G}THE NUMBERS{RESET}")
    print(f"{C}{'=' * 55}{RESET}")
    print(f"{Y}ПРАВИЛА:{RESET}")
    print(f"{Y}1) Двигайся WASD по лабиринту")
    print(f"{Y}2) Найди цифры 1, 2, 3 и выполни задания")
    print(f"{Y}3) За каждое задание +1 уровень героя")
    print(f"{Y}4) После 3 заданий откроется БОСС")
    print(f"{Y}5) Победи босса -> следующий мир")
    print(f"{Y}6) Всего 3 мира{RESET}")
    print(f"{C}{'=' * 55}{RESET}\n")
    name = input(f"{G}Имя героя: {RESET}").strip() or "Герой"
    Game(name).play()
    print(f"\n{Y}Спасибо за игру{RESET}")