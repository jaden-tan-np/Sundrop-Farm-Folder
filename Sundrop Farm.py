# Game variables
game_vars = {
    'day': 1,
    'energy': 10,
    'money': 20,
    'bag': {},
    'total_seeds': 0,
    'player_position': [2, 2]
    }
seed_list = ['LET', 'POT', 'CAU']
seeds = {
    'LET': {'name': 'Lettuce',
            'price': 2,
            'growth_time': 2,
            'crop_price': 3
            },

    'POT': {'name': 'Potato',
            'price': 3,
            'growth_time': 3,
            'crop_price': 6
            },

    'CAU': {'name': 'Cauliflower',
            'price': 5,
            'growth_time': 6,
            'crop_price': 14
            },
}

farm = [ [None, None, None, None, None],
[None, None, None, None, None],
[None, None, 'House', None, None],
[None, None, None, None, None],
[None, None, None, None, None] ]

#-----------------------------------------------------------------------
# in_town(game_vars)
#
#    Shows the menu of Albatross Town and returns the player's choice
#    Players can
#      1) Visit the shop to buy seeds
#      2) Visit the farm to plant seeds and harvest crops
#      3) End the day, resetting Energy to 10 and allowing crops to grow
#
#      9) Save the game to file
#      0) Exit the game (without saving)
#-----------------------------------------------------------------------
def in_town(game_vars, farm):
    print("You are in Albatross Town")
    show_stats(game_vars)
    print("1) Visit Shop")
    print("2) Visit Farm")
    print("3) End Day")
    print("\n9) Save Game")
    print("0) Exit Game")
    player_input = input("Your choice? ")
    if player_input == "1":
        in_shop(game_vars)
    elif player_input == "2":
        in_farm(game_vars, farm)
    elif player_input == "3":
        end_day(game_vars)
    elif player_input == "9":
        save_game(game_vars, farm)
    elif player_input == "0":
        quit()

#----------------------------------------------------------------------
# in_shop(game_vars)
#
#    Shows the menu of the seed shop, and allows players to buy seeds
#    Seeds can be bought if player has enough money
#    Ends when player selects to leave the shop
#----------------------------------------------------------------------
def in_shop(game_vars):
    while True:
        print("Welcome to Pierce's Seed Shop!")
        show_stats(game_vars)
        seed_choice = ""
# get player_input to know what seed to get
        while True:
            print("What do you wish to buy?")
            seed_index = 1
            print("{}             {}   {}   {}".format("Seed", "Price", "Days to Grow", "Crop Price"))
            print("--------------------------------------------------")
            for i in seeds.values():
                print("{})  {:<14} {}          {}             {}".format(seed_index, i["name"], i["price"], i["growth_time"], i["crop_price"]))
                seed_index += 1
            print("\n0)  Leave")
            print("--------------------------------------------------\n")
            player_input = input("Your choice? ")
            try:
                seed_choice = seed_list[int(player_input) - 1]
                break
            except:
                print("That's not an option.")
        if player_input == "0":
            break
        if seed_choice == "":
            pass
        else:
            print("You have $" + str(game_vars["money"]))
# this forces the input to be an integer equal to or greater than 0
            while True:
                try: 
                    count = int(input("How many do you wish to buy? "))
                    if count >= 0: 
                        break
                    else:
                        print("That's not a valid amount.")
                except ValueError:
                    print("That's not a valid amount.")
            total_cost = count * seeds[seed_choice]["price"]
# check if we have enough money to make the purchase
            if game_vars["total_seeds"] + count <= 10:
                if game_vars["money"] >= total_cost:
                    game_vars["money"] -= total_cost
# set the value of the seed to the count if the count doesn't exist, or add to it if it does
                    if seed_choice not in dict(game_vars["bag"]).keys():
                        game_vars["bag"][seed_choice] = count
                        game_vars["total_seeds"] += count
                    else:
                        game_vars["bag"][seed_choice] += count
                        game_vars["total_seeds"] += count
                else:
                    print("You can't afford that!")
            else:
                print("Your bag can't carry that many total seeds!")
    pass


#----------------------------------------------------------------------
# draw_farm(farm, farmer_row, farmer_col)
#
#    Draws the farm
#    Each space on the farm has 3 rows:
#      TOP ROW:
#        - If a seed is planted there, shows the crop's abbreviation
#        - If it is the house at (2,2), shows 'HSE'
#        - Blank otherwise
#      MIDDLE ROW:
#        - If the player is there, shows X
#        - Blank otherwise
#      BOTTOM ROW:
#        - If a seed is planted there, shows the number of turns before
#          it can be harvested
#        - Blank otherwise
#----------------------------------------------------------------------
def draw_farm(farm, farmer_row, farmer_col):
    farm_length = len(farm[0])
    farm_height = len(farm)
