from gamelib import *


#Wizard Movement
def wizard_movement():
    wizard.draw()
  
    # Movement Code ( A and D )
# ------------------------------------------------------
    if (keys.Pressed[K_d] and not keys.Pressed[K_a] and not keys.Pressed[K_w]
        and not keys.Pressed[K_s]):
        #game.scrollBackground("left",2)
        wizard.x += 2
        wizard.images = wizardD.images
    else:
        wizard.images = wizardIdle.images
    if (keys.Pressed[K_d] and keys.Pressed[K_LSHIFT]
        and not keys.Pressed[K_a]and not keys.Pressed[K_w] and not keys.Pressed[K_s]):
        #game.scrollBackground("left",3)
        wizard.x += 3
        wizard.images = wizardrunD.images
# ------------------------------------------------------      
# ------------------------------------------------------
    if (keys.Pressed[K_a] and not keys.Pressed[K_d] and not keys.Pressed[K_w]
        and not keys.Pressed[K_s]):
        #game.scrollBackground("right",2)
        wizard.x -= 2
        wizard.images = wizardA.images
        
    if (keys.Pressed[K_a] and keys.Pressed[K_LSHIFT]
        and not keys.Pressed[K_d] and not keys.Pressed[K_w]
        and not keys.Pressed[K_s]):
        #game.scrollBackground("right",3)
        wizard.x -= 3
        wizard.images = wizardrunA.images
# --------------------------------------------------------
#---------------------------------------------------------

    if (keys.Pressed[K_w] and not keys.Pressed[K_a] and not keys.Pressed[K_d]
    and not keys.Pressed[K_e]
    and not keys.Pressed[K_c] and not keys.Pressed[K_z]):
        wizard.y -= 2
        wizard.images = wizardW.images
#----------------------------------------------------------
#----------------------------------------------------------

    if (keys.Pressed[K_s] and not keys.Pressed[K_a] and not keys.Pressed[K_d]
    and not keys.Pressed[K_e] and not keys.Pressed[K_q]
    and not keys.Pressed[K_c] and not keys.Pressed[K_z] and not keys.Pressed[K_w]):
        wizard.y += 2
        wizard.images = wizardS.images


# ----------------------------------------------------------
#-----------------------------------------------------------
    wizardmeleeE.visible = False
    if (keys.Pressed[K_e] and not keys.Pressed[K_a] and not keys.Pressed[K_d]
    and not keys.Pressed[K_q]):
        wizardmeleeE.visible = True
        wizard.images = wizardmeleeE.images
    wizardmeleeE.moveTo(wizard.x,wizard.y)
# ------------------------------------------------------------
# ------------------------------------------------------------

    if (keys.Pressed[K_c] and not keys.Pressed[K_a] and not keys.Pressed[K_d]
    and not keys.Pressed[K_e] and not keys.Pressed[K_z]):
        wizard.images = wizardspellC.images

    if (keys.Pressed[K_z] and not keys.Pressed[K_a] and not keys.Pressed[K_d]
    and not keys.Pressed[K_e] and not keys.Pressed[K_c]):
        wizard.images = wizardspellZ.images


    if (keys.Pressed[K_g] and not keys.Pressed[K_a] and not keys.Pressed[K_d]
    and not keys.Pressed[K_e]
    and not keys.Pressed[K_c] and not keys.Pressed[K_z]):
        wizard.images = funnyemote.images

def wizard_stats():
    healthbarLayer.moveTo(wizard.x - 50, wizard.y + 40)
    
    healthBar.moveTo(wizard.x - 50, wizard.y + 40)
    
    healthBar.width = wizard.health * 2

def boss_stats():

    healthbossLayer.moveTo(180, 70)
    
    healthBoss.moveTo(180, 70)
    
    healthBoss.width = bossSlime.health / 2

def progressBar():

    distancebarOutline.moveTo(170, 11)

    distancebar.moveTo(170, 11)
    
    distancebar.width = distance / 25

def inventorySystem():
    backpackIcon.draw()
    
    inventoryView.draw()
    


    if (mouse.collidedWith(backpackIcon, "rectangle")
        and mouse.LeftClick):
        inventoryView.visible = True


