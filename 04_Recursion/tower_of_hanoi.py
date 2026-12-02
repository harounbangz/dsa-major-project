
# Tower of Hanoi using recursion

def tower_of_hanoi(n, source, auxiliary, destination):

    # Base case
    if n == 1:

        print(
            f"Move disk 1 from {source} "
            f"to {destination}"
        )

        return

    # Move n-1 disks from source to auxiliary
    tower_of_hanoi(
        n - 1,
        source,
        destination,
        auxiliary
    )

    # Move the largest remaining disk
    print(
        f"Move disk {n} from {source} "
        f"to {destination}"
    )

    # Move n-1 disks from auxiliary to destination
    tower_of_hanoi(
        n - 1,
        auxiliary,
        source,
        destination
    )

# Main program
def main():

    print("=" * 50)
    print("       TOWER OF HANOI")
    print("=" * 50)

    while True:

        try:

            disks = int(
                input("Enter the number of disks: ")
            )

            if disks <= 0:

                print("Enter a positive number.")
                continue

            break

        except ValueError:

            print("Please enter a valid whole number.")

    print("\nTower of Hanoi Solution")

    print("Source Rod: A")
    print("Auxiliary Rod: B")
    print("Destination Rod: C")

    print("\nMOVEMENT STEPS")

    tower_of_hanoi(
        disks,
        "A",
        "B",
        "C"
    )

    total_moves = (2 ** disks) - 1

    print("\nTotal number of moves:", total_moves)

    print("\nPuzzle completed successfully!")

if __name__ == "__main__":
    main()