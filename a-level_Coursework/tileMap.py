import pygame
import json

NEIGHBOUR_OFFSET = [(-1,0),(-1,-1),(0,-1),(1,-1),(1,0),(0,0),(-1,1),(0,1),(1,1)]
PHYSICS_TILES = {'grass','dirt','stone'}


class Tilemap:#class called Tilemap made
    def __init__(self, game, tile_size=16):#tile size automatically 16 by 16
        self.game = game
        self.tile_size = tile_size
        self.tilemap = {}
        self.offgrid_tiles = []

        #previous code for making a cross of tiles for a small ledge
        #for i in range(10):
            #self.tilemap[str(3+i)+';10'] = {'type':'grass','variant':0,'pos':(3+i,10)}#makes a grass tile appear horizontally
            #self.tilemap[str(10)+ ';' + str(5 + i)] = {'type':'stone','variant':0,'pos':(10,5+i)}#makes dirt appear vertically

    def tiles_around(self, pos):
        tiles = []
        tile_loc = (int(pos[0] // self.tile_size), int(pos[1] // self.tile_size))
        for offset in NEIGHBOUR_OFFSET:
            check_loc = str(tile_loc[0] + offset[0]) + ';' + str(tile_loc[1] + offset[1])
            if check_loc in self.tilemap:
                tiles.append(self.tilemap[check_loc])
        return tiles

    def save(self, path):
        f = open(path, 'w')
        json.dump({'tilemap': self.tilemap, 'tile_size': self.tile_size, 'offgrid': self.offgrid_tiles}, f)
        f.close()

    def load(self, path):
        f = open(path, 'r')
        map_data = json.load(f)
        f.close()

        self.tilemap = map_data['tilemap']
        self.tile_size = map_data['tile_size']
        self.offgrid_tiles = map_data['offgrid']

    def physics_rects_around(self, pos):
        rects = []
        for tile in self.tiles_around(pos):
            if tile['type'] in PHYSICS_TILES:
                rects.append(pygame.Rect(tile['pos'][0] * self.tile_size, tile['pos'][1] * self.tile_size, self.tile_size, self.tile_size))
        return rects        
 
    def render(self, surf, offset = (0,0)):#makes the tile be drawn onto a surface
        for tile in self.offgrid_tiles:
            surf.blit(self.game.assets[tile['type']][tile['variant']], (tile['pos'][0] - offset[0], tile['pos'][1] - offset[1]))
         
        for loc in self.tilemap:
            tile = self.tilemap[loc]#get information from dictionary
            surf.blit(self.game.assets[tile['type']][tile['variant']], (tile['pos'][0] * self.tile_size - offset[0], tile['pos'][1] * self.tile_size - offset[1]))#draws the tile onto the screen by getting the image


####section used to show the collision boxes arounf the user
        #for rect in self.physics_rects_around(self.game.player.pos):
            #pygame.draw.rect(surf,(255, 0, 0),(rect.x - offset[0],rect.y - offset[1],rect.width,rect.height),1)