def shopSystem():
    merchantIcon.draw()
    
    shopView.draw()

    buyHp.draw()
    buyMana.draw()
    buySam.draw()

    


    if (mouse.collidedWith(merchantIcon, "rectangle")
        and mouse.LeftClick):
        shopView.visible = True

def positionObjects(Objects):
    for i in range( len(Objects) ):
        x = randint(2000, 4500)
        y = randint(35, 600)
        Objects[i].moveTo(x, y)
        s = randint(2, 4)
        Objects[i].setSpeed(s, 90)
        Objects[i].visible = True


def positionObjects2(Objects):
    for i in range( len(Objects) ):
        x = randint(4900, 6000)
        y = randint(35, 600)
        Objects[i].moveTo(x, y)
        s = randint(2, 4)
        Objects[i].setSpeed(s, 90)
        Objects[i].visible = True
        
# Main game

game = Game(900, 600, "Arcane Adventures")
bk = Animation("images/forest.jpeg" , 1,  game, 768, 512)
bk.resizeTo(900, 600)
game.setBackground(bk)

walkbk = Animation("images/walkBg.png", 1,  game, 672, 358 )

# Start Stuff
# -----------------------------------------------------------------
# Logo & Play

logo = Image("images/logo.png", game, use_alpha=False)
logo.resizeBy(-15)
logo.moveTo(430, 150)

play = Image("images/play1.png", game, use_alpha=False)
play.resizeBy(10)
play.moveTo(448, 250)


playOn = Image("images/play2.png", game, use_alpha=False)
playOn.visible = False
playOff = Image("images/play1.png", game, use_alpha=False)
playOff.visible = False

# -----------------------------------------------------------------
# Settings 
settings = Image("images/config1.png", game, use_alpha=False)
settings.moveTo(450, 330)

settingsOn = Image("images/config2.png", game, use_alpha=False)
settingsOff = Image("images/config1.png", game, use_alpha=False)

settingsText = Image("images/infoSettings.png", game)
settingsText.visible = False

yes = Image("images/accept.png", game, use_alpha=False)
yes.visible = False
yes.moveTo(435, 255)

no = Image("images/decline.png",game, use_alpha=False)
no.visible = False
no.moveTo(500, 255)

yesTrue = Image("images/accept.png",game, use_alpha=False)
yesTrue.visible = False
yeaTrue = False

noTrue = Image("images/decline.png", game, use_alpha=False)
noTrue.visible = False
notTrue = False

cheats = False

clickornah = Image("images/clicktomake.png", game, use_alpha=False)
clickornah.visible = False
clickornah.moveTo(450, 420)
# -----------------------------------------------------------------
# Information
info = Image("images/info1.png", game, use_alpha=False)
info.moveTo(450, 400)

infoOn = Image("images/info2.png", game, use_alpha=False)
infoOff = Image("images/info1.png", game, use_alpha=False)

infoText = Image("images/infoText.png", game)
infoText.visible = False

# Keybinds

keybind = Image("images/key1.png", game, use_alpha=False)
keybind.moveTo(450, 530)

keyOn = Image("images/key2.png", game, use_alpha=False)
keyOff = Image("images/key1.png", game, use_alpha=False)

keybindBg = Image("images/keybindBg.png", game)
keybindBg. visible = False
keybindBg.moveTo(300, 400)
# Ingame Stuff

# Wizard

wizard = Animation("animations/Wizard/wizard.png", 2, game, 128/2,61, use_alpha=False)
wizard.moveTo(100, 450)
wizardIdle = Animation("animations/Wizard/wizard.png", 2, game,128/2,61, use_alpha=False)

wizardD = Animation("animations/Wizard/wizardD.png", 9, game, 576/9, 61 , use_alpha=False)
wizardA = Animation("animations/Wizard/wizardA.png", 9, game, 576/9, 61, use_alpha=False)
wizardW = Animation("animations/Wizard/wizardW.png", 9, game, 576/9, 61, use_alpha=False)
wizardS = Animation("animations/Wizard/wizardS.png", 9, game, 576/9, 61, use_alpha=False)


wizardrunD = Animation("animations/Wizard/runD.png", 8, game, 512/8, 61, use_alpha=False)
wizardrunA = Animation("animations/Wizard/runA.png", 8, game, 512/8, 61, use_alpha=False)

