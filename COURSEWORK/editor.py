import pygame#library added

#seen below is what is used to import files so that things like classes and functions can be done
from utility import load_image, load_images, Animation
from entities import physicsEntity, Player
from tileMap import Tilemap

RENDER_SCALE = 2.0 #rendering scale will be times 2

class Editor:#class is called Editor
    def __init__(self):#the constructor for the class

        pygame.init()#gets pygame ready
        
        self.screen = pygame.display.set_mode((640, 480))#will control how big and small the display of the game will be
        self.display = pygame.Surface((320,240))#seperate window

        self.clock = pygame.time.Clock()#this will be used later to controls the frame rate of my game

        #this is a dictionary which is created called assets
        self.assets = {
            'dirt': [pygame.transform.scale(load_image('background.png/dirt.png'),(16,16))],
            'grass': [pygame.transform.scale(load_image('background.png/grass_top.png'),(16,16))],
            'stone': [pygame.transform.scale(load_image('background.png/rough_dirt.png'),(16,16))]
        }

        self.movement = [False,False,False,False]#these will be used to represent whetehr the up,down,left or right key has been chosen
        self.tilemap = Tilemap(self, tile_size=16)#creates an object from tilemap

        try:
            self.tilemap.load('map.json')
        except FileNotFoundError:
            pass

        self.scroll = [0,0]#this is the location that the camera will be at so very top left of screen

        self.tile_list = list(self.assets)#the keys / pairs within the assets are truned into lists
        self.tile_group = 0#the type of tiles chosen so the grass or dirt tiles
        self.tile_variant = 0#the type of different grasses / dirt

        self.clicking = False#stores if left mouse button pressed
        self.right_clicking = False#stores if right mouse button pressed
        self.shift = False#stores if the shift button pressed
        self.ongrid = True
        
        
    def run(self):#function called run is made
        while True:#repeats indefinetely
            self.display.fill((0,0,0))#colour black

            self.scroll[0] += (self.movement[1] - self.movement[0]) * 2#this is for the x axis where there are the keys for right and left
            self.scroll[1] += (self.movement[3] - self.movement[2]) * 2#this is for the y axis as there are the keys for down and up

            render_scroll = (int(self.scroll[0]), int(self.scroll[1])) 

            self.tilemap.render(self.display, offset=render_scroll)

            current_tile_img = self.assets[self.tile_list[self.tile_group]][self.tile_variant].copy()#so the currently selected tile is chosen and then made a copy of
            current_tile_img.set_alpha(100)#this will make the tile slightly transparent

            mpos = pygame.mouse.get_pos()
            mpos = (mpos[0] / RENDER_SCALE, mpos[1] / RENDER_SCALE)
            tile_pos = (int((mpos[0] + self.scroll[0]) // self.tilemap.tile_size), int((mpos[1] + self.scroll[1]) // self.tilemap.tile_size))

            if self.ongrid:
                self.display.blit(current_tile_img, (tile_pos[0] * self.tilemap.tile_size - self.scroll[0], tile_pos[1] * self.tilemap.tile_size - self.scroll[1]))
            else:
                self.display.blit(current_tile_img, mpos)
            if self.clicking and self.ongrid:
                
                self.tilemap.tilemap[str(tile_pos[0]) + ';' + str(tile_pos[1])] = {'type':self.tile_list[self.tile_group], 'variant': self.tile_variant, 'pos': tile_pos}
            if self.right_clicking:
                tile_loc = str(tile_pos[0]) + ';' + str(tile_pos[1])
                if tile_loc in self.tilemap.tilemap:
                    del self.tilemap.tilemap[tile_loc]
                for tile in self.tilemap.offgrid_tiles.copy():
                    tile_img = self.assets[tile['type']][tile['variant']]
                    tile_r = pygame.Rect(tile['pos'][0] - self.scroll[0], tile['pos'][1] - self.scroll[1], tile_img.get_width(), tile_img.get_height())
                    if tile_r.collidepoint(mpos):
                        self.tilemap.offgrid_tiles.remove(tile)
            
            self.display.blit(current_tile_img, (5,5))#simply the position thta the tiles will appear on the screen so alomst at the top left corner
            
            for event in pygame.event.get():#goes through all the events and then goes throguh each and every one
                if event.type == pygame.QUIT:#checks if the X has been pressed
                    pygame.quit()#if so then the game is closed

                if event.type == pygame.MOUSEBUTTONDOWN:#checks if mouse button has been pressed
                    if event.button == 1:#so if left mouse button is pressed then 
                        self.clicking = True#it is recorded
                        if not self.ongrid:
                            self.tilemap.offgrid_tiles.append({'type': self.tile_list[self.tile_group], 'variant': self.tile_variant, 'pos':(mpos[0] + self.scroll[0], mpos[1] + self.scroll[1])})
                    if event.button == 3:#if the right mouse button has been pressed then 
                        self.right_clicking = True#it is recorded
                    if self.shift:
                        if event.button == 4:#this part will go through the variants of the tiles 
                            self.tile_variant = (self.tile_variant - 1) % len(self.assets[self.tile_list[self.tile_group]])
                        if event.button == 5:
                            self.tile_variant = (self.tile_variant + 1) % len(self.assets[self.tile_list[self.tile_group]])
                    else:
                        if event.button == 4:#this part will go through the possible tiles that are available
                            self.tile_group = (self.tile_group - 1) % len(self.tile_list)
                            self.tile_variant = 0
                        if event.button == 5:
                            self.tile_group = (self.tile_group + 1) % len(self.tile_list)
                            self.tile_variant = 0
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.clicking = False
                    if event.button == 3:
                        self.right_clicking = False
                
########this part will check if the key has been pressed down
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        self.movement[0] = True
                    if event.key == pygame.K_d:
                        self.movement[1] = True
                    if event.key == pygame.K_w:
                        self.movement[2] = True
                    if event.key == pygame.K_s:
                        self.movement[3] = True
                    if event.key == pygame.K_g:
                        self.ongrid = not self.ongrid
                    if event.key == pygame.K_o:
                        self.tilemap.save('map.json')
                    if event.key == pygame.K_LSHIFT:
                        self.shift = True

########    this part will check if key has been released                                          
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_a:
                        self.movement[0] = False
                    if event.key == pygame.K_d:
                        self.movement[1] = False
                    if event.key == pygame.K_w:
                        self.movement[2] = False
                    if event.key == pygame.K_s:
                        self.movement[3] = False
                    if event.key == pygame.K_LSHIFT:
                        self.shift = False
                        
            self.screen.blit(self.display, (0, 0))
            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))#makes the smaller display bigger
            pygame.display.update()#updates the window
            self.clock.tick(60)#limit frame rate


Editor().run()
pygame.quit()

#######everything above copied into new file called editor from the main code(with small changes made#######

#change