# i here is the index of the  
    for i in range(farm_height):
# each "for j in range" loop here handles a different tile of the row in the farm
# it has to check 2 values in the farm list and also print the player if it's on the tile        
        for j in range(farm_length):
            print("+-----", end = "")
        print("+")
        for j in range(farm_length):
            if farm[i][j] == None: 
                print("|     ", end = "")
            elif farm[i][j] == "House": 
                print("|{:^5}".format("HSE"), end = "")
            else: 
                print("|{:^5}".format(farm[i][j][0]), end = "")
        print("|") # new line
        for j in range(farm_length):
            if farmer_col == j and farmer_row == i:
                print("|  X  ", end = "")
            else: 
                print("|     ", end = "")
        print("|") # ditto
        for j in range(farm_length):
            if farm[i][j] == None: 
                print("|     ", end = "")
            elif farm[i][j] == "House": 
                print("|     ", end = "")
            else: 
                print("|{:^5}".format(max(farm[i][j][1], 0)), end = "")
        print("|") # ditto
    for j in range(farm_length):
        print("+-----", end = "")
    print("+")
    pass

#----------------------------------------------------------------------
# in_farm(game_vars, farm))
#
#    Handles the actions on the farm. Player starts at (2,2), at the
#      farmhouse.
#
#    Possible actions:
#    W, A, S, D - Moves the player
#      - Will show error message if attempting to move off the edge
#      - If move is successful, Energy is reduced by 1
#
#    P - Plant a crop
#      - Option will only appear if on an empty space
#      - Shows error message if there are no seeds in the bag
#      - If successful, Energy is reduced by 1
#
#    H - Harvests a crop
#      - Option will only appear if crop can be harvested, i.e., turns
#        left to grow is 0
#      - Option shows the money gained after harvesting
#      - If successful, Energy is reduced by 1
#
#    R - Return to town
#      - Does not cost energy
#----------------------------------------------------------------------
def in_farm(game_vars, farm):
# seeds will be inserted into the farm in the format [seed_name, growth_time]
    game_vars["player_position"] = [2, 2]
    while True:
        draw_farm(farm, game_vars["player_position"][0], game_vars["player_position"][1])
        current_tile = farm[game_vars["player_position"][0]][game_vars["player_position"][1]]
        print("Energy: {}".format(game_vars["energy"]))
        print("[WASD] Move")
        if current_tile == None and game_vars["total_seeds"] > 0:
            print("P)lant a seed")
        elif type(current_tile) == list:
            if current_tile[1] <= 0:
                print("H)arvest {} for ${}".format(seeds[current_tile[0]]["name"], seeds[current_tile[0]]["crop_price"]))
        print("R)eturn to Town")
        player_input = input("Your choice? ").lower()
# the first element of player_position handles the y-position and the second handles the x-position
        if player_input == "w" and game_vars["energy"] > 0:
            if game_vars["player_position"][0] - 1 < 0:
                print("You can't go there.")
            else:
                game_vars["player_position"][0] -= 1
                game_vars["energy"] -= 1
        elif player_input == "a" and game_vars["energy"] > 0:
            if game_vars["player_position"][1] - 1 < 0:
                print("You can't go there.")
            else:
                game_vars["player_position"][1] -= 1
                game_vars["energy"] -= 1
        elif player_input == "s" and game_vars["energy"] > 0:
            if game_vars["player_position"][0] + 1 > 4:
                print("You can't go there.")
            else:
                game_vars["player_position"][0] += 1
                game_vars["energy"] -= 1
        elif player_input == "d" and game_vars["energy"] > 0:
            if game_vars["player_position"][1] + 1 > 4:
                print("You can't go there.")
            else:
                game_vars["player_position"][1] += 1
                game_vars["energy"] -= 1
        elif player_input == "p" and game_vars["energy"] > 0 and game_vars["total_seeds"] > 0: # check if planting is possible
            if current_tile != None and current_tile != "House":
                print("There's already a plant here!")
            elif current_tile == "House":
                print("You can't plant at your house!")
            elif game_vars["total_seeds"] == 0:
                print("You don't have any seeds to plant with.")
            else:
                print("What do you wish to plant?")
                print("-----------------------------------------------------")
                print("    {}{:>26}{:>12}{:>11}".format("Seed", "Days to Grow", "Crop Price", "Available"))
                print("-----------------------------------------------------")
                
                seed_index = 1
                seed_planting_list = []