wizardmeleeE = Animation("animations/Wizard/wizardattackE.png", 8, game, 512/8, 61, use_alpha=False)


wizardspellC = Animation("animations/Wizard/spellcastC.png", 7, game, 448/7, 61, use_alpha=False)
wizardspellZ = Animation("animations/Wizard/spellcastZ.png", 7, game, 448/7, 61, use_alpha=False)

funnyemote = Animation("animations/Wizard/funnywizard.png", 3, game, 192/3, 61, use_alpha=False)

# Slime
slimeTest = Animation("animations/Slime/slime.png", 8, game, 480/8, 48)

slimes = []
for i in range(200):
    slime = Animation("animations/Slime/slime.png", 8, game, 480/8, 48)
    slime.resizeBy(-10)
    slimes.append(slime)
positionObjects(slimes)

slimes2 = []
for i in range(100):
    slime2 = Animation("animations/Slime/slime.png", 8, game, 480/8, 48)
    slime2.resizeBy(30)
    slimes2.append(slime2)
positionObjects2(slimes2)

bossSlime = Animation("animations/Slime/slime.png", 8, game, 480/8, 48)
bossSlime.resizeBy(675)
bossSlime.moveTo( 5000, 300 )
bossSlime.setSpeed(1, 90)

bossIcon = Image("images/bossIcon.png", game, use_alpha=False)
bossIcon.moveTo(160, 74)


currency = []


# -------------------------
t = 10
z = 10
g = 10

menuOpencd = 10

hp_pot = 3
mana = 10

wizard.health = 150

healthBar = Shape("bar", game, 100, 10, green)
healthbarLayer = Shape("bar", game, 100, 10, red)

healthBoss = Shape("bar", game, 500, 10, yellow)
healthbossLayer = Shape("bar", game, 500, 10, red)

hpFont = Font(green, 40, brown, "ALGERIAN")

manaFont = Font(blue, 40, cyan, "ALGERIAN")

healthFont = Font(red, 40, green, "ALGERIAN")

exitFont = Font(black, 20, red, "ALGERIAN")


# Actual Ingame Stuff

backpackIcon = Image("images/backpack.png", game, use_alpha=False)
backpackIcon.moveTo(60, 550)
backpackIcon.resizeBy(-55)

inventoryView = Image("images/inventory.png", game)
inventoryView.visible = False



# Fireball

fireballC = Animation("animations/Wizard/firefront.png", 8, game, 512/8, 24)
fireballZ = Animation("animations/Wizard/firebehind.png", 8, game, 512/8, 56)

fireballC.visible = False
fireballZ.visible = False

fireballC.setSpeed(5, 270)
fireballZ.setSpeed(5, 90)

fireballExplosion = Animation("animations/Wizard/explosion.png", 48, game, 2048/8, 1536/6)
fireballExplosion.visible = False
fireballExplosion.resizeBy(-50)

# Distance Input
distance = 0

distancebarOutline = Shape("bar", game, 200, 17, red)
distancebar = Shape("bar", game, 200, 17, yellow)

distanceiconWizard = Image("animations/Wizard/wizardIcon.png", game, use_alpha=False)
distanceiconWizard.resizeBy(-85)

distanceiconCastle = Image("images/castleIcon.png", game, use_alpha=False)
distanceiconCastle.moveTo(distancebarOutline.x + 10, 10)
distanceiconCastle.resizeBy(-65)

playValue = False

playSettings = 0



# --------------------------------------------

# Shop
merchantIcon = Image("images/outShop.png", game, use_alpha=False)
merchantIcon.moveTo(30, 50)
merchantIcon.resizeBy(-25)

shopView = Image("images/shopView.png", game)
shopView.visible = False

buyHp = Image("images/mainBuy.png", game)
buyHp.visible = False

buyHp1 = Image("images/mainBuy.png", game)
buyHp2 = Image("images/mainBuy2.png", game)

buyHp.moveTo(580, 190)

buyHp1.visible = False
buyHp2.visible = False

buyMana = Image("images/mainBuy.png", game)
buyMana.visible = False

