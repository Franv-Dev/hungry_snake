import pygame
import constantes
class Personaje():
    def __init__(self,x,y,image):
        self.flip = False
        self.image = image
        self.shape = pygame.Rect(0,0,constantes.ancho_personaje,constantes.alto_personaje) # forma del personaje
        self.shape.center = (x,y) # que se encuentre en esta posicion
        self.rotation = 0
        self.posiciones_anteriores = []
        self.longitud = 1
    
    def Draw(self,interfaz):#dibujar al personaje
        
        imagen_flip = pygame.transform.flip(self.image, self.flip,False)
        # interfaz.blit(imagen_flip,self.shape)
        #img_rotada = pygame.transform.rotate(imagen_flip,self.rotation)
        img_rotada = pygame.transform.rotate(imagen_flip,self.rotation)
        rect_rotado = img_rotada.get_rect(center = self.shape.center)
        interfaz.blit(img_rotada,rect_rotado)


    def movimiento(self,delta_x,delta_y):
        if delta_x<0:
            self.flip = True
        elif delta_x > 0:
            self.flip = False
    
        if delta_y < 0:
        # Movimiento hacia arriba
            if self.flip: # Si el personaje mira a la izquierda, la rotación para arriba es -90.
                self.rotation = -90
            else:        # Si el personaje mira a la derecha, la rotación para arriba es 90.
                self.rotation = 90
        elif delta_y > 0:
            
        # Movimiento hacia abajo
            if self.flip: # Si el personaje mira a la izquierda, la rotación para abajo es 90.
                self.rotation = 90
            else:        # Si el personaje mira a la derecha, la rotación para abajo es -90.
                self.rotation = -90
        else:
            
        # Si no hay movimiento vertical, la rotación es 0.
            self.rotation = 0

        
        self.shape.x += delta_x
        self.shape.y += delta_y

        # Guardar la posición actual en el historial
        self.posiciones_anteriores.append(self.shape.center)
        
        # Eliminar la posición más antigua si la serpiente ya es lo suficientemente larga
        if len(self.posiciones_anteriores) > self.longitud:
            self.posiciones_anteriores.pop(0)


    def crecer(self):
        self.longitud += 10