# we need a list that keeps track of the seeds we have to prevent cases like the player only
# having cauliflower and having it listed as 3), which would be wrong.
                for key, value in game_vars["bag"].items():
                    if value > 0:
                        print("{}) {:<22}{} {:>12} {:>11}".format(seed_index, seeds[key]["name"], seeds[key]["growth_time"], seeds[key]["crop_price"], value))
                        seed_index += 1
                        seed_planting_list.append(key)
                print("\n0) Leave")
                while True:
                    try:
                        chosen_seed = int(input("Your choice? ")) - 1
                        if chosen_seed == -1: # will only be true if the player inputs 0
                            break
                        chosen_seed = seed_planting_list[chosen_seed]
                        if game_vars["bag"][chosen_seed] > 0:
                            break
                        else:
                            print("You don't have any seeds of that type any more!")
                    except ValueError:
                        print("That's not an option.")
# this is the line that adds the plant and growth time to the tile of the farm we're on
                if chosen_seed == -1: # this is only true if we picked 0 earlier and restarts the loop
                    continue
                farm[game_vars["player_position"][0]][game_vars["player_position"][1]] = [chosen_seed, seeds[chosen_seed]["growth_time"]]
                game_vars["bag"][chosen_seed] -= 1
                game_vars["energy"] -= 1
                game_vars["total_seeds"] -= 1
        elif player_input == "h" and type(current_tile) == list and game_vars["energy"] > 0:
            if current_tile[1] <= 0:
               print("You harvest the {} and sold it for ${}!".format(seeds[current_tile[0]]["name"].capitalize(), seeds[current_tile[0]]["crop_price"]))
               game_vars["money"] += seeds[current_tile[0]]["crop_price"]
               game_vars["energy"] -= 1
# we have to update the farm list directly instead of current_tile
# current_tile is a variable we set and changing it doesn't affect the farm itself
               farm[game_vars["player_position"][0]][game_vars["player_position"][1]] = None
            else:
                print("This plant isn't fully grown yet.")
        
        elif player_input in ("h", "p", "w", "a", "s", "d") and game_vars["energy"] == 0:
            print("You’re too tired. You should get back to town.")
        elif player_input == "r":
            break
        else:
            print("That's not an option.")

#----------------------------------------------------------------------
# show_stats(game_vars)
#
#    Displays the following statistics:
#      - Day
#      - Energy
#      - Money
#      - Contents of Seed Bag
#----------------------------------------------------------------------
def show_stats(game_vars):
    print("+--------------------------------------------------+")
    print("| Day {:<12} Energy: {:<10} Money: ${:<5}|".format(game_vars["day"], game_vars["energy"], game_vars["money"]))
    # check if the bag is empty
    if game_vars["total_seeds"] == 0:
        print("| {:<49}|".format("You have no seeds."))
    else:
        print("| {:<49}|".format("Your seeds:"))
        for key, value in dict(game_vars["bag"]).items():
            if value > 0:
                print("|{:>12}:        {:<27}  |".format(str(seeds[key]["name"]).capitalize(), value))
    print("+--------------------------------------------------+")
    pass

#----------------------------------------------------------------------
# end_day(game_vars)
#
#    Ends the day
#      - The day number increases by 1
#      - Energy is reset to 10
#      - Every planted crop has their growth time reduced by 1, to a
#        minimum of 0
#----------------------------------------------------------------------
def end_day(game_vars):
    game_vars["day"] += 1
    game_vars["energy"] = 10
    for i in farm:
        for j in i:
            if j == None or j == "House":
                pass
            else:
                j[1] -= 1 # decrement plant growth time



#----------------------------------------------------------------------
# save_game(game_vars, farm)
#
#    Saves the game into the file "savegame.txt"
#----------------------------------------------------------------------
def save_game(game_vars, farm):
    with open("savegame.txt", "w") as datafile:
        for key, value in dict(game_vars).items():
            if key == "player_position":
                pass
            else:
                datafile.write("{}${}".format(key, value))
                datafile.write("\n")
# write the farm state to the file
        for i in farm:
            for j in i:
                datafile.write(str(j) + "$")
            datafile.write("\n")
    pass

#----------------------------------------------------------------------
# load_game(game_vars, farm)
#
#    Loads the saved game by reading the file "savegame.txt"
#----------------------------------------------------------------------
def load_game(game_vars, farm):
    with open("savegame.txt") as datafile:
        savegame = datafile.readlines()
        savegame_vars = savegame[:5]
        savegame_farm = savegame[6:]
# handling the player variables first
    for i in savegame_vars:
        i = i.strip().split("$")
        if i[0] == "bag": # check if it's the bag
            game_vars["bag"] = {}
            for j in i[1][1:-1].split(", "):
                j = j.split(": ")
                j[0] = j[0][1:-1]