buyMana1 = Image("images/mainBuy.png", game)
buyMana2 = Image("images/mainBuy2.png", game)

buyMana.moveTo(580, 233)

buyMana1.visible = False
buyMana2.visible = False

buySam = Image("images/mainBuy.png", game)
buySam.visible = False

buySam1 = Image("images/mainBuy.png", game)
buySam2 = Image("images/mainBuy2.png", game)

buySam.moveTo(530, 277)

buySam1.visible = False
buySam2.visible = False

apple = Image("images/apple.png", game, use_alpha=False)
banana = Image("images/banana.png", game, use_alpha=False)
mango = Image("images/mango.png", game, use_alpha=False)
samIcon = Image("images/sam.png", game)

samText = Image("images/samText.png", game)

samText.resizeBy(-45)
samText.moveTo(730, 530)
samText.visible = False


apple.setSpeed(45, 67)
banana.setSpeed(35, 97)
mango.setSpeed(28, 147)

mango.resizeBy(-50)
banana.resizeBy(-67)
apple.resizeBy(-50)

samIcon.moveTo(880, 580)
samIcon.resizeBy(35)

samIcon.visible = False

# Sounds
discoAbuse = Sound("sounds/DiscoMusic.mp3", 0)

fireballSFX = Sound("sounds/fireballFire.mp3", 1)
explosionSFX = Sound("sounds/explosion.wav", 2)

winSFX = Sound("sounds/win.mp3", 3)
loseSFX = Sound("sounds/lose.mp3", 4)

coinSFX = Sound("sounds/coin.ogg", 5)
batSFX = Sound("sounds/melee.ogg", 6)





# Start screen

game.setMusic("sounds/introMusic.mp3")
game.playMusic()

while not game.over:
    game.processInput()
    game.drawBackground()


    logo.draw()

    play.draw()

    settings.draw()

    info.draw()

    keybind.draw()

    infoText.draw()
    keybindBg.draw()
    settingsText.draw()
    clickornah.draw()
    yes.draw()
    no.draw()

    if mouse.collidedWith(play, "rectangle"):
        play.setImage(playOn.image)
    else:
        play.setImage(playOff.image)

    if mouse.collidedWith(settings, "rectangle"):
        settings.setImage(settingsOn.image)
    else:
        settings.setImage(settingsOff.image)

    if mouse.collidedWith(info, "rectangle"):
        info.setImage(infoOn.image)
    else:
        info.setImage(infoOff.image)

    if mouse.collidedWith(keybind, "rectangle"):
        keybind.setImage(keyOn.image)
    else:
        keybind.setImage(keyOff.image)

# -----------------------------------------------------------------------
    if mouse.collidedWith(settings, "rectangle") and mouse.LeftClick:
        settingsText.visible = True
        yes.visible = True
        no.visible = True
        clickornah.visible = True
    elif yeaTrue == True:
            yes.setImage(yesTrue.image)
            no.visible = False
    elif notTrue == True:
            yes.setImage(noTrue.image)
            no.visible = False
           

    if mouse.collidedWith(yes, "rectangle") and mouse.RightClick:
        yes.setImage(yesTrue.image)
        no.visible = False
        cheats = True
        yeaTrue = True

    if mouse.collidedWith(no, "rectangle") and mouse.RightClick:
        yes.setImage(noTrue.image)
        no.visible = False
        cheats = False
        notTrue = True

    if settingsText.visible == True and z > 0:
        z -= 1

    if mouse.LeftClick and z == 0:
        settingsText.visible = False
        z = 10
        yes.visible = False
        no.visible = False
        clickornah.visible = False
        
        
# ---------------------------------------------------------------------------
    if (mouse.collidedWith(info, "rectangle") and mouse.LeftClick
        and settingsText.visible == False):
        infoText.visible = True

        
    if infoText.visible == True and t > 0:
        t -= 1

    
    if mouse.LeftClick and t == 0:
        infoText.visible = False
        t = 10
 


