# ---------------------------------------------
# Fibonacci Sequence Generator
# ---------------------------------------------
# This program prints the Fibonacci sequence
# up to the n-th term entered by the user.
# ---------------------------------------------

# Asking user for number of terms
nterms = int(input("How many terms? "))

# Initial two numbers of Fibonacci sequence
n1, n2 = 0, 1
count = 0
 
# Validate input
if nterms <= 0:
    print("Please enter a positive integer.")

# If only one term needed
elif nterms == 1:
    print("Fibonacci sequence up to 1 term:")
    print(n1)

# If more than one term
else:
    print("Fibonacci sequence:")
    while count < nterms:
        print(n1)  # Print current number

        # Calculate next number in sequence
        nth = n1 + n2

        # Update values for next loop
        n1, n2 = n2, nth

        # Move to next term
        count += 1
