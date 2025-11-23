# game tài xĩu
import random
import tkinter as tk
from tkinter import messagebox
import pygame
import time
import random
import os

def game_dice():
    print('ban c0 100000')
    money = 100000
    bet =int( input('ban muon dat cuoc bao nhieu: '))
    count_play = 0
    count_win = 0

    while True:
        rice1 = random.randint(1, 6)
        rice2 = random.randint(1, 6)
        total = rice1 + rice2
        while True:
            guess = int(input("Guess a number between Tai or Xiu (1 - Tai, 2 - Xiu): "))
            if 1<= guess <=2:
                break
        if total > 5:
            if guess == 1:
                    money = money + bet
                    count_win += 1
                    count_play +=1
                    print('win', total)
            else:
                money = money - bet
                count_play +=1
                print('lose', total)
                if money <= 0 or money != bet:
                    print('ban da het tien')
                    break
        else:
            if guess == 1:
                money = money - bet
                count_play += 1
                print('lose', total)
                if money <= 0 or money < bet:
                    print('ban da het tien')
                    break


            else:
                money = money + bet
                count_win += 1
                count_play += 1
                print('win', total)

        r = input('ban co muon choi tiep kh y/n: ')
        if r == 'n':
            print('Thank you for playing!')
            print(f'So lan da choi la: {count_play}')
            print(f'So lan da thang la: {count_win}')
            print(f'So lan da tien con lai: {money}')
            break
def guess_num():
    while True:
        result = random.randint(1, 100)
        count = 7
        while True:
            guess = int(input('Guess a number to 1-100: '))
            if result == guess:
                print('You guessed correctly!')
                break
            else:
                if result < guess:
                    print('You guessed too high!', result)
                    count -=1
                else:
                    print('You guessed too low!', result)
                    count -=1
            if count == 0:
                print('Thank you for playing!')
                print('Ban da het so lan choi')
                print('Dap an chinh xac la: ', result)
                break

        r = input('ban co muon choi tiep kh y/n: ')
        if r == 'n':
            break

def rock_paper_scissor():
    mark_machine = 0
    mark_play = 0
    while True:
        while True:
            result = random.randint(1, 3)
            if 1<= result <=3:
                break

        if result == 1:
                choice = 'rock'
        if result == 2:
                choice = 'paper'
        if result == 3:
                choice = 'scissor'

        guess = int(input('Guess a number to 1-rock, 2-paper, or 3-scissor: '))
        if result == guess:
            print('hoa', choice)
        if result == 1 and guess == 2:
            mark_play +=1
            print('win', choice)
        if result == 1 and guess == 3:
            mark_machine +=1
            print('lose', choice)
        if result == 2 and guess == 3:
            mark_play +=1
            print('win', choice)
        if result == 2 and guess == 1:
            mark_machine +=1
            print('lose', choice)
        if result == 3 and guess == 1:
            mark_play +=1
            print('win', choice)
        if result == 3 and guess == 2:
            mark_machine +=1
            print('lose', choice)

        r = input('ban co muon choi tiep kh y/n: ')
        if r == 'n':
            print('Thank you for playing!')
            print('So diem cua ban', mark_play)
            print('So diem cua may', mark_play)
            break
