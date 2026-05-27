from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import random
import math

# Game variables
score = 0
lives = 3
game_over = False
player_x = 400
bullets = []
rocks = []
rock_spawn_timer = 0
ammo = 5
reload_timer = 0

class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.active = True

class Rock:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = random.randint(8, 15)
        self.active = True

def draw_player():
    """Draw the defender (boy with slingshot)"""
    # Body
    glColor3f(0.6, 0.4, 0.2)
    for i in range(int(player_x - 10), int(player_x + 10) + 1):
        for j in range(30, 55):
            glVertex2f(i, j)
    
    # Head
    glColor3f(1.0, 0.8, 0.6)
    for i in range(int(player_x - 8), int(player_x + 8) + 1):
        for j in range(55, 70):
            glVertex2f(i, j)
    
    # Eyes
    glColor3f(0, 0, 0)
    for i in range(-3, 0):
        for j in range(60, 63):
            glVertex2f(player_x + i, j)
    for i in range(1, 4):
        for j in range(60, 63):
            glVertex2f(player_x + i, j)
    
    # Hat
    glColor3f(0.8, 0.2, 0.2)
    for i in range(int(player_x - 12), int(player_x + 12) + 1):
        for j in range(70, 76):
            glVertex2f(i, j)
    
    # Slingshot
    glColor3f(0.5, 0.3, 0.1)
    # Y shape
    for i in range(int(player_x + 8), int(player_x + 15) + 1):
        glVertex2f(i, 50)
    for i in range(50, 65):
        glVertex2f(player_x + 12, i)
    # Rubber band
    glColor3f(0.8, 0.2, 0.2)
    for i in range(int(player_x + 12), int(player_x + 20) + 1):
        glVertex2f(i, 60)

def draw_bullet(bullet):
    """Draw a bullet/projectile"""
    glColor3f(1.0, 0.8, 0.0)
    for i in range(-2, 3):
        for j in range(-2, 3):
            glVertex2f(bullet.x + i, bullet.y + j)

def draw_rock(rock):
    """Draw a falling rock"""
    # Rock body
    glColor3f(0.5, 0.5, 0.5)
    for i in range(int(rock.x - rock.size), int(rock.x + rock.size) + 1):
        for j in range(int(rock.y - rock.size), int(rock.y + rock.size) + 1):
            if (i - rock.x)**2 + (j - rock.y)**2 <= rock.size**2:
                glVertex2f(i, j)
    
    # Rock highlights
    glColor3f(0.7, 0.7, 0.7)
    for i in range(int(rock.x - rock.size//2), int(rock.x + rock.size//2) + 1):
        for j in range(int(rock.y + rock.size//3), int(rock.y + rock.size) + 1):
            if (i - rock.x)**2 + (j - rock.y)**2 <= (rock.size-2)**2:
                glVertex2f(i, j)

def draw_village():
    """Draw the village background"""
    # Sky
    glColor3f(0.3, 0.5, 0.8)
    for i in range(0, 800):
        for j in range(300, 600):
            glVertex2f(i, j)
    
    # Ground
    glColor3f(0.2, 0.5, 0.2)
    for i in range(0, 800):
        for j in range(0, 100):
            glVertex2f(i, j)
    
    # Houses
    # House 1
    glColor3f(0.9, 0.7, 0.4)
    for i in range(80, 180):
        for j in range(100, 220):
            glVertex2f(i, j)
    glColor3f(0.6, 0.3, 0.1)
    for i in range(75, 185):
        for j in range(220, 260):
            glVertex2f(i, j)
    
    # House 2
    glColor3f(0.8, 0.6, 0.3)
    for i in range(600, 720):
        for j in range(100, 230):
            glVertex2f(i, j)
    glColor3f(0.6, 0.3, 0.1)
    for i in range(595, 725):
        for j in range(230, 275):
            glVertex2f(i, j)
    
    # Tree
    glColor3f(0.5, 0.3, 0.1)
    for i in range(350, 365):
        for j in range(100, 180):
            glVertex2f(i, j)
    glColor3f(0.0, 0.6, 0.0)
    for r in range(0, 30):
        for angle in range(0, 360, 10):
            rad = angle * 3.14159 / 180
            x = 357 + r * math.cos(rad)
            y = 180 + r * math.sin(rad)
            glVertex2f(x, y)

def draw_score():
    """Draw game info"""
    glColor3f(1, 1, 0)
    score_text = f"SCORE: {score}"
    glRasterPos2f(10, 580)
    for ch in score_text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))
    
    glColor3f(1, 0.5, 0)
    lives_text = f"LIVES: {lives}"
    glRasterPos2f(10, 555)
    for ch in lives_text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))
    
    glColor3f(0.8, 0.8, 1)
    ammo_text = f"AMMO: {ammo}"
    glRasterPos2f(10, 530)
    for ch in ammo_text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

