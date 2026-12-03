# The Problem (Review)
# A small, local ice cream shop is trying to conservatively 
# forecast their stock of ice cream. They sell kiddie cones (1/2 
# scoop), small cones (1 scoop), medium cones (2 scoops) and 
# sometimes large ones (3 scoops). A scoop is generally 
# measured as roughly ½ cup of ice cream, or 120 mL.
# To maximize expiration dates and minimize cold storage, 
# given a certain amount of each size that was sold, they want 
# to identify the amount of ice cream sold in 1 week.

# Ask the user how many kiddie cones were sold during the week.
kiddie_cones = int(input("Enter the number of kiddie cones sold: "))

# Ask the user how many small cones were sold during the week.
small_cones = int(input("Enter the number of small cones sold: "))

# Ask the user how many medium cones were sold during the week.
medium_cones = int(input("Enter the number of medium cones sold: "))

# Ask the user how many large cones were sold during the week.
large_cones = int(input("Enter the number of large cones sold: "))

# A kiddie cone has half a scoop, which is about 60 mL.
kiddie_ice_cream = kiddie_cones * 60

# A small cone has one scoop, which is about 120 mL.
small_ice_cream = small_cones * 120

# A medium cone has two scoops, which is about 240 mL.
medium_ice_cream = medium_cones * 240

# A large cone has three scoops, which is about 360 mL.
large_ice_cream = large_cones * 360

# Add the amount of ice cream from all four cone sizes together.
total_ice_cream = kiddie_ice_cream + small_ice_cream + medium_ice_cream + large_ice_cream

# Display the total amount of ice cream sold during the week.
print("Total ice cream sold this week:", total_ice_cream, "mL")