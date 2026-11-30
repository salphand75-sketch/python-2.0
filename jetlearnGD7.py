import pgzrun
import random

HEIGHT = 800
WIDTH = 650

spaceship = Actor("spaceship.png")
spaceship.pos = (325, 700) 

health = 100
wave_count = 0
score = 0
aliens = []
bullets = []
BossBullets = []
alien_bullets = []
boss = None
healthreduction = 0 
hearts_left = 6
heart1 = Actor("heart.png")
heart1.pos = (20,20)
heart2 = Actor("heart.png")
heart2.pos = (50,20)
heart3 = Actor("heart.png")
heart3.pos = (80,20)
halfheart = Actor("halfheart.png")
def alienspawn():
    global wave_count, boss, health
    if wave_count == 1:
        health = 100
        wave_count = 0
        boss = Actor("alien-boss.png")
        boss.pos = (325,100)
        clock.schedule(alienspawn, 36)   
    elif boss == None:
        for i in range(6):
            for j in range(8):
                alien = Actor("alien.png")
                alien.x = (j + 1) * 75 
                alien.y = i * 50 - 50
                aliens.append(alien)
        wave_count += 1  
        clock.schedule(alienspawn, 18)    
        
    

alienspawn()

def on_key_down(key):
    if key == keys.SPACE:
        bullet = Actor("blaster.png")
        bullet.pos = (spaceship.x, spaceship.y - 20)
        bullets.append(bullet)

def alien_shoot():
    if  hearts_left >0 and len(aliens) > 0:
        shooter = random.choice(aliens)
        alien_bullet = Actor("blaster2.png") 
        alien_bullet.pos = shooter.pos
        alien_bullets.append(alien_bullet)
    clock.schedule(alien_shoot, 3)

def boss_shoot():
    if  hearts_left >0 and boss != None:
        BossBullet = Actor("bossbullet.png") 
        BossBullet.pos = boss.pos
        BossBullets.append(BossBullet)
    clock.schedule(boss_shoot, random.randint(1,2))
boss_shoot()
def draw():
    screen.blit("space.jpg", (0, -100))
    if boss != None:
        boss.draw()
    for bullet in bullets:
        bullet.draw()
    for BossBullet in BossBullets:
        BossBullet.draw()
    for alien_bullet in alien_bullets:
        alien_bullet.draw()
    if hearts_left >0:
        spaceship.draw()
    for alien in aliens:
        alien.draw()
    if hearts_left >= 2:
        heart1.image = "heart.png" 
        heart1.draw()
    elif hearts_left == 1:
        heart1.image = "halfheart.png"
        heart1.draw()
    if hearts_left >= 4:
        heart2.image = "heart.png"
        heart2.draw()
    elif hearts_left == 3:
        heart2.image = "halfheart.png"
        heart2.draw()
    if hearts_left >= 6:
        heart3.image = "heart.png"
        heart3.draw()
    elif hearts_left == 5:
        heart3.image = "halfheart.png"
        heart3.draw()
    if hearts_left == 0:
        screen.blit("space.jpg", (0, -100))
        spaceship.draw()
        screen.blit("game_over.png",(50,75))   
        return 
    screen.draw.text("Your score: " + str(score),(450,30),color="white", fontsize =30)
        

def update():
    global healthreduction, hearts_left, score, boss, health
    if hearts_left == 0:
        return     
    if keyboard.a and spaceship.x > 25:
        spaceship.x -= 5
    if keyboard.d and spaceship.x < WIDTH - 25:
        spaceship.x += 5 
    for alien in aliens:
        alien.y += 0.5
        if alien.y > HEIGHT:
            aliens.remove(alien)
            healthreduction += 1
            if healthreduction == 10:
                hearts_left = hearts_left - 1
                healthreduction = 0
    if boss != None:
        boss.y +=0.3
        if boss.y > HEIGHT:
            boss = None
            hearts_left -=2
            alienspawn()
        for bullet in bullets[:]:
            if bullet.colliderect(boss):
                health -= 2
                bullets.remove(bullet)
        if health <= 0:
            boss = None
            score += 50000
            alienspawn()
    for bullet in bullets[:]:
        bullet.y -= 3
        if bullet.y < 0:
            bullets.remove(bullet)
            continue
        for alien in aliens[:]:
            if bullet.colliderect(alien) and alien in aliens and bullet in bullets:
                aliens.remove(alien)
                bullets.remove(bullet)
                score += 100
    for BossBullet in BossBullets[:]:
        BossBullet.y += 6
        if BossBullet.y > HEIGHT:
            BossBullets.remove(BossBullet)
            continue
        if BossBullet.colliderect(spaceship):
            BossBullets.remove(BossBullet)
            hearts_left = hearts_left - 1

    for alien_bullet in alien_bullets[:]:
        alien_bullet.y += 4
        if alien_bullet.y > HEIGHT:
            alien_bullets.remove(alien_bullet)
            continue
        if alien_bullet.colliderect(spaceship):
            alien_bullets.remove(alien_bullet)
            hearts_left = hearts_left - 1
alien_shoot()
pgzrun.go()