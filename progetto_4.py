import pygame
#inizio
pygame.init()
schermo = pygame.display.set_mode((1300,800))
clock = pygame.time.Clock()
#colori
nero = (0,0,0)
bianco = (255,255,255)
blu = (0,0,255)
rosso = (255,0,0)
verde = (0,255,0)
giallo = (255,255,0)
#personaggi
rettangolo = pygame.Rect(200,450,200,200)#persona
pallottola = pygame.Rect(300,450,100,100)#proiettile_
piattaforma = pygame.Rect(0,648,1300,20)#piattaforma
zombi_ = [pygame.Rect(800,450,250,200),pygame.Rect(1050,450,250,200),pygame.Rect(1300,450,250,200),pygame.Rect(1500,450,250,200)]#z
zombi_2 = [pygame.Rect(800,430,270,220),pygame.Rect(1050,430,270,220),pygame.Rect(1300,430,270,220),pygame.Rect(1500,430,270,220)]#z_2
zombi_3 = [pygame.Rect(800,400,300,250),pygame.Rect(1050,400,300,250),pygame.Rect(1300,400,300,250),pygame.Rect(1500,400,300,250)]#z_3
x = 1500
zombi_uccisi = 0
#fisica
livello_2 = False
livello_3 = False
monete = 0
if not livello_2 and not livello_3:
    danno = 0
ondata_2 = False
ondata_3 = False
tasto = False
toccato = False
running = True
spesa = False
rinizio = False
#musica
pygame.mixer.music.load("musica_gioco.wav")
pygame.mixer.music.play(-1)
#ciclo principale
while running:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            running = False
#condizioni
        if evento.type == pygame.MOUSEBUTTONDOWN:
            tasto = True
            velocita = 30
            pallottola.x = 300
            pallottola.y = 380
    for z in zombi_:
        if z.colliderect(rettangolo):
            toccato = True
    for z in zombi_2:
        if z.colliderect(rettangolo):
            toccato = True
    for z in zombi_3:
        if z.colliderect(rettangolo):
            toccato = True
    if tasto:
        pallottola.x += velocita
        if pallottola.x > 700:
            velocita -= 1
        if velocita < 0:
            velocita = 0
            tasto = False
        if not ondata_2 and not ondata_3:
            for z in zombi_:
                if pallottola.colliderect(z):
                   zombi_.remove(z)
                   tasto = False
                   monete += 10
                   zombi_.append(pygame.Rect(x,450,250,200))
                   zombi_uccisi += 1
        elif ondata_2:
            for z_2 in zombi_2:
                if pallottola.colliderect(z_2):
                    tasto = False
                    danno += 1
                    if danno > 1:
                        zombi_2.remove(z_2)
                        monete += 15
                        zombi_2.append(pygame.Rect(x,430,270,220))
                        zombi_uccisi += 1
                        if livello_2:
                            danno = 1
                        elif not livello_2:
                            danno = 0
        elif ondata_3:
            for z_3 in zombi_3:
                if pallottola.colliderect(z_3):
                    tasto = False
                    danno += 1
                    if danno > 2:
                        zombi_3.remove(z_3)
                        monete += 25
                        zombi_3.append(pygame.Rect(x,400,300,250))
                        zombi_uccisi += 1
                        if livello_3:
                            danno = 2
                        elif livello_2:
                            danno = 1
                        elif not livello_3:
                            danno = 0
    if zombi_uccisi > 20:
        ondata_2 = True
    if zombi_uccisi > 50:
        ondata_2 = False
        ondata_3 = True
