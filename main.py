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

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
player_size = 40
player = pygame.Rect(player_pos.x,player_pos.y, player_size, player_size)
speed = 300

walls = [pygame.Rect(100, 50, 200,30)]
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

    

    screen.fill("purple")
    

    keys = pygame.key.get_pressed()


    direction = pygame.Vector2(0,0)
    
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        direction.y = -1   
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        direction.y = 1    
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        direction.x = 1
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        direction.x = -1

    

    if direction.length()  != 0 :
        direction = direction.normalize()

    player_pos += direction * speed * delta_time
    player_pos.x = pygame.math.clamp(player_pos.x, 0, WIDTH - player_size)
    player_pos.y = pygame.math.clamp(player_pos.y, 0, HEIGHT - player_size)
    
    

    player.x = player_pos.x
    for wall in walls:
        #if player.colliderect(wall):
        if collision_check(player, wall):
            if direction.x < 0 :
                player.left = wall.right
            elif direction.x > 0 :
                player.right = wall.left  
        player_pos.x = player.x
            
    player.y = player_pos.y
    for wall in walls:
        #if player.colliderect(wall):
        if collision_check(player, wall):
            if direction.y < 0 :
                player.top = wall.bottom
            elif direction.y > 0 :
                player.bottom = wall.top  

        player_pos.y = player.y           
    
    for wall in walls:
        pygame.draw.rect(screen, "red", wall)

    pygame.draw.rect(screen, (0, 255, 255), player)



    
    pygame.display.flip()
    delta_time = clock.tick(60) / 1000

pygame.quit()

