"""---------------------------------------------------------------- 

Dungeon RPG

Name:        Marina Marris

Course:      CS 1430, Section 2, Fall 2026 

Purpose:     This program is a mini RPG meant to be played
             multiple times for fun.

----------------------------------------------------------------""" 

import random
 
############### 
# CONSTANTS 
##############

LIST_ENEMIES = ["Giant Rat","Goblin","Trapped Chest","Thief","Wizard","Dragon","Witch","Shadow Clone","Big Boss", "A way out"] # 9 + ending (bc my code sucks lmao)
LIST_WEAPONS = ["Dull Blade","Toy Knife","Trickster's Dagger","Vicious Steel","Conqueror's Sword","Galaxia","ignore"] # 6
LIST_ARMORS = ["Leather Armor","Gold Armor","Chainmail","Iron Armor","Diamond Armor","Legally Distinct from Netherite Armor", "ignore"] # 6, ignore is there to prevent crashes in shopping
ENEMY_STATS = [1,1,5, 2,3,12, 4,5,21, 8,8,28, 11,12,41, 14,13,52, 16,17,64, 19,19,80, 22,21,91, 0,0,0] # 3 variables per enemy (ATK, DEF, HP)
WEAPON_STATS = [1,0, 3,1, 6,4, 10,8, 14,12, 19,16] # 2 variables per weapon (ATK, DEF)
ARMOR_STATS = [0,1, 1,3, 4,6, 8,10, 12,14, 16,19] # ^
GOLD_DROPS = [10,25,45,70,95,120,160,200,999999, 0] # boss is just for fun bc end of game lol
WEAPON_PRICES = [" ",25,40,60,90,110]
ARMOR_PRICES = [" ",25,40,60,90,110]
HEALING_BOOSTS = [5,5,25,25,40,40,65,65,90, 0] # increase every 2 levels
HEALING_PRICES = [5,10,15,20,25,30,35,40, 0] # price increases even if the amount healed doesn't
LUCK_PRICE = 60
LUCK_BASE = 7 # when obtained, will be 4-11 points (random)

# Functions:

def split_text():
    print(" ")
    print("---------------------------------------------------------------------------------------------------------------------------------------------------~⋆˖★'₊･ﾟ✧.*") # a little bit of wizard magic for fun
    print(" ")

def battle_start(gameLevel):
    split_text()
    gameLevel = gameLevel + 1 # 1st level is 0 for list reading reasons
    print(f"{LIST_ENEMIES[gameLevel]} appears!")
    enemyName, enemyATK, enemyDEF, enemyHP = enemy_stats(LIST_ENEMIES[gameLevel], ENEMY_STATS[gameLevel*3], ENEMY_STATS[1+(gameLevel*3)], ENEMY_STATS[2+(gameLevel*3)]) # enemyName, ATK, DEF, HP
    split_text()
    return gameLevel, enemyName, enemyATK, enemyDEF, enemyHP

def enemy_stats(enemyName, enemyATK, enemyDEF, enemyHP):
    print(f"{enemyName}: {enemyATK} ATK, {enemyDEF} DEF, {enemyHP} HP.")
    return enemyName, enemyATK, enemyDEF, enemyHP

def player_stats(playerATK, playerDEF, playerHP):
    print(f"You: {playerATK} ATK, {playerDEF} DEF, {playerHP} HP.")
    return playerATK, playerDEF, playerHP

def battle_ongoing(gameLevel, playerATK, playerDEF, playerHP, enemyName, enemyATK, enemyDEF, enemyHP, luckStat):
    while playerHP > 0 and enemyHP > 0:
        playerATK, playerDEF, playerHP = player_stats(playerATK, playerDEF, playerHP)
        enemyHP, playerGuard = player_fight_choice(gameLevel, enemyName, enemyDEF, enemyHP, playerATK, luckStat)
        if enemyHP <= 0: # checks if player killed enemy mid loop
            break
        enemy_stats(enemyName, enemyATK, enemyDEF, enemyHP)
        playerHP = enemy_deals_damage(gameLevel, enemyName, enemyATK, playerDEF, playerHP, playerGuard)
        
    if enemyHP <= 0:
        print(f"The {enemyName} has been defeated.")
        loseFlag = False
        #battle_won(gameLevel, enemyName)
    else: # elif playerHP <= 0:
        print(f"The {enemyName} has defeated you...")
        loseFlag = True
        #death_screen()
    return loseFlag, enemyName, playerHP

