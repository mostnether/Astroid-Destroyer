import pygame
import random
#Sprites draw and update
class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.image = sprite_sheet.subsurface(15,10,135,134).convert_alpha()
        self.rect = self.image.get_frect(center = (WINDOW_WIDTH/2+50,WINDOW_HEIGHT/2+80))
        self.player_direction = pygame.math.Vector2(0,0)
        self.player_speed = 200
        # cooldown
        self.can_shoot = True
        self.laser_shoot_time = 0
        self.cooldown_duration = 400

    def laser_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.laser_shoot_time >= self.cooldown_duration:
                            self.can_shoot = True
            
        
         

    def update(self, dt):
        #pygame.key
        
            keys = pygame.key.get_pressed()
            self.player_direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT]) 
            self.player_direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP]) 
            if self.player_direction:
                self.player_direction = self.player_direction.normalize()
            self.rect.center += self.player_direction * self.player_speed * dt
            
            recent_keys = pygame.key.get_just_pressed()
            if recent_keys[pygame.K_SPACE] and self.can_shoot:
               Laser(laser_surf, self.rect.midtop, all_sprites)
               self.can_shoot = False
               self.laser_shoot_time = pygame.time.get_ticks()
            
            self.laser_timer()
            current_time = pygame.time.get_ticks()
            
class Star(pygame.sprite.Sprite):
    def __init__(self, groups, star_surface):
        super().__init__(groups)
        self.image = star_surface
        self.rect = self.image.get_frect(center = (random.randint(0, WINDOW_WIDTH), random.randint(0, WINDOW_HEIGHT)))
        # expression for value in iterable if condition
        
class Laser(pygame.sprite.Sprite):
     def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image =surf
        self.rect = self.image.get_frect(midbottom = pos)

     def update(self, dt):
      self.rect.centery -= 400 * dt
      if self.rect.bottom < 0 :
           self.kill()
     

          
    

pygame.init()

WINDOW_WIDTH = 640
WINDOW_HEIGHT  = 600
display_surface = pygame.display.set_mode((WINDOW_WIDTH ,WINDOW_HEIGHT ))
pygame.display.set_caption("Astroid Destroyer")
sprite_sheet = pygame.image.load("resources/assets-bck.png")


laser_surf = pygame.image.load("resources/laser4.png").convert_alpha()
laser_rect = laser_surf.get_frect(bottomleft= (20, WINDOW_HEIGHT -20))
star_surface = pygame.image.load("resources/star_base.png").convert_alpha()
astroid_surf = sprite_sheet.subsurface(13,274,200,200).convert_alpha()
astroid_rect = astroid_surf.get_frect(center = (WINDOW_WIDTH/2,WINDOW_HEIGHT/2))
all_sprites = pygame.sprite.Group()
for i in range(20):
        Star(all_sprites, star_surface)
player = Player(all_sprites) 

#player_surf = sprite_sheet.subsurface(15,10,135,134).convert_alpha()
#player_rect = player_surf.get_frect(center = (WINDOW_WIDTH/2+50,WINDOW_HEIGHT/2+80))

running = True
clock = pygame.time.Clock()

##CUSTOM events -> meteor events

meteor_event = pygame.event.custom_type()
pygame.time.set_timer(meteor_event, 500)


x = 100
while running:
    dt = clock.tick(60)/1000
    #print(dt)
    #print(clock.get_fps())
    #event loop
    for event in pygame.event.get():
        if event.type == 256:
            running = False
        if event.type == meteor_event:
             print("create meteor")
        
        #if event.type == pygame.MOUSEMOTION:
        #    print(event.pos)
        #    player_rect.center = event.pos
    
    #pygame.mouse
    #print(pygame.mouse.get_pos())
    #print(pygame.mouse.get_pressed())
    #print(pygame.mouse.get_rel())


#   Groups can need to update(update calls your sprite update code) and draw
    all_sprites.update(dt)
   
    #draw the game
    #draw stars
    display_surface.fill("black")
    



    #display_surface.blit(astroid_surf, astroid_rect)
    #display_surface.blit(laser_surf, laser_rect)
    #display_surface.blit(player.image, player.rect)
    all_sprites.draw(display_surface)
    pygame.display.flip()


pygame.quit() 
        
#surface = image in memory


