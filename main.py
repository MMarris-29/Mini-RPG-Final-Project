"""---------------------------------------------------------------- 

Name:        Marina Marris

Course:      CS 1430, Section 2, Fall 2026 

Purpose:     This program is a mini RPG meant to be played
             multiple times for fun.

----------------------------------------------------------------""" 

import random
 
############### 
# CONSTANTS 
##############

LIST_ENEMIES = ["Goblin","Giant Rat","Witch","Wizard","EPLACEHOLDER","EPLACEHOLDER2","EPLACEHOLDER3","EPLACEHOLDER4","BOSS"] # 9
LIST_WEAPONS = ["Dull Blade","WPLACEHOLDER1","WPLACEHOLDER2","WPLACEHOLDER3","WPLACEHOLDER4","WPLACEHOLDER5","ignore"] # 6
LIST_ARMORS = ["Leather Armor","Gold Armor","Chainmail","Iron Armor","Diamond Armor","Legally Distinct from Netherite Armor", "ignore"] # 6, ignore is there to prevent crashes in shopping
ENEMY_STATS = [1,1,5,2,3,12, 2,3,12,2,3,12,2,3,12,2,3,12,2,3,12,2,3,12,2,3,12] # 3 variables per enemy (ATK, DEF, HP) 2,3,12
WEAPON_STATS = [1,0, 4,2,1,1,1,1,1,1,1,1] # 2 variables per weapon (ATK, DEF)
ARMOR_STATS = [0,1, 2,4,1,1,1,1,1,1,1,1] # ^
GOLD_DROPS = [10,20,35,50,70,95,120,150," "] # nothing for boss bc end of game
WEAPON_PRICES = [" ",35,50,70,100,120]
ARMOR_PRICES = [" ",30,45,70,100,120]
HEALING_BOOSTS = [5,5,20,20, 20,20,20,20,20] # increase every 2 levels
HEALING_PRICES = [5,10, 20,20,20,20,20,20] # price increases even if the amount healed doesn't

# Functions:

def split_text():
    print(" ")
    print("---------------------------------------------------------------------------------------------------------------~⋆˖★'₊･ﾟ✧.*") # a little bit of wizard magic for fun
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

def battle_ongoing(gameLevel, playerATK, playerDEF, playerHP, enemyName, enemyATK, enemyDEF, enemyHP):
    while playerHP > 0 and enemyHP > 0:
        playerATK, playerDEF, playerHP = player_stats(playerATK, playerDEF, playerHP)
        enemyHP, playerGuard = player_fight_choice(gameLevel, enemyName, enemyDEF, enemyHP, playerATK)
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