def player_fight_choice(gameLevel, enemyName, enemyDEF, enemyHP, playerATK, luckStat):
    playerGuard = 0
    while 0 == 0:
        selection = input("Type A to Attack or G to Guard: ")
        if selection == "G" or selection == "g":
            playerGuard = 1
            print("You guard. DMG taken decreased!")
            break
        elif selection == "A" or selection == "a":
            givenDMG = int((1+(gameLevel*3.5))//1) + playerATK - enemyDEF + (random.randint(0-(luckStat//2),gameLevel+2+luckStat))*gameLevel
            if givenDMG <= 0:
                givenDMG = 1
            print(f"You attack! {givenDMG} DMG dealt to the {enemyName}.")
            enemyHP = enemyHP - givenDMG
            break
        else:
            print("That's not an option.")
    split_text()
    return enemyHP, playerGuard

def enemy_deals_damage(gameLevel, enemyName, enemyATK, playerDEF, playerHP, playerGuard):   # eventually add various damage powers
    takenDMG = int((1+(gameLevel*3.5))//1) + enemyATK - playerDEF - (playerGuard * (gameLevel + 1) + 3) + (random.randint(0,gameLevel+2))*gameLevel
    if takenDMG <= 0:
        if playerGuard == 1:
            takenDMG = 0
        else:
            takenDMG = 1
    print(f"{enemyName} attacks! {takenDMG} DMG dealt to the player.")
    playerHP = playerHP - takenDMG
    split_text()
    return playerHP

def battle_won(gameLevel, enemyName, earnedMoney, playerHP):
    print(f"As it flees, the {enemyName} drops {GOLD_DROPS[gameLevel]} GOLD!")
    earnedMoney = earnedMoney + GOLD_DROPS[gameLevel]
    print(f"Your HP has increased by {((gameLevel+2)*3)+2}!")
    playerHP = playerHP + (gameLevel+2)*5
    print(f"Level {gameLevel+1} complete!")
    split_text()
    return earnedMoney, playerHP

def shopping(gameLevel, earnedMoney, playerHP, weaponHeld, weaponATK, weaponDEF, armorHeld, armorATK, armorDEF, luckStat):
    itemsBought = 0
    weaponBought = False
    armorBought = False
    nextWeapon = LIST_WEAPONS.index(weaponHeld) + 1
    nextArmor = LIST_ARMORS.index(armorHeld) + 1
    print("You stop for supplies.")
    print(f"You currently have {earnedMoney} GOLD and {playerHP} HP.")
    print(f"Your current weapon is {weaponHeld} with an ATK of {weaponATK} and DEF of {weaponDEF}")
    print(f"Your current armor is {armorHeld} with an ATK of {armorATK} and DEF of {armorDEF}.")
    print(" ")
    print("You may buy up to 2 items. The items currently for sale are:")
    print(f"  -  Healing Elixir: +{HEALING_BOOSTS[gameLevel]} HP  --  {HEALING_PRICES[gameLevel]} GOLD")
    if (gameLevel >= 4) and (luckStat == 0) == True:
        print(f"  -  Lucky Charm: Gamble for extra DMG  --  {LUCK_PRICE} GOLD")
    if (LIST_WEAPONS[nextWeapon] == "ignore") == False:
        print(f"  -  {LIST_WEAPONS[nextWeapon]}: {WEAPON_STATS[nextWeapon*2]} ATK, {WEAPON_STATS[(nextWeapon*2)+1]} DEF  --  {WEAPON_PRICES[nextWeapon]} GOLD")
    if (LIST_ARMORS[nextArmor] == "ignore") == False:
        print(f"  -  {LIST_ARMORS[nextArmor]}: {ARMOR_STATS[nextArmor*2]} ATK, {ARMOR_STATS[(nextArmor*2)+1]} DEF  --  {ARMOR_PRICES[nextArmor]} GOLD")
    split_text()
    while itemsBought < 2:
        if (gameLevel >= 4) and (luckStat == 0) == True:
            selection1 = input("To buy an Elixir, type E. To buy the Charm, press C. To buy the weapon, type W. To buy the armor, type R. To buy nothing, type N. ")
        else:
            selection1 = input("To buy an Elixir, type E. To buy the weapon, type W. To buy the armor, type R. To buy nothing, type N. ")
        if selection1 == "N" or selection1 == "n":
            print("You decide to leave the shop.")
            break
        elif selection1 == "E" or selection1 == "e":
            if (earnedMoney - HEALING_PRICES[gameLevel] >= 0):
                itemsBought = itemsBought + 1
                earnedMoney = earnedMoney - HEALING_PRICES[gameLevel]
                print(f"You purchased the Healing Elixir for {HEALING_PRICES[gameLevel]} GOLD. +{HEALING_BOOSTS[gameLevel]} HP!")
                playerHP = playerHP + HEALING_BOOSTS[gameLevel]
                print(f"Your HP is now {playerHP}.")
                print(f"You have {earnedMoney} GOLD and {2-itemsBought} purchases remaining.")
            else:
                print("You cannot afford that.")
        elif selection1 == "C" or selection1 == "c":
            if gameLevel < 4: # typing C without being prompted failsafe
                print("That's not for sale today.")
            elif (luckStat == 0) == False:
                print("You can only have one Lucky Charm.")
            elif earnedMoney - LUCK_PRICE >= 0:
                itemsBought = itemsBought + 1
                earnedMoney = earnedMoney - LUCK_PRICE
                print(f"You purchased the Lucky Charm for {LUCK_PRICE} GOLD! Your luck has changed...")
                luckStat = LUCK_BASE + random.randint(-3,4) # 4-11
        elif selection1 == "W" or selection1 == "w":
            if (LIST_WEAPONS[nextWeapon] == "ignore") == True:
                print("There are no weapons left to buy!")
            elif weaponBought == True:
                print("You already bought a weapon!")
            elif (earnedMoney - WEAPON_PRICES[nextWeapon] >= 0):
                itemsBought = itemsBought + 1
                earnedMoney = earnedMoney - WEAPON_PRICES[nextWeapon]
                print(f"You purchased the {LIST_WEAPONS[nextWeapon]} for {WEAPON_PRICES[nextWeapon]} GOLD! Your ATK is {WEAPON_STATS[nextWeapon*2]} and your DEF is {WEAPON_STATS[(nextWeapon*2)+1]}.")
                weaponHeld = LIST_WEAPONS[nextWeapon]
                print(f"You have {earnedMoney} GOLD and {2-itemsBought} purchases remaining.")
                weaponBought = True
            else:
                print("You cannot afford that.")
        elif selection1 == "R" or selection1 == "r":
            if (LIST_ARMORS[nextArmor] == "ignore") == True:
                print("There are no armors left to buy!")
            elif armorBought == True:
                print("You already bought an armor!")
            elif (earnedMoney - ARMOR_PRICES[nextArmor] >= 0):
                itemsBought = itemsBought + 1
                earnedMoney = earnedMoney - ARMOR_PRICES[nextArmor]
                print(f"You purchased the {LIST_ARMORS[nextArmor]} for {ARMOR_PRICES[nextArmor]} GOLD! Your ATK is {ARMOR_STATS[nextArmor*2]} and your DEF is {ARMOR_STATS[(nextArmor*2)+1]}.")
                armorHeld = LIST_ARMORS[nextArmor]
                print(f"You have {earnedMoney} GOLD and {2-itemsBought} purchases remaining.")
                armorBought = True
            else:
                print("You cannot afford that.")
        else:
            print("That's not an option.")
    playerATK = WEAPON_STATS[(LIST_WEAPONS.index(weaponHeld))*2] + ARMOR_STATS[(LIST_ARMORS.index(armorHeld))*2]    # written like this so that atk/def only changes when a purchase happens
    playerDEF = WEAPON_STATS[((LIST_WEAPONS.index(weaponHeld))*2)+1] + ARMOR_STATS[((LIST_ARMORS.index(armorHeld))*2)+1]
    print("You continue on your journey.")
    return earnedMoney, playerATK, playerDEF, playerHP, weaponHeld, armorHeld, luckStat

def death_screen(gameLevel, enemyName, earnedMoney, weaponHeld, armorHeld, playerATK, playerDEF):
    print("You lost!")
    finalScoreName = input("Please enter your name: ")
    split_text()
    print(f"{finalScoreName}'s Final Results:")
    print(f"You made it to the {enemyName} fight in Level {gameLevel+1}.")
    if (gameLevel == 0) == False:
        print("You defeated:")
        for defeated in range(0,(gameLevel)):
            print(f"  -  {LIST_ENEMIES[defeated]}")
    print(f"Your final weapon and armor were the {weaponHeld} and the {armorHeld}.") # v
    print(f"You had {playerATK} ATK and {playerDEF} DEF. You left behind {earnedMoney} GOLD.") # might make this a function
    thank_you(finalScoreName)
    if gameLevel <= 3:
        print("...By the way. You didn't hear this from me, but...")
        print("If the game's too hard, try answering PASS in all caps at the very start of the game.")
    if gameLevel == 7:
        print("...By the way. You didn't hear this from me, but...")
        print("You were actually one away from the boss. Nice job!")

def thank_you(finalScoreName):
    print(f"Thank you for playing my game, {finalScoreName}! Hope you enjoyed it.")
    print("If you wanna play again, just run another debug instance.")

def game_win(earnedMoney, weaponHeld, armorHeld, playerATK, playerDEF):
    print("With the Big Boss defeated, you make your quick escape!")
    print("You win!")
    finalScoreName = input("Please enter your name: ")
    split_text()
    print(f"{finalScoreName}'s Final Results:")
    print("You defeated every single enemy!")
    print(f"Your final weapon and armor were the {weaponHeld} and the {armorHeld}.") # v
    print(f"You had {playerATK} ATK and {playerDEF} DEF. You escaped with {earnedMoney} GOLD.") # might make this a function
    thank_you(finalScoreName)

"""
    
def game_start():  #check for first playthrough?
    
def equip_weapon(newWeapon, currentWeapon, wepATK, wepDEF):
    reply1 = input(f"Equip the {newWeapon}? Type Y to equip: ") # does input f even work?
    if reply1 == "Y" or "y":
        print(f"You equiped the {newWeapon}!")
        print(f"You threw away {currentWeapon}.")
        currentWeapon = 
    else:
        print(f"You did not equip the {newWeapon}.")
    print(f"Your current weapon has {wepATK} ATK and {wepDEF} DEF.")
    return currentWeapon

def equip_armor(newArmor, currentArmor):
    reply2 = input(f"Equip the {newArmor}? Type Y to equip:  ") # ???? ^
    if reply2 == "Y" or "y":
        print(f"You equiped the {newArmor}!")
        print(f"You threw away {currentArmor}.")
        currentArmor = newArmor
    else:
        print(f"You did not equip the {newArmor}.")
    return currentArmor

def armor_stat_display(armorATK, armorDEF):
    print(f"Your current armor has {armorATK} ATK and {armorDEF} DEF.")

"""


def main():

    gameLevel = -1 # before start
    playerHP = 10 # initial health
    playerATK = 1 # initial ATK
    playerDEF = 1 # initial DEF
    earnedMoney = 25 # initial GOLD
    luckStat = 0 # always 0 unless the luck potion is purchased
    loseFlag = False
    enemyHP = 0 # placeholder
    weaponHeld = LIST_WEAPONS[0]
    weaponATK = WEAPON_STATS[0]
    weaponDEF = WEAPON_STATS[1]
    armorHeld = LIST_ARMORS[0]
    armorATK = ARMOR_STATS[0]
    armorDEF = ARMOR_STATS[1]

    print("You are but a young swordfighter...")
    print("Traveling through a kingdom.")
    print("One day, a man named the Big Boss says you owe him Big Time. You've never even heard of the guy.")
    print("You tell him to get lost, obviously. So he sends his goons after you.")
    print("Now you're trapped in his underground dungeon. Probably would be for the best if you break out of here.")
    passwordCheck = input("Do you wanna escape? ")
    if passwordCheck == "PASS":
        earnedMoney = earnedMoney + 60
        print(f"Well, look at that. You've got {earnedMoney} GOLD!")
        print("Alright. Off you go now.")
    else:
        print("I'm making you escape no matter what, so...")

    while gameLevel <= 8: #9 total levels, 10th list slot is end of game
        if gameLevel == 9:
            break
        gameLevel, enemyName, enemyATK, enemyDEF, enemyHP = battle_start(gameLevel)   # AI Disclaimer: Google explained to me how to take multiple returns, but i did not use any generated code
        if gameLevel == 9:
            break
        loseFlag, enemyName, playerHP = battle_ongoing(gameLevel, playerATK, playerDEF, playerHP, enemyName, enemyATK, enemyDEF, enemyHP, luckStat)
        if loseFlag == True:
            death_screen(gameLevel, enemyName, earnedMoney, weaponHeld, armorHeld, playerATK, playerDEF)
            #print("Death Screen Placeholder")
            break
        else:
            earnedMoney, playerHP = battle_won(gameLevel, enemyName, earnedMoney, playerHP)
        if gameLevel == 9:
            break
        earnedMoney, playerATK, playerDEF, playerHP, weaponHeld, armorHeld, luckStat = shopping(gameLevel, earnedMoney, playerHP, weaponHeld, weaponATK, weaponDEF, armorHeld, armorATK, armorDEF, luckStat)
    if gameLevel == 9 and loseFlag == False:
        game_win(earnedMoney, weaponHeld, armorHeld, playerATK, playerDEF)


if __name__ == '__main__': 
    main() 

"""




























# to replay, restart the debugger





























"""