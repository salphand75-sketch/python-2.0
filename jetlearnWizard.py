import pgzrun
import random

HEIGHT = 500
WIDTH = 840
Dir = -1
can_jump = True
can_shoot = True
fireballs = {}


wizard = Actor("wizardl.png",(420,400))
monsters = []
def on_key_down(key):
    global Dir, can_shoot
    if key == keys.E and can_shoot:
        fireball = Actor("fireball.png")
        fireball.pos = (wizard.x , wizard.y )
        fireballs[fireball] = Dir
        can_shoot = False
def draw():
    screen.blit("dungeon.jpg" ,(0,0))
    for fireball in fireballs:
        fireball.draw()
    for monster in monsters[:]:
        monster.draw()
    wizard.draw()
def update():
    global can_jump, Dir, can_shoot, side

    if keyboard.a and wizard.x > 120:
        wizard.image = "wizardl.png"
        wizard.x -= 5
        Dir = -1
    if keyboard.d and wizard.x < WIDTH - 100:
        wizard.image = "wizardr.png"
        wizard.x += 5 
        Dir = 1
    for monster in monsters[:]:
        monster.x += 2 * monster.direction
        if monster.x < -50 or monster.x > WIDTH + 50:
            monsters.remove(monster)

    for fireball in list (fireballs.keys()):
        fireball.x += (6 * fireballs[fireball])
        if  fireball.x < 0 or fireball.x > WIDTH:
                del fireballs[fireball]
                continue
        for monster in monsters[:]:
            if fireball.colliderect(monster) and monster in monsters and fireball in fireballs:
                monsters.remove(monster)
                
                del fireballs[fireball]
                break
        
    

    if (keyboard.w or keyboard.space) and can_jump and wizard.y >= 265:
        wizard.y -= 12
    else:
        can_jump = False
    if wizard.y < 400:
        wizard.y += 4
    if wizard.y >= 400:
        wizard.y = 400
        can_jump = True
def monsp():
    monster = Actor("monster.png")
    side = random.choice([-1, 1])
    if side == 1:
        monster.x = WIDTH
        monster.y = 410
        monster.direction = -1
        monster.image = "monsterr.png"
    else:
        monster.x = 0
        monster.y = 410
        monster.direction = 1
        monster.image = "monster.png"
    monsters.append(monster)
    clock.schedule(monsp, random.randint(1,2))
monsp()

def allow_shoot():
    global can_shoot
    if can_shoot == False:
        can_shoot = True
    clock.schedule(allow_shoot, 1)
allow_shoot()