def draw_instructions():
    """Draw controls"""
    glColor3f(0.8, 0.8, 0.8)
    glRasterPos2f(600, 580)
    for ch in "SPACE - Shoot":
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))
    glRasterPos2f(600, 560)
    for ch in "LEFT/RIGHT - Move":
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))
    glRasterPos2f(600, 540)
    for ch in "R - Restart":
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))

def draw_game_over():
    """Draw game over screen"""
    glColor3f(1, 0.2, 0.2)
    glRasterPos2f(280, 350)
    for ch in "GAME OVER!":
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_36, ord(ch))
    
    glColor3f(1, 1, 0)
    glRasterPos2f(290, 300)
    for ch in f"FINAL SCORE: {score}":
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_24, ord(ch))
    
    glColor3f(1, 1, 1)
    glRasterPos2f(310, 250)
    for ch in "Press R to Play Again":
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

def shoot():
    """Shoot a bullet"""
    global ammo
    if ammo > 0 and not game_over:
        bullets.append(Bullet(player_x + 15, 65))
        ammo -= 1

def update_game():
    """Update game logic"""
    global score, lives, game_over, rock_spawn_timer, ammo, reload_timer
    
    if game_over:
        return
    
    # Reload ammo over time
    if reload_timer > 0:
        reload_timer -= 1
    else:
        if ammo < 5:
            ammo = 5
            reload_timer = 0
    
    # Spawn rocks
    rock_spawn_timer += 1
    if rock_spawn_timer > 40:  # Spawn every 40 frames
        rock_spawn_timer = 0
        rock_x = random.randint(50, 750)
        rocks.append(Rock(rock_x, 550))
    
    # Update bullets
    for bullet in bullets[:]:
        bullet.x += 8  # Move bullet right
        bullet.y += 5  # Move bullet up
        if bullet.x > 800 or bullet.y > 600:
            bullets.remove(bullet)
    
    # Update rocks
    for rock in rocks[:]:
        rock.y -= 4  # Rock falls down
        if rock.y < 50:  # Rock hit ground
            rocks.remove(rock)
            lives -= 1
            if lives <= 0:
                game_over = True
                lives = 0
    
    # Check bullet-rock collisions
    for bullet in bullets[:]:
        for rock in rocks[:]:
            distance = math.sqrt((bullet.x - rock.x)**2 + (bullet.y - rock.y)**2)
            if distance < rock.size + 3:
                # Hit!
                bullets.remove(bullet)
                rocks.remove(rock)
                score += 10
                # Chance to get ammo
                if random.random() < 0.3:  # 30% chance
                    ammo = min(ammo + 1, 5)
                break

def keyboard(key, x, y):
    global game_over, score, lives, ammo, rocks, bullets
    
    if key == b'\x1b':  # ESC
        import sys
        sys.exit()
    elif key == b'r' or key == b'R':
        # Restart game
        game_over = False
        score = 0
        lives = 3
        ammo = 5
        rocks.clear()
        bullets.clear()
    elif key == b' ' and not game_over:  # SPACE to shoot
        shoot()

def special_keys(key, x, y):
    global player_x
    
    if not game_over:
        if key == GLUT_KEY_LEFT:
            player_x -= 20
            if player_x < 30:
                player_x = 30
        elif key == GLUT_KEY_RIGHT:
            player_x += 20
            if player_x > 770:
                player_x = 770

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 800, 600)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()  
    glOrtho(0, 800, 0, 600, 0, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    glBegin(GL_POINTS)
    
    # Draw everything
    draw_village()
    
    # Draw rocks
    for rock in rocks:
        draw_rock(rock)
    
    # Draw bullets
    for bullet in bullets:
        draw_bullet(bullet)
    
    draw_player()
    
    glEnd()
    
    # Draw UI
    draw_score()
    draw_instructions()
    
    if game_over:
        draw_game_over()
    
    glutSwapBuffers()
    glFlush()

def timer(value):
    update_game()
    glutPostRedisplay()
    glutTimerFunc(16, timer, 0)  # 60 FPS

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(800, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b'Village Defender - Protect Your Village!')
    
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special_keys)
    glutTimerFunc(16, timer, 0)
    
    glutMainLoop()

if __name__ == "__main__":
    main()