# directly updates the bag dictionary with the values extracted from j
                game_vars["bag"][j[0]] = int(j[1].strip("\t")) # a \t showed up one time and i'm not sure why. catching it here
        else:
            game_vars[i[0]] = int(i[1])
# handling the farm
    for i in range(len(savegame_farm)):
        savegame_farm[i] = savegame_farm[i].strip().split("$")
        for j in range(len(savegame_farm[i])):
            if savegame_farm[i][j] == "None":
                farm[i][j] = None
            elif savegame_farm[i][j] == "House":
                farm[i][j] = "House"
            elif savegame_farm[i][j] == "": # this is specifically to catch the empty strings this method of saving creates
                pass
            else: # at this point the contents of the tile must be plant properties
                plant = savegame_farm[i][j][1:-1]
                plant = plant.split(", ")
                plant[0] = plant[0][1:-1]
                plant[1] = int(plant[1])
                farm[i][j] = plant      

#----------------------------------------------------------------------
# save_highscore(game_vars)
#
#    prompts the player for a name and then saves the player's highscore
#    as one of the top five scores in highscores.txt
#
#    what this function does is take the 5 scores in the file already, 
#    add them to a list, and then add our high score to the list.
#    then, it sorts by the score, and writes the top 5 scores back into the file.
#----------------------------------------------------------------------
def save_highscore(game_vars):
# add the score to the list in the form [player_name, money]
    score_list = []
    while True:
        player_name = input("Congrats! Input your name: ")
        if player_name.find("$") == -1:
            break
        elif player_name == "":
            print("You can't enter an empty name!")
        else:
            print("Don't use dollar signs, you're not a shop!") # needed to prevent split methods down there from breaking
    try:
        datafile = open("highscores.txt", "r")
        score_data = datafile.readlines()
        datafile.close()
        for i in score_data:
            score_list.append(i.strip().split("$"))
        score_list.append([player_name, game_vars["money"] - 100])
# this lambda passes in x[1] as the key we use so we can sort by score
        score_list.sort(key = lambda x: int(x[1]), reverse = True)
        datafile = open("highscores.txt", "w")
# only the top 5 scorers have their scores written into the file
# this also saves us from having to remove something from the list manually
        for i in range(min(len(score_data) + 1, 5)):
            datafile.write(score_list[i][0] + "$" + str(score_list[i][1]) + "\n")
        datafile.close()
    except FileNotFoundError:
        with open("highscores.txt", "w") as datafile:
# sets up the file for adding the scores to later
            datafile.write("{}${}\n".format(player_name, game_vars["money"]))
    pass
#----------------------------------------------------------------------
# show_highscore(game_vars)
#
#    displays the scores in highscores.txt in a formatted form
#----------------------------------------------------------------------
def show_highscore():
    print("Highscores:")
    try:
        with open("highscores.txt", "r") as datafile:
            high_scores = datafile.readlines()
        score_index = 1
        print("   {:<18}     {}".format("Name", "Money"))
        for i in high_scores:
            i = i.split("$")
            print("{}) {:<21}  {:>6}".format(score_index, i[0] + ":", "$" + i[1]))
            score_index += 1
    
    except FileNotFoundError:
        print("No highscores have been saved yet.")
    pass
#----------------------------------------------------------------------
#    Main Game Loop
#----------------------------------------------------------------------

print("----------------------------------------------------------")
print("Welcome to Sundrop Farm!")
print()
print("You took out a loan to buy a small farm in Albatross Town.")
print("You have 30 days to pay off your debt of $100.")
print("You might even be able to make a little profit.")
print("How successful will you be?")
print("----------------------------------------------------------")

# Write your main game loop here
chosen_quit = ""
while True:
    try:
        print("1) Start a new game")
        print("2) Load a saved game")
        print("3) Show high score leaderboard")
        print()
        print("0) Exit Game")
        user_input = int(input("Your choice? "))
        if user_input == 1:
            break
        elif user_input == 2:
# set variables to the values in savegame.txt
            try:
                load_game(game_vars, farm)
                break
            except FileNotFoundError:
                print("You don't have a saved game!")
        elif user_input == 3:
            show_highscore()
        elif user_input == 0:
            chosen_quit = True
            break
    except:
        print("That's not an option.")
# trying to quit in the while loop breaks it, so we use this if statement instead
if chosen_quit == True:
    quit()
while True:
    if game_vars["day"] > 20:
        break
    else:
        in_town(game_vars, farm)
print("You have ${} after 20 days.".format(game_vars["money"]))
if game_vars["money"] >= 100:
    print("You paid off your debt of $100 and made a profit of ${}".format(game_vars["money"] - 100))
    print("You win!")
    save_highscore(game_vars)
else:
    print("You did not pay off your debt of $100.")
    print("You lose.")