# ------------------------------------------------------------------
    if (mouse.collidedWith(keybind, "rectangle") and mouse.LeftClick
        and settingsText.visible == False and infoText.visible == False):
        keybindBg.visible = True


    if keybindBg.visible == True and g > 0:
        g -= 1

    
    if mouse.LeftClick and g == 0:
        keybindBg.visible = False
        g = 10





    if infoText.visible == True or settingsText.visible == True or keybindBg.visible == True:
        play.visible = False
        settings.visible = False
        info.visible = False
        keybind.visible = False

        playSettings = 100
    else:
        play.visible = True
        settings.visible = True
        info.visible = True
        keybind.visible = True

    if playSettings > 0:
        playSettings -= 1

    if playSettings <= 0:
        playValue = True
    else:
        playValue = False

    if (mouse.collidedWith(play, "rectangle") and mouse.LeftClick
        and not infoText.visible and not settingsText.visible
        and not keybindBg.visible and playValue == True):
        game.over = True
     
    game.update(30)

walkbk.resizeBy(80)
game.setBackground(walkbk)

wait = 15

message = Font(black, 40, red, "ALGERIAN")

dstFont = Font(brown, 29, white, "ALGERIAN")

coinValue = Font(orange, 25, yellow, "ALGERIAN")

shopnotif = Font(orange, 34, brown, "ALGERIAN")

djevent = Font(green, 34, light_gray, "ALGERIAN")

event = Font(black, 30, brown, "ALGERIAN")

coins = 0

shopopenCd = 10

MeleeCd = 100
MeleeCd2 = 0

trueLost = False
trueWin = False

bossDefeated = False
bossSlime.health = 1000

dj = False
duringEvent = False

hpStock = 5

manaStock = 10

samEvent = 1
samInventory = 0

game.stopMusic()

game.setMusic("sounds/ingame.mp3")
game.playMusic()

game.over = False
while not game.over:
# Main inputs
    game.processInput()
    game.scrollBackground("left", 2)

    
    wizard_movement()
    wizard_stats()
    progressBar()
    

    bossSlime.move()
    

    distanceiconWizard.draw()
    distanceiconCastle.draw()

    distanceiconWizard.moveTo(distancebar.x, distancebar.y + 10)
    distanceiconCastle.moveTo(distancebarOutline.x + 220, distancebarOutline.y)




# Coins

    for c in currency:
        c.draw()

    for i in range(len(currency)):
        if wizard.collidedWith(currency[i], "circle") and currency[i].visible == True:
            coins += 1
            currency[i].visible = False

            coinSFX.play()

# Slimes
    for i in range(len(slimes)):

        
        if (wizard.collidedWith(slimes[i], "circle")
            and slimes[i].visible == True and MeleeCd2 == 0):
            wizard.health -= 4
            slimes[i].visible = False
            MeleeCd2 = 100

        if slimes[i].collidedWith(fireballC):
            fireballC.visible = False
            slimes[i].visible = False
            
            fireballExplosion.moveTo(slimes[i].x, slimes[i].y)
            fireballExplosion.visible = True

            explosionSFX.play()

            c = Animation("images/coinimage.png", 64, game, 512/ 8, 512/ 8)
            c.resizeBy(-45)
            c.moveTo(slimes[i].x, slimes[i].y)
            currency.append(c)

        if slimes[i].collidedWith(fireballZ):
            fireballZ.visible = False
            slimes[i].visible = False
            
            fireballExplosion.moveTo(slimes[i].x, slimes[i].y)
            fireballExplosion.visible = True

            explosionSFX.play()

            c = Animation("images/coinimage.png", 64, game, 512/ 8, 512/ 8)
            c.resizeBy(-45)
            c.moveTo(slimes[i].x, slimes[i].y)
            currency.append(c)

        if (keys.Pressed[K_e] and not keys.Pressed[K_w]
        and not keys.Pressed[K_d] and not keys.Pressed[K_s]
        and not keys.Pressed[K_a] and not keys.Pressed[K_c]
        and not keys.Pressed[K_z] and slimes[i].collidedWith(wizardmeleeE, "rectangle")
            and MeleeCd == 0):
            slimes[i].visible = False
            MeleeCd = 100

            batSFX.play()

            c = Animation("images/coinimage.png", 64, game, 512/ 8, 512/ 8)
            c.resizeBy(-45)
            c.moveTo(slimes[i].x, slimes[i].y)
            currency.append(c)

        slimes[i].move()

