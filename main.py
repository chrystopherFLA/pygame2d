import pygame
from entities import player


def collision_check(rect1: pygame.Rect, rect2:pygame.Rect):
    return (rect1.left < rect2.right 
            and rect1.right > rect2.left 
            and rect1.top < rect2.bottom 
            and rect1.bottom > rect2.top
            )

WIDTH, HEIGHT = 600, 400

pygame.init()

screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption("SA")


COYOTE_TIME = 0.1
gravity = 1200
MAX_FALL_SPEED = 600

p1 = player.Player(0, 0, screen, 40, gravity, MAX_FALL_SPEED)


walls = [pygame.FRect(200, 200, 200,30), pygame.FRect(0, 350, 600, 50)]

clock = pygame.time.Clock()
delta_time = 0


loop = True
while loop:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            loop = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            loop = False
        elif event.type == pygame.KEYUP and event.key in (pygame.K_SPACE, pygame.K_UP):
            if p1.vel.y < 0:
                p1.vel.y *= 0.5

    

    screen.fill("purple")

    p1.update(300, delta_time,)

    p1.pos.x = pygame.math.clamp(p1.pos.x, 0, WIDTH - p1.size)
    p1.hitbox.x = p1.pos.x
    for wall in walls:
        if p1.hitbox.colliderect(wall):
        #if collision_check(player, wall):
            if p1.vel.x < 0:
                p1.hitbox.left = wall.right
            elif p1.vel.x > 0:
                p1.hitbox.right = wall.left  
            p1.pos.x = p1.hitbox.x

    p1.pos.y = pygame.math.clamp(p1.pos.y, 0, HEIGHT - p1.size)       
    p1.hitbox.y = p1.pos.y
    p1.on_ground = False
    for wall in walls:
        if p1.hitbox.colliderect(wall):
        #if collision_check(player, wall):
            if p1.vel.y < 0 :
                p1.hitbox.top = wall.bottom
                p1.vel.y = gravity * delta_time
            elif p1.vel.y > 0 :
                p1.hitbox.bottom = wall.top  
                p1.on_ground = True
                p1.vel.y = 0
            p1.pos.y = p1.hitbox.y

    if p1.on_ground:
        p1.coyote_timer = COYOTE_TIME
    else:
        p1.coyote_timer -= delta_time
           
    print(p1.pos)
    print(p1.on_ground)
    print(p1.vel.y)
    for wall in walls:
        pygame.draw.rect(screen, "red", wall)

    pygame.draw.rect(screen, (0, 255, 255), p1.hitbox)



    
    pygame.display.flip()
    delta_time = clock.tick(60) / 1000

pygame.quit()

