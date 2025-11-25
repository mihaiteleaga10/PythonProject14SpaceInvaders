{"variant":"code/python","title":"Space Invaders Tkinter Multi-Bullet","id":"42654"}
import tkinter as tk
import random

# --- Config ---
WIDTH, HEIGHT = 800, 600
PLAYER_SPEED = 20
BULLET_SPEED = 15
ENEMY_SPEED = 5
ENEMY_DROP = 30

# --- Setup ---
root = tk.Tk()
root.title("Space Invaders")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

# --- Player ---
player = canvas.create_rectangle(370, 550, 430, 580, fill="green")

# --- Bullets list ---
bullets = []

# --- Enemies ---
enemies = []
enemy_direction = 1  # 1=right, -1=left
rows, cols = 3, 8
for i in range(rows):
    for j in range(cols):
        x0 = 50 + j*80
        y0 = 50 + i*50
        enemies.append(canvas.create_rectangle(x0, y0, x0+40, y0+30, fill="red"))

# --- Score ---
score = 0
score_text = canvas.create_text(10, 10, anchor="nw", fill="white", font=("Arial", 16), text=f"Score: {score}")

# --- Functions ---
def move_left(event):
    canvas.move(player, -PLAYER_SPEED, 0)
    check_bounds(player)

def move_right(event):
    canvas.move(player, PLAYER_SPEED, 0)
    check_bounds(player)

def check_bounds(obj):
    x0, y0, x1, y1 = canvas.coords(obj)
    if x0 < 0:
        canvas.move(obj, -x0, 0)
    elif x1 > WIDTH:
        canvas.move(obj, WIDTH - x1, 0)

def shoot(event):
    px1, py1, px2, py2 = canvas.coords(player)
    bullet = canvas.create_rectangle(px1+20-2, py1-10, px1+20+2, py1, fill="yellow")
    bullets.append(bullet)

def move_bullets():
    global bullets, score
    for bullet in bullets[:]:
        canvas.move(bullet, 0, -BULLET_SPEED)
        bx0, by0, bx1, by1 = canvas.coords(bullet)
        # Remove bullet if out of screen
        if by1 < 0:
            canvas.delete(bullet)
            bullets.remove(bullet)
            continue
        # Check collision with enemies
        for e in enemies[:]:
            ex0, ey0, ex1, ey1 = canvas.coords(e)
            if bx1 > ex0 and bx0 < ex1 and by1 > ey0 and by0 < ey1:
                canvas.delete(e)
                enemies.remove(e)
                canvas.delete(bullet)
                bullets.remove(bullet)
                update_score()
                break
    root.after(30, move_bullets)

def update_score():
    global score
    score += 1
    canvas.itemconfigure(score_text, text=f"Score: {score}")

def move_enemies():
    global enemy_direction
    if not enemies:
        canvas.create_text(WIDTH/2, HEIGHT/2, text="YOU WIN!", fill="yellow", font=("Arial", 32))
        return
    dx = ENEMY_SPEED * enemy_direction
    drop = False
    for e in enemies:
        canvas.move(e, dx, 0)
        x0, y0, x1, y1 = canvas.coords(e)
        if x1 >= WIDTH or x0 <= 0:
            drop = True
    if drop:
        enemy_direction *= -1
        for e in enemies:
            canvas.move(e, 0, ENEMY_DROP)
            _, ey0, _, ey1 = canvas.coords(e)
            if ey1 >= 580:
                canvas.create_text(WIDTH/2, HEIGHT/2, text="GAME OVER", fill="red", font=("Arial", 32))
                return
    root.after(100, move_enemies)

# --- Bind keys ---
canvas.bind_all("<Left>", move_left)
canvas.bind_all("<Right>", move_right)
canvas.bind_all("<space>", shoot)

# --- Start loops ---
move_bullets()
move_enemies()
root.mainloop()
