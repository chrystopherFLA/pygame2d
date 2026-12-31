import pygame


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

player_pos = pygame.Vector2(0, 0)
player_size = 40
player = pygame.FRect(player_pos.x,player_pos.y, player_size, player_size)

COYOTE_TIME = 0.1
coyote_timer = 0.0
on_ground = False
velocity = pygame.Vector2(0, 0)
speed  = 300
gravity = 1200
MAX_FALL_SPEED = 600


walls = [pygame.FRect(200, 200, 200,30), pygame.FRect(0, 350, 600, 50)]
wall_color = "blue"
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
            if velocity.y < 0:
                velocity.y *= 0.5

    

    screen.fill("purple")


    
    velocity.y += gravity * delta_time 
    velocity.y = pygame.math.clamp(velocity.y, -1000, MAX_FALL_SPEED)


    keys = pygame.key.get_pressed()

    velocity.x = 0
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        velocity.x = speed
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        velocity.x = -speed
    if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and coyote_timer > 0 :
        velocity.y = -650
        on_ground = False
        coyote_timer = 0
    

    player_pos += velocity * delta_time
    
    
    
    
    player_pos.x = pygame.math.clamp(player_pos.x, 0, WIDTH - player_size)
    player.x = player_pos.x
    for wall in walls:
        if player.colliderect(wall):
        #if collision_check(player, wall):
            if velocity.x < 0:
                player.left = wall.right
            elif velocity.x > 0:
                player.right = wall.left  
            player_pos.x = player.x

    player_pos.y = pygame.math.clamp(player_pos.y, 0, HEIGHT - player_size)       
    player.y = player_pos.y
    on_ground = False
    for wall in walls:
        if player.colliderect(wall):
        #if collision_check(player, wall):
            if velocity.y < 0 :
                player.top = wall.bottom
                velocity.y = gravity * delta_time
            elif velocity.y > 0 :
                player.bottom = wall.top  
                on_ground = True
                velocity.y = 0
            player_pos.y = player.y

    if on_ground:
        coyote_timer = COYOTE_TIME
    else:
        coyote_timer -= delta_time
           
    print(player_pos)
    print(on_ground)
    print(velocity.y)
    for wall in walls:
        pygame.draw.rect(screen, "red", wall)

    pygame.draw.rect(screen, (0, 255, 255), player)



    
    pygame.display.flip()
    delta_time = clock.tick(60) / 1000

pygame.quit()

