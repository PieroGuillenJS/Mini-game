import pygame

pygame.init()

ventana = pygame.display.set_mode((800, 600)) #tamaño de la ventana
pygame.display.set_caption("Ping Pong") #título de la ventana

reloj = pygame.time.Clock() #reloj para controlar la velocidad de la pantalla
ejecutando = True

while ejecutando:
    for evento in pygame.event.get(): #recibe los eventos de la ventana
        if evento.type == pygame.QUIT:
            ejecutando = False

    ventana.fill((25, 25, 35)) #rellena la ventana con un color
    pygame.display.flip() #actualiza la ventana
    reloj.tick(60) #controla la velocidad de la pantalla a 60 fps

pygame.quit()