#disegno
    if not toccato:
        sfondo_2 = pygame.image.load("sfondo_zombi_2.png")
        sfondo_2 = pygame.transform.scale(sfondo_2,(1300,800))
        schermo.blit(sfondo_2,(0,0))
        proiettile_ = pygame.image.load("proiettile.png")
        proiettile_ = pygame.transform.scale(proiettile_,(150,150))
        if not ondata_2 and not ondata_3:
            for z in zombi_:
                zombi = pygame.image.load("zombi.png")
                zombi = pygame.transform.scale(zombi,(250,200))
                schermo.blit(zombi,(z.x,z.y))
                z.x -= 5
        if ondata_2:
            for z_2 in zombi_2:
                zombi = pygame.image.load("zombi_2.png")
                zombi = pygame.transform.scale(zombi,(270,220))
                schermo.blit(zombi,(z_2.x,z_2.y))
                z_2.x -= 7
        if ondata_3:
            for z_3 in zombi_3:
                zombi = pygame.image.load("zombi.png")
                zombi = pygame.transform.scale(zombi,(300,250))
                schermo.blit(zombi,(z_3.x,z_3.y))
                z_3.x -= 7
        persona = pygame.image.load("persona_con_fucile.png")
        persona = pygame.transform.scale(persona,(250,200))
        schermo.blit(persona,(250,450))
        ind_monete = pygame.font.Font(None,60)
        ind_monete = ind_monete.render("monete: " + str(monete),True,giallo)
        schermo.blit(ind_monete,(550,80))
        if tasto:
            schermo.blit(proiettile_,(pallottola.x,500))
        indicatore = pygame.font.Font(None,70)
        if not ondata_2 and not ondata_3:
            indicatore = indicatore.render("1° ondata",True,nero)
            schermo.blit(indicatore,(100,80))
        if ondata_2:
            indicatore = indicatore.render("2° ondata",True,nero)
            schermo.blit(indicatore,(100,80))
        if ondata_3:
            indicatore = indicatore.render("3° ondata",True,nero)
            schermo.blit(indicatore,(100,80))
        pygame.draw.rect(schermo,nero,(piattaforma))
#schermata morte
    if toccato:
        sfondo = pygame.image.load("sfondo_zombi.png")
        sfondo = pygame.transform.scale(sfondo,(1300,800))
        schermo.blit(sfondo,(0,0))
        schermata_fine = pygame.font.Font(None,200)
        schermata_fine_ = schermata_fine.render("hai perso",True,rosso)
        schermo.blit(schermata_fine_,(350,270))
        pulsante = pygame.font.Font(None,70)
        pulsante = pulsante.render("RIGIOCA",True,rosso)
        sfondo_pulsante = pygame.Rect(500,450,300,100)
        pygame.draw.rect(schermo,nero,(sfondo_pulsante))
        schermo.blit(pulsante,(550,480))
        tasto_monete = pygame.Rect(500,600,300,100)
        pygame.draw.rect(schermo,giallo,(tasto_monete))
        monete_ = pygame.font.Font(None,70)
        if not livello_2 and not livello_3:
            monete_ = monete_.render("50",True,nero)
            schermo.blit(monete_,(610,630))
        elif livello_2 and not livello_3:
            monete_ = monete_.render("150",True,nero)
            schermo.blit(monete_,(600,630))
        elif livello_3:
            monete_ = monete_.render("300",True,nero)
            schermo.blit(monete_,(600,630))
        for evento in pygame.event.get():
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if not livello_2:
                    if sfondo_pulsante.collidepoint(pygame.mouse.get_pos()):
                        toccato = False
                        spesa = False
                        zombi_ = [pygame.Rect(800,450,250,200),pygame.Rect(1050,450,250,200),pygame.Rect(1300,450,250,200),pygame.Rect(1500,450,250,200)]
                if ondata_2:
                    if sfondo_pulsante.collidepoint(pygame.mouse.get_pos()):
                        toccato = False
                        spesa = False
                        zombi_2 = [pygame.Rect(800,430,270,220),pygame.Rect(1050,430,270,220),pygame.Rect(1300,430,270,220),pygame.Rect(1500,430,270,220)]
                if tasto_monete.collidepoint(pygame.mouse.get_pos()) and monete > 50 or tasto_monete.collidepoint(pygame.mouse.get_pos()) and monete == 50 and not spesa:
                    spesa = True
                    monete -= 50
                    livello_2 = True
                if ondata_3:
                    if sfondo_pulsante.collidepoint(pygame.mouse.get_pos()):
                        toccato = False
                        spesa = False
                        zombi_3 = [pygame.Rect(800,400,300,250),pygame.Rect(1050,400,300,250),pygame.Rect(1300,400,300,250),pygame.Rect(1500,400,300,250)]
                    if tasto_monete.collidepoint(pygame.mouse.get_pos()) and monete > 150 or tasto_monete.collidepoint(pygame.mouse.get_pos()) and monete == 150 and not spesa:
                        spesa = True
                        monete -= 150
                        livello_3 = True
    if livello_2:
        danno = 1
    if livello_3:
        danno = 2
    clock.tick(60)
    pygame.display.update()
pygame.quit()
