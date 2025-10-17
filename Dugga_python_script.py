# Dugga_python:script - Lejla Gradjan 
# Task 1 - Loops/If/else
# Part 1 A:
# The provided list of numbers
numbers = [15, -5, 12, 7, 10, -7, 3, -10, 4]
sum_higher = 0

for n in numbers:                 #Looping through each number in the list and sum the numbers that are >=10
    if abs(n) >= 10:
        sum_higher += n

print("Sum of numbers with >= 10:", sum_higher)  # Printing the total sum 
# or print(sum_higher)

# Part 1 B:
# Creating an empty list to store cubes of negative numbers
cub = []

for n in numbers:         # Looping through each number in the list and if it is negative, cube (n**3)the negative numbers
    if n < 0:
        cub.append(n ** 3)

print("Cubes of neg.numbers:", cub)  # Printing the list of cubes for all negative numbers
# or print(cub)

# Part 1 C:
# Finding the first repeated number (treating x and -x as the same)
seen = []                # storing absolute values already seen
first_repeat = None      # variable, keeping the first repeat

for n in numbers:
    if abs(n) in seen:          # looping through checking absolute value
        first_repeat = abs(n)   # storing the repeated value (absolute)
        break                   # stopping search after the first repeat
    else:
        seen.append(abs(n))     # storing absolute value in seen list

print(first_repeat if first_repeat is not None else "No repeats")

# ----------------------Task 2-------------------------------
# Importing the libraries
import csv
import pandas as pd
import matplotlib.pyplot as plt

# Task 2.1 — Reading the CSV file
input_file = 'brca_head500_genes.csv' 

# Reading the csv file to a pandas dataframe
df = pd.read_csv(input_file, sep=',')
print("Column names in the CSV file:")  # Printing column names to see the file loaded
print(df.columns)

# Task 2.2.1 and 2.2.3  
#  Plotting function and definition 
def plot_fpm_distribution(df):
    plt.hist(df["fpkm_log2"], bins=40, color='lightgreen', edgecolor='black')  # Create the histogram, bins=40 makes the histogram look better, then color added, without bins and color it does not look good) 
    plt.title("Distribution of gene expression") # Adding plot title
    plt.xlabel("Expression")               # Adding axis labels
    plt.ylabel("Number of genes")
    plt.savefig("fpm_distribution.png")  # Saving the figure
    plt.show()  # Showing the figure

# Task 2.2.2 — Calling the function
plot_fpm_distribution(df)