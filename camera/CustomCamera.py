import pgzrun
from pgzero.builtins import *

class Camera:
    
    
    def __init__(self, playerActor, WIDTH, HEIGHT):
        self.actor = playerActor
        self.width = WIDTH
        self.height = HEIGHT
        self.pos = (self.actor.x - self.width // 2, self.actor.y - self.height // 2)
        
        
    def set_camera_pos(self):
        #sets the view of the camera to center the player
        self.pos = (self.actor.x - self.width // 2, self.actor.y - self.height // 2)

    def draw_with_camera(self, drawActor):
        #We have to store the original values for our actor
        originX = drawActor.x
        originY = drawActor.y
    
        #this changes the actor's position based on the camera
        drawActor.x -= self.pos[0]
        drawActor.y -= self.pos[1]
    
        drawActor.draw()
    
        #We restore its original position after it is drawn for logic later
        #This works as camera is always changing to bigger or smaller values
        #thus, it will always be drawn to the correct spot we want.
        drawActor.x = originX
        drawActor.y = originY
    
    def draw_array_with_camera(self, drawActors):
        i = 0
        while i < len(drawActors):
            #We have to store the original values for our actor
            originX = drawActors[i].x
            originY = drawActors[i].y
        
            #this changes the actor's position based on the camera
            drawActors[i].x -= self.pos[0]
            drawActors[i].y -= self.pos[1]

            drawActors[i].draw()

            #We restore its original position after it is drawn for logic later
            #This works as camera is always changing to bigger or smaller values
            #thus, it will always be drawn to the correct spot we want.
            drawActors[i].x = originX
            drawActors[i].y = originY
            i += 1