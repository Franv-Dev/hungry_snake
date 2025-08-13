import pygame
import constantes
import random
class Food():
    def __init__(self,img):
        self.img = img
        self.forma = self.img.get_rect()
        self.cambiar_posicion()

    
    def cambiar_posicion(self):
        max_x = max(0, constantes.width - self.forma.width)
        max_y = max(0, constantes.height - self.forma.height)#asegurar para que no den numeros negativos
        self.forma.x = random.randint(0,max_x)
        self.forma.y = random.randint(0,max_y)

    
    def Draw(self,interfaz):
        interfaz.blit(self.img,self.forma)