# Slimes2

    for i in range(len(slimes2)):

        
        if (wizard.collidedWith(slimes2[i], "circle")
            and slimes2[i].visible == True and MeleeCd2 == 0):
            wizard.health -= 8
            slimes2[i].visible = False
            MeleeCd2 = 100

# Melee Combat Within Slimes

        if (keys.Pressed[K_e] and not keys.Pressed[K_w]
        and not keys.Pressed[K_d] and not keys.Pressed[K_s]
        and not keys.Pressed[K_a] and not keys.Pressed[K_c]
        and not keys.Pressed[K_z] and slimes2[i].collidedWith(wizardmeleeE, "rectangle")
            and MeleeCd == 0):
            slimes2[i].visible = False
            MeleeCd = 100

            batSFX.play()

            c = Animation("images/coinimage.png", 64, game, 512/ 8, 512/ 8)
            c.resizeBy(-45)
            c.moveTo(slimes2[i].x, slimes2[i].y)
            currency.append(c)
             
        slimes2[i].move()
# Prior Fireball
    
    fireballC.move()
    fireballZ.move()

    fireballExplosion.draw(False)
# melee system

    if MeleeCd > 0:
        MeleeCd -= 5

    if MeleeCd2 > 0:
        MeleeCd2 -= 5
# Inventory

    inventorySystem()

    if inventoryView.visible == True and not shopView.visible:

        merchantIcon.visible = False
        
        game.drawText("Health Potions x" + str(hp_pot), 170, 200, hpFont)
        
        game.drawText("Mana Amount:" + str(mana), 170, 240, manaFont)

        game.drawText("Coin Amount:" + str(coins), 170, 280, coinValue)

        game.drawText("H - Use Health pot", 170, 330, hpFont)
        
        game.drawText("Right - Click the backpack to exit.", 170, 420, exitFont)
    else:
        merchantIcon.visible = True
 
    if (mouse.collidedWith(backpackIcon, "rectangle") and mouse.RightClick
        and menuOpencd == 0):

        inventoryView.visible = False
        menuOpencd = 10

    if inventoryView.visible == True and menuOpencd > 0:
        menuOpencd -= 1

# Shop System

    shopSystem()

    if (mouse.collidedWith(buyHp, "rectangle") and mouse.LeftClick
        and hpStock > 0 and coins > 2):

        hpStock -= 1
        hp_pot += 1

        coins -= 2
        
        buyHp.setImage(buyHp2.image)
    else:
        buyHp.setImage(buyHp1.image)

    if (mouse.collidedWith(buyMana, "rectangle" ) and mouse.LeftClick
        and manaStock > 0 and coins > 3):

        manaStock -= 1
        mana += 5

        coins -= 3

        buyMana.setImage(buyMana2.image)
    else:
        buyMana.setImage(buyMana1.image)



    if (mouse.collidedWith(buySam, "rectangle") and mouse.LeftClick
        and cheats == True and samEvent > 0 and coins > 10):

        samEvent -= 1
        samInventory += 1

        dj = True
        
        buySam.setImage(buySam2.image)
    else:
        buySam.setImage(buySam1.image)
        

    if shopView.visible == True and not inventoryView.visible:
        
        backpackIcon.visible = False
        buyHp.visible = True
        buyMana.visible = True
        buySam.visible = True

        game.drawText("Health P. Stock:" + str(hpStock), 150, 170, hpFont)
        
        game.drawText("Mana P. Stock:" + str(manaStock), 150, 210, manaFont)

        game.drawText("{Cheat} Dj Event:" + str(samEvent), 150, 260, djevent)

        game.drawText("Hp - 3 coins, mana - 4 coins", 150, 390, shopnotif)

        
        game.drawText("Right - Click the menu to exit.", 150, 445, exitFont)
    else:
        backpackIcon.visible = True
        buyHp.visible = False
        buyMana.visible = False
        buySam.visible = False

    if (mouse.collidedWith(shopView, "rectangle") and mouse.RightClick
        and shopopenCd == 0):

        shopView.visible = False
        shopopenCd = 10

    if shopView.visible == True and shopopenCd > 0:
        shopopenCd -= 1
        


