import pgzrun
import random

HEIGHT = 500
WIDTH = 840

wizard = Actor("wizardl.png",(420,400))
def draw():
    screen.blit("dungeon.jpg" ,(0,0))
    wizard.draw()
def update():
    if keyboard.a and wizard.x > 120:
        wizard.image = "wizardl.png"
        wizard.x -= 5
    if keyboard.d and wizard.x < WIDTH - 100:
        wizard.image = "wizardr.png"
        wizard.x += 5 
    
    if (keyboard.w or keyboard.space) and wizard.y >= 300:
        wizard.y -= 10
    if wizard.y <= 400:
        wizard.y += 2
        

