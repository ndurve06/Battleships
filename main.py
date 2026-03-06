import time
import os
import random

class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = [["-" for i in range(cols)] for j in range(rows)]

    def display(self):
        for row in self.grid:
            print(" ".join(map(str, row)))

    def getcoordinate(self):
        col = (int(input("Enter x: ")) - 1)
        row = (10 - int(input("Enter y: ")))
        return col, row

    def getrandom(self):
        col = (random.randint(0,11) - 1)
        row = (10 - random.randint(0,11))
        return col, row

    def set_value(self, value):
        for i in range(0, 3):
            col, row = self.getcoordinate()
            if 0 <= row < self.rows and 0 <= col < self.cols:
                self.grid[row][col] = value
            else:
                print("Invalid position!")

    def randomset_value(self, value):
        for i in range(0, 3):
            col, row = self.getrandom()
            if 0 <= row < self.rows and 0 <= col < self.cols:
                self.grid[row][col] = value
            else:
                print("Invalid position!")

class Checker(Grid):
    def __init__(self, rows, cols, opp_grid):
        Grid.__init__(self, rows, cols)
        self.score = 0
        self.opp_grid = opp_grid

    def guess_grid(self):
        self.display()
        col, row = self.getcoordinate()
        if self.opp_grid.grid[row][col] == "▪":
            print("Hit, you get another guess!")
            self.grid[row][col] = "▪"
            self.score += 1
            time.sleep(1)
            os.system('cls')
            self.guess_grid()
        else:
            print("Miss!")
            self.grid[row][col] = "X"
        self.display()
        time.sleep(1)
        os.system('cls')

    def randomguess_grid(self):
        self.display()
        col, row = self.getrandom()
        if self.opp_grid.grid[row][col] == "▪":
            print("Hit, you get another guess!")
            self.grid[row][col] = "▪"
            self.score += 1
            time.sleep(1)
            os.system('cls')
            self.randomguess_grid()
        else:
            print("Miss!")
            self.grid[row][col] = "X"
        self.display()
        time.sleep(1)
        os.system('cls')

def main():
    gamemode = int(input("1 for multiplayer, 2 for singleplayer: "))
    print("Player 1 selects position")
    p1 = Grid(10, 10)
    p1.set_value("▪")
    p1.display()
    time.sleep(1)
    os.system('cls')

    print("Player 2 selects position")
    p2 = Grid(10, 10)
    if gamemode == 1:
        p2.set_value("▪")
    elif gamemode == 2:
        p2.randomset_value("▪")
    p2.display()
    time.sleep(1)
    os.system('cls')

    p1g = Checker(10, 10, p2)
    p2g = Checker(10, 10, p1)

    game_status = True

    while game_status:
        print("Player 1's turn")
        p1g.guess_grid()
        if p2g.score == 1:
            print("Player 2 is the winner")
            game_status = False
            break
        print("Player 2's turn")
        if gamemode == 1:
            p2g.guess_grid()
        elif gamemode == 2:
            p2g.randomguess_grid()
        if p1g.score == 1:
            print("Player 1 is the winner")
            game_status = False
        
main()