# Boss
    if bossSlime.x < game.width + 45:
        bossIcon.draw()
        boss_stats()

    if bossSlime.collidedWith(wizard) and bossSlime.visible == True:
        trueLost = True
        game.over = True

    if bossSlime.x < 0 and bossSlime.visible == True:
        trueLost = True
        game.over = True

    if fireballC.collidedWith(bossSlime) and fireballC.visible == True:
        bossSlime.health -= 50
        fireballC.visible = False

        explosionSFX.play()

        fireballExplosion.moveTo(bossSlime.x, bossSlime.y)
        fireballExplosion.visible = True
        
        

    if fireballZ.collidedWith(bossSlime) and fireballZ.visible == True:
        bossSlime.health -= 50
        fireballZ.visible = False

        explosionSFX.play()

        fireballExplosion.moveTo(bossSlime.x, bossSlime.y)
        fireballExplosion.visible = True

    if bossSlime.health <= 0:
        bossSlime.visible = False
        bossDefeated = True

        
# Dj Event:

    samIcon.draw()

    if keys.Pressed[K_i] and cheats == True and samInventory >= 1 and dj == True:
        wizard.health = 225
        mana += 50
        hp_pot += 15

        game.stopMusic()

        discoAbuse.play()

        dj = False

        duringEvent = True

    if duringEvent == True and cheats == True:
        
        samIcon.visible = True

        apple.move(True)
        banana.move(True)
        mango.move(True)
        
   
        
# Health pot Usage ingame and Cd

    if keys.Pressed[K_h] and wait <= 0 and hp_pot > 0:
        hp_pot -= 1
        wizard.health += 10
        game.drawText(" You have used a Health Potion!", 100, 100, message)
        wait = 15

    if wizard.health > 50:
        wizard.health = 50



    if wait > 0:
        wait -= 1

    
# Fireball usage ingame

    if (keys.Pressed[K_c] and not fireballC.visible and mana > 0
        and not fireballZ.visible):

        fireballSFX.play()
        
        fireballC.visible = True
        fireballC.moveTo(wizard.x, wizard.y)
        mana -= 1

    if (keys.Pressed[K_z] and not fireballZ.visible and mana > 0
        and not fireballC.visible):

        fireballSFX.play()
        
        fireballZ.visible = True
        fireballZ.moveTo(wizard.x, wizard.y)
        mana -= 1

    if fireballC.x > game.width + 20:
        fireballC.visible = False

    if fireballZ.x < 0 - 20:
        fireballZ.visible = False
        
# Function Category 
    if (wizard.y >= game.height + 20 or wizard.y < 10
        or wizard.x >= game.width + 20 or wizard.x < -20 or wizard.health <= 0):
        trueLost = True
        game.over = True
    

    if distance <= 5000:
        distance += 1
    else:
        distance += 0

    samText.draw()
    
    if mouse.collidedWith(samIcon,"rectangle") and samIcon.visible == True:
        samText.visible = True
    else:
        samText.visible = False
        


    
    

    if distance >= 5000 and bossDefeated == True:
        trueWin = True
        game.over = True

    game.drawText("Distance:", distancebarOutline.x - 150, 2, dstFont)
    
    game.update(30)

loosewinbg = Image("images/forest2.jpeg", game)
loosewinbg.resizeBy(20)

game.stopMusic()

game.setBackground(loosewinbg)

L = Font(red, 35, brown, "ALGERIAN")
W = Font(green, 35, blue, "ALGERIAN")

game.over = False

l = False

while not game.over and trueWin == True:
    game.processInput()


    if l == False:
        l = True
        winSFX.play()

    game.drawBackground()

    game.drawText("YOU HAVE WON.. (L to quit)", 200, 300, W)
    
    game.drawText("(you make it, To be continued...)", 50, 350, W)

    if keys.Pressed[K_l]:
       game.over = True

    game.update(10)


while not game.over and trueLost == True:
    game.processInput()

    if l == False:
        l = True
        loseSFX.play()

    game.drawBackground()

    game.drawText("YOU HAVE LOST.. (L to quit)", 200, 200, L)
    
    game.drawText("(the emperor ends up destroying the world)", 50, 350, L)

    if keys.Pressed[K_l]:
       game.over = True

    game.update(10)
    
game.quit()
