# Zaby bareyalai and Timothy Johnson
# Rubber Duck Reservoir Program
# This program estimates how many rubber ducks are needed
# to cover a 5000 square metre reservoir.

# INPUT

# Store the area of the reservoir in square metres.
reservoir_area = 5000

# Store the length of one rubber duck in metres.
# The duck was originally measured as 10 cm, which is 0.10 m converted.
duck_length = 0.10

# Store the width of one rubber duck in metres.
# The duck was originally measured as 8 cm, which is 0.08 m converted.
duck_width = 0.08


# PROCESS

# Calculate the area occupied by one rubber duck.
# Area of a rectangle = length × width.
duck_area = duck_length * duck_width

# Calculate how many ducks are needed.
# We divide the total reservoir area by the area of one duck.
number_of_ducks = reservoir_area / duck_area

# OUTPUT

# Display the estimated number of rubber ducks required.
print("The estimated number of rubber ducks required is:", number_of_ducks)

#notes taken 
# Notes:

# - We estimate that the reservoir has an area of 5000 square metres.

# - We used a rubber duck that is 10 cm long and 8 cm wide.

# - We converted the duck measurements from centimetres to metres so that

# they use the same units as the reservoir.

# - We treated the rubber duck like a rectangle so we could calculate its area.

# - To find the area of one duck, we multiplied its length by its width.

# - To find the number of ducks needed, we divided the reservoir area

# by the area of one duck.

# - The final answer is an estimate because real rubber ducks are not

# perfect rectangles and there would probably be some gaps between them.

# - Based on these assumptions, we estimate that 625,000 ducks would be

# needed to cover the reservoir.
