import pgzrun
import random

HEIGHT = 500
WIDTH = 840
Dir = -1
can_jump = True
can_shoot = True
fireballs = {}
fireball = Actor("fireball.png")
wizard = Actor("wizardl.png",(420,400))
def on_key_down(key):
    global Dir, can_shoot
    if key == keys.E and can_shoot:
        fireball = Actor("fireball.png")
        fireball.pos = (wizard.x, wizard.y - 20)
        fireballs[fireball] = Dir
        can_shoot = False
def draw():
    screen.blit("dungeon.jpg" ,(0,0))
    for fireball in fireballs:
        fireball.draw()
    wizard.draw()
def update():
    global can_jump, Dir, can_shoot

    if keyboard.a and wizard.x > 120:
        wizard.image = "wizardl.png"
        wizard.x -= 5
        Dir = -1
    if keyboard.d and wizard.x < WIDTH - 100:
        wizard.image = "wizardr.png"
        wizard.x += 5 
        Dir = 1
    
    for fireball in list (fireballs.keys()):
        fireball.x += (6 * fireballs[fireball])
        if  fireball.x < 0 or fireball.x > WIDTH:
            del fireballs[fireball]
            continue
    if (keyboard.w or keyboard.space) and can_jump and wizard.y >= 300:
        wizard.y -= 12
    else:
        can_jump = False
    if wizard.y < 400:
        wizard.y += 4
    if wizard.y >= 400:
        wizard.y = 400
        can_jump = True
def allow_shoot():
    global can_shoot
    if can_shoot == False:
        can_shoot = True
    clock.schedule(allow_shoot, 1)
allow_shoot()