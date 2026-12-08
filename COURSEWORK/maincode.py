import pygame


#seen below is what is used to import files so that things like classes and functions can be done
from utility import load_image, load_images, Animation
from entities import physicsEntity, Player
from tileMap import Tilemap


class Game:#class is called Game
    def __init__(self):

        pygame.init()
        
        self.screen = pygame.display.set_mode((640, 480))#will control how big and small the display of the game will be
        self.display = pygame.display.set_mode((640, 480))
        self.display = pygame.Surface((320,240))#seperate window

        self.clock = pygame.time.Clock()

        self.movement = [False,False]#tracks what keys have been pressed

        #this is a dictionary that stores the pairs of values
        self.assets = {
            #'dirt': [load_image('background.png/dirt.png')],
            #'grass': [load_image('background.png/grass_top.png')],
            #'stone': [load_image('background.png/rough_dirt.png')],
            'dirt': [pygame.transform.scale(load_image('background.png/dirt.png'),(16,16))],
            'grass': [pygame.transform.scale(load_image('background.png/grass_top.png'),(16,16))],
            'stone': [pygame.transform.scale(load_image('background.png/rough_dirt.png'),(16,16))],
            'player': load_image('player/preview.png'),
            'background': load_image('background.png/morningsky.png'),
            'player/idle': Animation(load_images('player/idle'), img_dur=6),
            'player/run': Animation(load_images('player/run'), img_dur=4),
            'player/jump': Animation(load_images('player/jump'))
        }

        self.player = Player(self, (50,50), (12,16))#this controls the position of the entity as well as the size of it
 
        self.tilemap = Tilemap(self, tile_size=16)#makes the tiles a specific size
        self.tilemap.load('map.json')

        self.scroll = [0,0]#this is the location that the camera will be at so very top left of screen
        
    def run(self):
        while True:
            self.display.blit(self.assets['background'], (0,0))

            self.scroll[0] += (self.player.rect().centerx - self.display.get_width() / 2 - self.scroll[0]) / 30#put simply this will put the camera where we want it to be for x coordinate
            self.scroll[1] += (self.player.rect().centery - self.display.get_height() / 2 - self.scroll[1]) / 30#same thing as above put for y coordinate
            render_scroll = (int(self.scroll[0]), int(self.scroll[1])) 
            
            self.tilemap.render(self.display, offset = render_scroll)#makes the tiles appear on the smaller display


            speed = 1.5
            self.player.update(self.tilemap, ((self.movement[1] - self.movement[0])*speed, 0))#update player position
            self.player.render(self.display, offset = render_scroll)

            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
########
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.movement[0] = True
                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = True
                    if event.key == pygame.K_UP:    
                        self.player.jump()
                    if event.key == pygame.K_x:
                        self.player.dash()
#The keys that will control the movement                        
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT:
                        self.movement[0] = False
                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = False
#########
                        
            self.screen.blit(self.display, (0, 0))
            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))#makes the smaller display bigger
            pygame.display.update()#updates the window
            self.clock.tick(60)#limit frame rate


Game().run()
pygame.quit()
