# Vadība: bultiņu taustiņi (← ↑ ↓ →). Mērķis: savākt dzeltenās monētas!

import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI (DROŠI MAINI ŠĪS VĒRTĪBAS!) ---
PLATUMS = 1800
AUGSTUMS = 800
FONA_KRASA = (25, 40, 45)        # Tumši zils fons (R, G, B)
SPELETAJA_KRASA = (50, 200, 90) # Zaļš spēlētājs
MONETAS_KRASA = (255, 215, 80)    # Zelta monēta
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
ATRUMS = 8                       # Spēlētāja kustības ātrums

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu vācējs v0.2")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("verdana", 24, bold=True)
mazais_fonts = pygame.font.SysFont("verdana", 18)

bilde = pygame.image.load("tels.png")
bilde = pygame.transform.scale(bilde, (40, 40))
skana = pygame.mixer.Sound("moneta.wav")


# Spēlētājs un monēta kā taisnstūri: (x, y, platums, augstums)


speletajs = pygame.Rect(random.randint(0, PLATUMS - 40), random.randint(50, AUGSTUMS - 40), 40, 40)
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 45), 25, 25)
skerslis = pygame.Rect(250, 120, 45, 45)
punkti = 0

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    # A) Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # B) Spēlētāja kustība ar bultiņām (un loga robežu pārbaude)
    taustini = pygame.key.get_pressed()
    if punkti < 10:
        if taustini[pygame.K_LEFT] and speletajs.left > 0:
            speletajs.x -= ATRUMS
        if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
            speletajs.x += ATRUMS
        if taustini[pygame.K_UP] and speletajs.top > 0:
            speletajs.y -= ATRUMS
        if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
            speletajs.y += ATRUMS

    # C) Sadursmes pārbaude: vai spēlētājs pieskārās monētai? vai ari vai pieskaras skerslim
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 45)
        skana.play()
        

    if speletajs.colliderect(skerslis) and punkti > 0:
        punkti -= 1
        skerslis.x = random.randint(20, PLATUMS - 65)
        skerslis.y = random.randint(50, AUGSTUMS - 65)



    # D) Zīmēšana uz ekrāna
    ekrans.fill(FONA_KRASA)
    ekrans.blit(bilde, speletajs)
    pygame.draw.ellipse(ekrans, MONETAS_KRASA, moneta)
    pygame.draw.rect(ekrans, (220,50,50), skerslis)


    # PARBAUDA VAI IR VAIRAK PAR X PUNKTIEM UN JA IR TAD PARADA KA UZVARA
    if punkti >= 10:
        uzvara = fonts.render("Tu uzvarēji", True, (255, 215, 0))
        ekrans.blit(uzvara, (PLATUMS // 2 - 90, AUGSTUMS // 2 - 20))


    teksts = fonts.render(f"Punkti: {punkti}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))

    norade = mazais_fonts.render("Vadība: bultiņas | Mērķis: 10 p. Ja pieskaries sarkanajam -1 punkts", True, (200, 200, 200))
    ekrans.blit(norade, (PLATUMS - norade.get_width() - 15, 14))


    pygame.display.flip()
    pulkstenis.tick(60)  # 60 kadri sekundē (FPS)






pygame.quit()