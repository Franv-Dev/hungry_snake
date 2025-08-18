import pygame
import constantes

def inicio(ventana):
    ventana.fill(constantes.color_fondo)
    titulo = constantes.fuente_titulo.render("Hungry Snake", True, (255,255,255))
    start = constantes.fuente_ui.render("Presiona ENTER para jugar", True, (200,200,200))
    ventana.blit(titulo, titulo.get_rect(center=(constantes.width//2, constantes.height//3)))
    ventana.blit(start, start.get_rect(center=(constantes.width//2, constantes.height//2)))
    pygame.display.update()
