# Variables to keep track of all the hot dogs sold
# Question John is the owner of a hotdog stand. He sells three (3) types of hot dogs, 
# Traditional, Veggie Dog, and Curry Hot Dog. He would like a simple console 
# based system to assist him in tallying and determining which type of hot dog is 
# more popular. 
# As he intends to enter the data as the orders come in, he would like the system 
# to present the options of the hot dogs in a repeated loop, with an extra option 
# to tally and exit the system. This will be done with menu options like: 1, 2, 3, 4.
# When an option is selected, the user is presented with a chance to enter a 
# whole number, indicating the number sold. 
# The tally option (4) would display the number sold for each type of hot dog with 
# a percentage of the total number of hot dogs sold before exiting.
# Remember, John may not always hit the proper keys!

#record the variables
traditional = 0
veggie_dog = 0
curry_hot_dog = 0
while True:
    print ("/nHot dog menu")
    print ("1. traditional")
    print ("2. veggie dog")
    print ("3. curry dog")
    print ("4. tally and then exit")

choice = input("enter your number 1-4: ")

if choice == "1":
        try:
                    number = int(input("Enter the number of Traditional Hot Dogs sold: "))
        
                    if number < 0:
                        print("Please enter a whole number greater than or equal to 0.")
                    else:
                        #traditional += number