def player_fight_choice(gameLevel, enemyName, enemyDEF, enemyHP, playerATK):
    playerGuard = 0
    selection = input(print("Type A to Attack or G to Guard: "))
    if selection == "G" or selection == "g":
        playerGuard = 1
        print("You guard. DMG taken decreased!")
    elif selection == "A" or selection == "a":
        givenDMG = int((1+(gameLevel*3.5))//1) + playerATK - enemyDEF + random.randint(0,2)
        if givenDMG <= 0:
            givenDMG = 1
        print(f"You attack! {givenDMG} DMG dealt to the {enemyName}.")
        enemyHP = enemyHP - givenDMG
        split_text()
    return enemyHP, playerGuard

def enemy_deals_damage(gameLevel, enemyName, enemyATK, playerDEF, playerHP, playerGuard):   # eventually add various damage powers
    takenDMG = int((1+(gameLevel*3.5))//1) + enemyATK - playerDEF - (playerGuard * (gameLevel + 1) + 3) + random.randint(0,2)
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
    print(f"Your HP has increased by {(gameLevel+2)*5}!")
    playerHP = playerHP + (gameLevel+2)*5
    print(f"Level {gameLevel+1} complete!")
    split_text()
    return earnedMoney, playerHP

def shopping(gameLevel, earnedMoney, playerHP, weaponHeld, weaponATK, weaponDEF, armorHeld, armorATK, armorDEF):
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
    if (LIST_WEAPONS[nextWeapon] == "ignore") is False:
        print(f"  -  {LIST_WEAPONS[nextWeapon]}: {WEAPON_STATS[nextWeapon*2]} ATK, {WEAPON_STATS[(nextWeapon*2)+1]} DEF  --  {WEAPON_PRICES[nextWeapon]} GOLD")
    if (LIST_ARMORS[nextArmor] == "ignore") is False:
        print(f"  -  {LIST_ARMORS[nextArmor]}: {ARMOR_STATS[nextArmor*2]} ATK, {ARMOR_STATS[(nextArmor*2)+1]} DEF  --  {ARMOR_PRICES[nextArmor]} GOLD")
    split_text()
    while itemsBought < 2:
        selection1 = input(print("To buy the Elixir, type E. To buy the weapon, type W. To buy the armor, type R. To buy nothing, type N."))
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
        elif selection1 == "W" or selection1 == "w":
            if (LIST_WEAPONS[nextWeapon] == "ignore") is True:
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
            if (LIST_ARMORS[nextArmor] == "ignore") is True:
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
    return earnedMoney, playerATK, playerDEF, playerHP, weaponHeld, armorHeld

def death_screen(gameLevel, enemyName, earnedMoney, weaponHeld, armorHeld, playerATK, playerDEF):
    print("You lost!")
    finalScoreName = input("Please enter your name: ")
    split_text()
    print(f"{finalScoreName}'s Final Results:")
    print(f"You made it to the {enemyName} fight in Level {gameLevel+1}.")
    print(f"Your final weapon and armor were the {weaponHeld} and the {armorHeld}.") # v
    print(f"You had {playerATK} ATK and {playerDEF} DEF. You left behind {earnedMoney} GOLD.") # might make this a function
    thank_you(finalScoreName)
    if gameLevel <= 2:
        print("...By the way. You didn't hear this from me, but...")
        print("If the game's too hard, try answering PASS in all caps at the very start of the game.")

def thank_you(finalScoreName):
    print(f"Thank you for playing my game, {finalScoreName}! Hope you enjoyed it.")
    print("If you wanna play again, just run another debug instance.")


"""
    
def game_start():  #check for first playthrough?
    
def game_win():
    
    
def equip_weapon(newWeapon, currentWeapon, wepATK, wepDEF):
    reply1 = input(print(f"Equip the {newWeapon}? Type Y to equip: "))
    if reply1 == "Y" or "y":
        print(f"You equiped the {newWeapon}!")
        print(f"You threw away {currentWeapon}.")
        currentWeapon = 
    else:
        print(f"You did not equip the {newWeapon}.")
    print(f"Your current weapon has {wepATK} ATK and {wepDEF} DEF.")
    return currentWeapon

def equip_armor(newArmor, currentArmor):
    reply2 = input(print(f"Equip the {newArmor}? Type Y to equip:  "))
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
    earnedMoney = 10 # initial GOLD
    loseFlag = False
    enemyHP = 0 # placeholder
    weaponHeld = LIST_WEAPONS[0]
    weaponATK = WEAPON_STATS[0]
    weaponDEF = WEAPON_STATS[1]
    armorHeld = LIST_ARMORS[0]
    armorATK = ARMOR_STATS[0]
    armorDEF = ARMOR_STATS[1]

    print("This is the beginning of the game. Story will go here.")
    passwordCheck = input(print("Did that make sense to you? Yes or no: "))
    if passwordCheck == "PASS":
        earnedMoney = earnedMoney + 60
        print(f"Well, look at that. You've got {earnedMoney} GOLD!")
        print("Alright. Off you go now.")
    else:
        print("Well, you'll have to escape from here either way, so...")

    while gameLevel <= 7: #9 total levels, final level is in separate spot
        if gameLevel == 8:
            break
        gameLevel, enemyName, enemyATK, enemyDEF, enemyHP = battle_start(gameLevel)   # AI Disclaimer: Google explained to me how to take multiple returns, but i did not use any generated code
        if gameLevel == 8:
            break
        loseFlag, enemyName, playerHP = battle_ongoing(gameLevel, playerATK, playerDEF, playerHP, enemyName, enemyATK, enemyDEF, enemyHP)
        if loseFlag == True:
            death_screen(gameLevel, enemyName, earnedMoney, weaponHeld, armorHeld, playerATK, playerDEF)
            print("Death Screen Placeholder")
            break
        else:
            earnedMoney, playerHP = battle_won(gameLevel, enemyName, earnedMoney, playerHP)

        earnedMoney, playerATK, playerDEF, playerHP, weaponHeld, armorHeld = shopping(gameLevel, earnedMoney, playerHP, weaponHeld, weaponATK, weaponDEF, armorHeld, armorATK, armorDEF)

    print("test")


if __name__ == '__main__': 
    main() 