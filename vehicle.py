# Input total number of vehicles and total number of wheels
V = int(input("Enter total number of vehicles: "))
W = int(input("Enter total number of wheels: "))

# Calculate number of four-wheelers and two-wheelers
four_wheelers = (W - 2 * V) // 2
two_wheelers = V - four_wheelers

# Check if the solution is valid
if W % 2 != 0 or two_wheelers < 0 or four_wheelers < 0:
    print("Invalid input")
else:
    print("Number of two-wheelers =", two_wheelers)
    print("Number of four-wheelers =", four_wheelers)