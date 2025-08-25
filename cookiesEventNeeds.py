import math
import sys

def log_print(message, log_file):
    print(message)
    print(message, file=log_file)

def main():
    with open("cookie_event_log.txt", "w") as log_file:
        log_print(" Welcome to the Cookies and Milk Event/Bag Production Planner! ", log_file)

        userAnswer = input("Would this be for an Event, or Production? \nPlease type event or production, type e to end the program: ").lower()

        while userAnswer != "e":
            if userAnswer == 'event':
                try:
                    # Ask user for the number of cookies for each type Classics, Double Troubles, S'mores
                    num_cookies_of_classics = int(input("How many Classic cookies would you like to make for the event? "))
                    num_cookies_of_double_troubles = int(input("How many Double Trouble cookies would you like to make for the event? "))
                    num_cookies_of_smores = int(input("How many S'mores cookies would you like to make for the event? "))
                except ValueError:
                    print("Please enter a valid number.")

                print("--------------------------Cookies and Milk Event Planner - Needed for Baking---------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("------------------------------CLASSIC CHOCOLATE CHIP - Recipe Event Ratios-----------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")

                if num_cookies_of_classics > 0:
                    # Determine quantities for ratios
                    classic_mix_recipe_multiplier = math.ceil(num_cookies_of_classics / 5)
                    classic_eggs = (classic_mix_recipe_multiplier * 1)
                    classic_butter = (classic_mix_recipe_multiplier * 85)
                    print("Classic Chocolate Chip: Multiplier: ", classic_mix_recipe_multiplier)
                    print("| Ingredient Name |----------| Ingredient Grams |-------------------------------------------------------------")

                    print("Butter for Batch:             ", classic_butter,"g")
                    print("Granulated Sugar:             ", (classic_mix_recipe_multiplier * 50), "g")
                    print("Brown Sugar:                  ", (classic_mix_recipe_multiplier * 73), "g")
                    print("Classic Egg Count:            ", classic_eggs)
                    print("                              ")
                    print("All Purpose Flour:            ", (classic_mix_recipe_multiplier * 172), "g")
                    print("Baking Powder:                ", (classic_mix_recipe_multiplier * 3), "g")
                    print("Baking Soda:                  ", (classic_mix_recipe_multiplier * 3), "g")
                    print("Salt:                         ", (classic_mix_recipe_multiplier * 2), "g")
                    print("Cornstarch:                   ", (classic_mix_recipe_multiplier * 10), "g")
                    print("Chocolate chunks:             ", (classic_mix_recipe_multiplier * 132), "g")
                    print(" ")

                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("------------------------------------DOUBLE TROUBLE - Recipe Event Ratios-------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")

                if num_cookies_of_double_troubles > 0:
                    # Determine quantities for ratios
                    double_trouble_mix_recipe_multiplier = math.ceil(num_cookies_of_double_troubles / 5)
                    double_trouble_eggs = (double_trouble_mix_recipe_multiplier * 1)
                    double_trouble_butter = (double_trouble_mix_recipe_multiplier * 85)
                    print("Double Trouble: Multiplier: ", double_trouble_mix_recipe_multiplier)
                    print("| Ingredient Name |----------| Ingredient Grams |-------------------------------------------------------------")

                    print("Butter for Batch:             ", double_trouble_butter, "g")
                    print("Granulated Sugar:             ", (double_trouble_mix_recipe_multiplier * 50), "g")
                    print("Brown Sugar:                  ", (double_trouble_mix_recipe_multiplier * 73), "g")
                    print("Classic Egg Count:            ", double_trouble_eggs)
                    print("                              ")
                    print("All Purpose Flour:            ", (double_trouble_mix_recipe_multiplier * 135), "g")
                    print("CoCo Powder:                  ", (double_trouble_mix_recipe_multiplier * 38), "g")
                    print("Baking Powder:                ", (double_trouble_mix_recipe_multiplier * 3), "g")
                    print("Baking Soda:                  ", (double_trouble_mix_recipe_multiplier * 3), "g")
                    print("Salt:                         ", (double_trouble_mix_recipe_multiplier * 2), "g")
                    print("Chocolate chunks:             ", (double_trouble_mix_recipe_multiplier * 132), "g")
                    print(" ")

                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("----------------------------------------S'MORES - Recipe Event Ratios----------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")

                if num_cookies_of_smores > 0:
                    # Determine quantities for ratios
                    smores_mix_recipe_multiplier = math.ceil(num_cookies_of_smores / 5)
                    smores_eggs = (smores_mix_recipe_multiplier * 1)
                    smores_butter = (smores_mix_recipe_multiplier * 56)
                    print("S'mores multiplier: ", smores_mix_recipe_multiplier)
                    print("| Ingredient Name |----------| Ingredient Grams |-------------------------------------------------------------")

                    print("Butter for Batch:             ", smores_butter, "g")
                    print("Granulated Sugar:             ", (smores_mix_recipe_multiplier * 45), "g")
                    print("Brown Sugar:                  ", (smores_mix_recipe_multiplier * 62), "g")
                    print("Classic Egg Count:            ", smores_eggs)
                    print("                              ")
                    print("All Purpose Flour:            ", (smores_mix_recipe_multiplier * 122), "g")
                    print("Graham Crackers:              ", (smores_mix_recipe_multiplier * 99), "g")
                    print("Baking Soda:                  ", (smores_mix_recipe_multiplier * 3), "g")
                    print("Chocolate chips mini:         ", (smores_mix_recipe_multiplier * 59), "g")
                    print("Dandies Mellows:              ", (smores_mix_recipe_multiplier * 56), "g")
                    print(" ")

                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("------------------------------| Cookies and Milk Grocery List For EGGS & BUTTER |----------------------------------")
                print("Total Number of Eggs Needed For This Event: ", (classic_eggs + double_trouble_eggs + smores_eggs))
                print("Total Number of Bricks of Butter Needed For This Event: ", ((math.ceil((classic_butter + double_trouble_butter + smores_butter) / 454))))
                print(" ")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("-----------------------------------------| Expected Cookie Totals |------------------------------------------------")
                print("| Type of Cookie |-----------------------| Quantities |------------------------------------------------------------")
                print("Estimated Classics:                      ", (classic_mix_recipe_multiplier * 5))
                print("Estimated Double Troubles:               ", (double_trouble_mix_recipe_multiplier * 5))
                print("Estimated S'mores:                       ", (smores_mix_recipe_multiplier * 5))
                print("Potential Income at Event:              $", ((classic_mix_recipe_multiplier * 5) + (double_trouble_mix_recipe_multiplier * 5) + (smores_mix_recipe_multiplier * 5)) * 5)




            if userAnswer == 'production':
                try:
                    # Ask user for the number of Bags for each type: Double Troubles, S'mores
                    num_of_double_trouble_bags = int(input("How many Double Trouble cookie mixes would you like to make? "))
                    num_of_smores_bags = int(input("How many S'mores cookie mixes would you like to make? "))
                except ValueError:
                    print("Please enter a valid number.")

                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("--------------------------------DOUBLE TROUBLE - Recipe Production Ratios------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")

                if num_of_double_trouble_bags > 0:
                    # Determine quantities for ratios
                    print("Double Trouble: Multiplier: ", num_of_double_trouble_bags)
                    print("| Ingredient Name |----------| Ingredient Grams |-------------------------------------------------------------")

                    print("Granulated Sugar:             ", (num_of_double_trouble_bags * 50), "g")
                    print("Brown Sugar:                  ", (num_of_double_trouble_bags * 73), "g")
                    print("                              ")
                    print("All Purpose Flour:            ", (num_of_double_trouble_bags * 135), "g")
                    print("CoCo Powder:                  ", (num_of_double_trouble_bags * 38), "g")
                    print("Baking Powder:                ", (num_of_double_trouble_bags * 3), "g")
                    print("Baking Soda:                  ", (num_of_double_trouble_bags * 3), "g")
                    print("Salt:                         ", (num_of_double_trouble_bags * 2), "g")
                    print("Chocolate chips:             ", (num_of_double_trouble_bags * 132), "g")
                    print(" ")

                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("------------------------------------S'MORES - Recipe Production Ratios---------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")

                if num_of_smores_bags > 0:
                    # Determine quantities for ratios
                    print("S'mores multiplier: ", num_of_smores_bags)
                    print("| Ingredient Name |----------| Ingredient Grams |-------------------------------------------------------------")

                    print("Granulated Sugar:             ", (num_of_smores_bags * 45), "g")
                    print("Brown Sugar:                  ", (num_of_smores_bags * 62), "g")
                    print("                              ")
                    print("All Purpose Flour:            ", (num_of_smores_bags * 122), "g")
                    print("Graham Crackers:              ", (num_of_smores_bags * 99), "g")
                    print("Baking Soda:                  ", (num_of_smores_bags * 3), "g")
                    print("Chocolate chips mini:         ", (num_of_smores_bags * 59), "g")
                    print("Dandies Mellows:              ", (num_of_smores_bags * 56), "g")
                    print(" ")

                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")
                print("-------------------------------------------------------------------------------------------------------------------")


            # Break the loop
            userAnswer = input("Would this be for an Event, or Production? \nPlease type event or production, type e to end the program: ").lower()



  #math.ceil(4.3) = 5




if __name__ == "__main__":
    main()
