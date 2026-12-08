import pygame

class physicsEntity:#class for the entities
    
    def __init__(self,game, e_type, pos, size):#holds features that the entity will have
        self.game = game
        self.type = e_type
        self.pos = list(pos)
        self.size = size
        self.velocity = [0,0]
        self.collisions = {'up': False, 'down': False, 'right': False, 'left': False}#this will help to track when the player is touching a tile

        self.action = ''
        self.anim_offset = (-10,-8)
        self.flip = False
        self.set_action('idle')


    def rect(self):
        return pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])#creates a rectangle where its used to check for collisions

    def set_action(self, action):
        if action != self.action:
            self.action = action
            self.animation = self.game.assets[self.type + '/' + self.action].copy()

    def update(self, tilemap, movement = (0,0)):#this will be used to update the positioning
        self.collisions = {'up': False, 'down': False, 'right': False, 'left': False}#used to calculate player movement
        
        frame_movement = (movement[0] + self.velocity[0], movement[1] + self.velocity[1])#combines the movement with the enemies velocity

        self.pos[0] += frame_movement[0]#calculate and update the new x coordinate
        entity_rect = self.rect()#rectangle represents player new position
        
        for rect in tilemap.physics_rects_around(self.pos):#checks if nearby tiles can make collisions
            if entity_rect.colliderect(rect):#check if player rec touching a tile
                if frame_movement[0] > 0:#check if player move right
                    entity_rect.right = rect.left#moves player
                    self.collisions['right'] = True#records whether player has collided on right
                elif frame_movement[0] < 0:
                    entity_rect.left = rect.right
                    self.collisions['left'] = True
                    
                self.pos[0] = entity_rect.x
        
        
        self.pos[1] += frame_movement[1]#calculate and update the new y coordinate
        entity_rect = self.rect()
        
        for rect in tilemap.physics_rects_around(self.pos):
            if entity_rect.colliderect(rect):
                if frame_movement[1] > 0:
                    entity_rect.bottom = rect.top
                    self.collisions['down'] = True
                    
                elif frame_movement[1] < 0:
                    entity_rect.top = rect.bottom
                    self.collisions['up'] = True
                self.pos[1] = entity_rect.y


        #updates the facng direction
        if movement[0] > 0:
            self.flip = False
        elif movement[0] < 0:
            self.flip = True

        #gravity
        self.velocity[1] = min(5, self.velocity[1] + 0.1)#makes it so that with eahc new frame, it's speed will increase by 0.1
        #this is limited to a speed of 5

        if self.collisions['down'] or self.collisions['up']:#check if collide with something up or down
            self.velocity[1] = 0#stop if hit something

        self.animation.update()
        
    def render(self, surf, offset = (0,0)):#draws the entity onto the surface
        image = pygame.transform.flip(self.animation.img(), self.flip, False)
        image = pygame.transform.scale(image, (32, 32))
        image = pygame.transform.scale(image, (32, 32))

        surf.blit(image, (self.pos[0] - offset[0] + self.anim_offset[0], self.pos[1] - offset[1] + self.anim_offset[1]))#outputs the flipped image
        
class Player(physicsEntity):
    def __init__(self, game, pos, size):
        super().__init__(game, 'player', pos, size)
        self.air_time = 0#used to keep track of how long the player stays in the air
        self.jumps = 2#gives two jumps before the player will ahve to touch the ground again

    def update(self, tilemap, movement=(0,0)):#used to update the player animations, collisions and physics
        super().update(tilemap, movement=movement)#runs physics
        self.air_time += 1#used to increase how many times the player has been in the air
        if self.collisions['down']:#resets the whole things so that you have more jumps after touching the ground
               self.air_time = 0
               self.jumps = 2

        if self.air_time > 4:#makes animation happen for when the player is in the air so jump animation
               self.set_action('jump')
        elif movement[0] != 0:#if moving left or right then use the run animation
            self.set_action('run')
        else:
            self.set_action('idle')#the idle animation

    def jump(self):#function for when the player jumps
        if self.jumps:
            self.velocity[1] = -3#moves player up
            self.jumps -= 1#minus ine available jump
            self.air_time = 5#used so that the code knows that the player is in the air

    def dash(self):
        if self.dash:
            self.velocity[]