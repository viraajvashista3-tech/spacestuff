import pygame
import maths
import random

pygame.init()

scrw,scrh = 800,500

player_sp_x = 370
player_sp_y = 380
enemy_sp_y_min = 50
enemy_sp_y_max = 150
enemy_speed_x = 4
enemy_speed_y = 40
bullet_speed_y = 10
collision_dist = 27

screen = pygame.display.set_mode((scrw,scrh))
bg = pygame.image.load("invaderbg.png")
pygame.display.set_caption("Space Invader")
icon = pygame.image.load("boss.png")
pygame.display.set_icon("icon")
playerimg = player.image.load("mc.png")

playerx = player_sp_x
playery = player_sp_y
playerx_change = 0
enemyimg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change = []
enum = 6

for a in range(enum):
    enemyimg.append(pygame.image.load("hostile.png"))
    enemyx.append(random.randint(0,scrw - 64))
    enemyy.append(random.randint(enemy_sp_y_min,enemy_sp_y_max))
    enemyx_change.append(enemy_speed_x)
    enemyy_change.append(enemy_speed_y)

bulletimg = pygame.image.load("bullet.img")
bulletx = 0
bullety = player_sp_y
bulletx_change = 0
bullety_change = bullet_speed_y
bullet_state = "ready"

score_value = 0
font = pygame.font.Font("freesansbold.ttf",32)
textx = 10
texty = 10
gameovr = pygame.font.Font("freesansbold.ttf",64)

def show_score(x,y):
    score = font.render("Score"+str(score_value),True,(255,255,255))
    screen.blit(score,(x,y))

def gameover():
    gametext = gameovr.render("GAME OVER. YOU LOSE",True,(255,255,255))
    screen.blit(gameovr,(200,250))

def player(x,y):
    screen.blit(playerimg,(x,y))

def enemy(x,y):
    screen.blit(enemyimg[i],(x,y))

def bullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletimg,(x+16,y+10))

def iscollision(enemyx,enemyy,bulletx,bullety):
    distance = math.sqrt((enemyx-bulletx)**2+(enemyy-bullety)**2)
    return distance < collision_dist

