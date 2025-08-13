import pygame
import constantes
from personajes.perosnaje import Personaje
from personajes.cola import Cola
from personajes.food import Food
import random

pygame.init() #inicializar la libreria de pygame
ventana = pygame.display.set_mode((constantes.width,constantes.height))# mostrar juego
pygame.display.set_caption("Hungry snake")#nombre

#importar imagenes
player_image = pygame.image.load("assets//imagenes//player//snake.png").convert_alpha()#cargar imagen

#ajustar imagen
player_image = pygame.transform.scale(player_image,(player_image.get_width()*constantes.scala_personaje,player_image.get_height()*constantes.scala_personaje))

#cargar imagenes
img_cola = pygame.image.load("assets//imagenes//cola//cola.png").convert_alpha()
img_food = pygame.image.load("assets//imagenes//food//apple.png").convert_alpha()


#cargar serpiente
jugador = Personaje(50,50,player_image)
cola = Cola(img_cola)
segment_cola = []
food = Food(img_food)

#definir movimiento del personaje
mover_arriba,mover_abajo,mover_izquierda,mover_derecha = False,False,False,False

reloj = pygame.time.Clock() #controlar el frame rate(velocidad del personaje)
run = True
while run:
    reloj.tick(constantes.fps)
    ventana.fill(constantes.color_fondo)

    #velocidad de movimiento
    delta_x = 0
    delta_y = 0
    if mover_derecha == True:
        delta_x = constantes.velocidad

    if mover_izquierda == True:
        delta_x = -constantes.velocidad

    if mover_arriba == True:
        delta_y = -constantes.velocidad
    if mover_abajo == True:
        delta_y = constantes.velocidad

    jugador.movimiento(delta_x,delta_y)


    #comer manzana 
    if jugador.shape.colliderect(food.forma):
        jugador.crecer()
        new_segment=Cola(img_cola)
        if segment_cola:
            new_segment.forma.center = segment_cola[-1].forma.center
        else:
            new_segment.forma.center = jugador.shape.center
        segment_cola.append(new_segment)
        food.cambiar_posicion()

    #actualizar cola
    for i,segmento in enumerate(segment_cola):
        segmento.update(jugador,i)


    #eventos del juego
    for event in pygame.event.get(): # entrega todos los eventos que ocurrieron en el juego
        if event.type == pygame.QUIT: # condicion para cerrar juego
            run = False
        if event.type == pygame.KEYDOWN:# seleccionar teclas de movimiento
            if event.key == pygame.K_LEFT:
                mover_izquierda = True

            if event.key == pygame.K_RIGHT:
                mover_derecha = True
            if event.key == pygame.K_UP:
                mover_arriba = True
            if event.key == pygame.K_DOWN:
                mover_abajo = True

        if event.type == pygame.KEYUP:#cuando se suelta la tecla
            
            if event.key == pygame.K_LEFT:
                mover_izquierda = False
            if event.key == pygame.K_RIGHT:
                mover_derecha = False
            if event.key == pygame.K_UP:
                mover_arriba = False
            if event.key == pygame.K_DOWN:
                mover_abajo = False

    #dibujar objetos realizados
    food.Draw(ventana)
    for segmento in segment_cola:
        segmento.draw(ventana)
    jugador.Draw(ventana)
    pygame.display.update()

pygame.quit()#cerrar ventana