def guess_num():
    while True:
        result = random.randint(1, 100)
        count = 7
        while count > 0:
            try:
                guess = int(input('Đoán số từ 1-100: '))
            except:
                print("Vui lòng nhập số nguyên.")
                continue

            if guess == result:
                print('Bạn đoán đúng!')
                break
            elif guess < result:
                print('Số quá nhỏ!')
            else:
                print('Số quá lớn!')
            count -= 1
            print(f'Còn lại {count} lần đoán.')

        if count == 0:
            print(f'Bạn đã thua! Đáp án đúng là {result}.')

        r = input('Chơi lại không? (y/n): ')
        if r.lower() == 'n':
            break

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - Player vs Computer")
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.player_turn = True  # True = Player (X), False = Computer (O)

        self.create_buttons()

    def create_buttons(self):
        for i in range(3):
            for j in range(3):
                b = tk.Button(self.root, text="", font=("Arial", 36), width=4, height=2,
                             command=lambda row=i, col=j: self.make_move(row, col))
                b.grid(row=i, column=j)
                self.buttons[i][j] = b

    def make_move(self, row, col):
        if self.buttons[row][col]["text"] == "" and self.player_turn:
            self.buttons[row][col]["text"] = "X"
            self.board[row][col] = "X"
            self.player_turn = False
            if self.check_winner("X"):
                self.end_game("Bạn thắng!")
                return
            elif self.check_draw():
                self.end_game("Hòa!")
                return
            self.root.after(500, self.computer_move)

    def computer_move(self):
        empty_cells = [(i, j) for i in range(3) for j in range(3)
                       if self.board[i][j] == ""]
        if empty_cells:
            row, col = random.choice(empty_cells)
            self.buttons[row][col]["text"] = "O"
            self.board[row][col] = "O"
            if self.check_winner("O"):
                self.end_game("Máy thắng!")
                return
            elif self.check_draw():
                self.end_game("Hòa!")
                return
            self.player_turn = True

    def check_winner(self, mark):
        # Kiểm tra hàng, cột và đường chéo
        for i in range(3):
            if all(self.board[i][j] == mark for j in range(3)) or \
               all(self.board[j][i] == mark for j in range(3)):
                return True
        if all(self.board[i][i] == mark for i in range(3)) or \
           all(self.board[i][2 - i] == mark for i in range(3)):
            return True
        return False

    def check_draw(self):
        return all(self.board[i][j] != "" for i in range(3) for j in range(3))

    def end_game(self, message):
        messagebox.showinfo("Kết thúc", message)
        self.reset_game()

    def reset_game(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j]["text"] = ""
                self.board[i][j] = ""
        self.player_turn = True


if __name__ == '__main__':
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
    
# Khởi tạo pygame
pygame.init()

# Màu sắc
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Kích thước cửa sổ
width = 600
height = 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption('🐍 Snake Game')

# Kích thước rắn và tốc độ
block_size = 20
clock = pygame.time.Clock()

# Font chữ
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 30)

# Đọc điểm cao
def load_high_score():
    if os.path.exists("highscore.txt"):
        with open("highscore.txt", "r") as f:
            return int(f.read())
    return 0

# Ghi điểm cao
def save_high_score(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))

# Hiển thị điểm
def show_score(score, high_score):
    value = score_font.render(f"Điểm: {score}   🏆 Cao nhất: {high_score}", True, yellow)
    win.blit(value, [10, 10])

# Vẽ con rắn
def draw_snake(snake_list):
    for x in snake_list:
        pygame.draw.rect(win, green, [x[0], x[1], block_size, block_size])

# Hiển thị thông báo
def message(msg, color):
    mesg = font_style.render(msg, True, color)
    win.blit(mesg, [width / 6, height / 2])

# Game loop
def game_loop():
    game_over = False
    game_close = False

    x = width / 2
    y = height / 2
    x_change = 0
    y_change = 0

    snake = []
    snake_len = 1

    foodx = round(random.randrange(0, width - block_size) / block_size) * block_size
    foody = round(random.randrange(0, height - block_size) / block_size) * block_size

    score = 0
    high_score = load_high_score()
    speed = 10

    while not game_over:
        while game_close:
            win.fill(black)
            message("Bạn thua! Nhấn C để chơi lại hoặc Q để thoát", red)
            show_score(score, high_score)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -block_size
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = block_size
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -block_size
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = block_size
                    x_change = 0

        x += x_change
        y += y_change

        if x < 0 or x >= width or y < 0 or y >= height:
            game_close = True

        win.fill(blue)
        pygame.draw.rect(win, red, [foodx, foody, block_size, block_size])

        snake_head = [x, y]
        snake.append(snake_head)
        if len(snake) > snake_len:
            del snake[0]

        # Kiểm tra va chạm với chính mình
        for segment in snake[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(snake)
        show_score(score, high_score)
        pygame.display.update()

        # Ăn mồi
        if x == foodx and y == foody:
            foodx = round(random.randrange(0, width - block_size) / block_size) * block_size
            foody = round(random.randrange(0, height - block_size) / block_size) * block_size
            snake_len += 1
            score += 1
            speed += 0.5  # tăng tốc

            if score > high_score:
                high_score = score
                save_high_score(high_score)

        clock.tick(int(speed))

    pygame.quit()
    quit()

# Chạy game
game_loop()

