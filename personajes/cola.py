import pygame
import constantes
import math
class Cola():

    def __init__(self,img):
        self.img = img
        self.angulo = 0
        self.img_rotada = img
        self.forma = self.img_rotada.get_rect()#encapsula la imagen en un rectangulo

    
    def update(self,serpiente,indice_cola):
        paso_retraso = 2
        index_historial = (indice_cola + 1) * paso_retraso

        if len(serpiente.posiciones_anteriores) > index_historial:
            posicion_actual = serpiente.posiciones_anteriores[-index_historial]
            posicion_siguiente = serpiente.posiciones_anteriores[-(index_historial + 1)]

            # Calcular vector y ángulo
            direc_x = posicion_siguiente[0] - posicion_actual[0]
            direct_y = posicion_siguiente[1] - posicion_actual[1]
            angulo = math.degrees(math.atan2(-direct_y, direc_x))

            # Rotar imagen
            self.img_rotada = pygame.transform.rotate(self.img, angulo)
            self.forma = self.img_rotada.get_rect(center=posicion_actual)

    def draw(self,interfaz):
        interfaz.blit(self.img_rotada,self.forma)

