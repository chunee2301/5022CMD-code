import time

# Transaction class
class Transaction:
    def __init__(self, transaction_id, customer_name, product_name, amount, transaction_date):
        self.transaction_id = transaction_id
        self.customer_name = customer_name
        self.product_name = product_name
        self.amount = amount
        self.transaction_date = transaction_date

    def __str__(self):
        return f"ID: {self.transaction_id}, Customer: {self.customer_name}, Product: {self.product_name}, Amount: RM{self.amount}, Date: {self.transaction_date}"

# Merge sort
def merge_sort(transactions):

    # Divide
    if len(transactions) > 1:

        mid = len(transactions) // 2

        left_half = transactions[:mid]
        right_half = transactions[mid:]

        # Conquer
        merge_sort(left_half)
        merge_sort(right_half)

        i = 0
        j = 0
        k = 0

        # Combine
        while i < len(left_half) and j < len(right_half):

            if left_half[i].transaction_id < right_half[j].transaction_id:
                transactions[k] = left_half[i]
                i += 1
            else:
                transactions[k] = right_half[j]
                j += 1

            k += 1

        while i < len(left_half):
            transactions[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            transactions[k] = right_half[j]
            j += 1
            k += 1

# Binary search
def binary_search(transactions, target, low, high):

    if low <= high:

        mid = (low + high) // 2

        if transactions[mid].transaction_id == target:
            return transactions[mid]

        elif transactions[mid].transaction_id > target:
            return binary_search(transactions, target, low, mid - 1)

        else:
            return binary_search(transactions, target, mid + 1, high)

    return None

# Linear search
def linear_search(transactions, target):

    for transaction in transactions:

        if transaction.transaction_id == target:
            return transaction

    return None

# Display transactions
def display_transactions(transactions):

    print("\n========== Transaction Records ==========")

    for transaction in transactions:
        print(transaction)

# Performance comparison
def performance_test(transactions):

    print("\n========== Performance Comparison ==========")

    target = 1005

    # Merge sort timing
    start_sort = time.perf_counter_ns()
    merge_sort(transactions)
    end_sort = time.perf_counter_ns()

    merge_time = end_sort - start_sort

    # Binary search timing
    start_binary = time.perf_counter_ns()
    binary_search(transactions, target, 0, len(transactions) - 1)
    end_binary = time.perf_counter_ns()

    binary_time = end_binary - start_binary

    # Linear search timing
    start_linear = time.perf_counter_ns()
    linear_search(transactions, target)
    end_linear = time.perf_counter_ns()

    linear_time = end_linear - start_linear

    print(f"Merge Sort Time: {merge_time} ns")
    print(f"Binary Search Time: {binary_time} ns")
    print(f"Linear Search Time: {linear_time} ns")

    return merge_time, binary_time, linear_time

#Time complexity table
def complexity_table(merge_time, binary_time, linear_time):
    print("\n========== Complexity + Performance Analysis ==========")
    print(f"{'Algorithm':<20}{'Complexity':<15}{'Time (ns)'}")
    print("-" * 50)

    print(f"{'Merge Sort':<20}{'O(n log n)':<15}{merge_time}")
    print(f"{'Binary Search':<20}{'O(log n)':<15}{binary_time}")
    print(f"{'Linear Search':<20}{'O(n)':<15}{linear_time}")

# Main program
def main():

    transactions = [

        Transaction(1008, "Ali", "Keyboard", 120.50, "2026-01-10"),
        Transaction(1002, "Siti", "Mouse", 45.00, "2026-01-11"),
        Transaction(1010, "John", "Monitor", 899.99, "2026-01-12"),
        Transaction(1005, "Aisyah", "Laptop", 3500.00, "2026-01-13"),
        Transaction(1001, "Daniel", "Headphones", 199.90, "2026-01-14"),
        Transaction(1007, "Farah", "USB Drive", 35.50, "2026-01-15"),
        Transaction(1004, "Kumar", "Printer", 499.00, "2026-01-16"),
        Transaction(1009, "Sarah", "Tablet", 1200.00, "2026-01-17"),
        Transaction(1003, "Jason", "Camera", 2100.00, "2026-01-18"),
        Transaction(1006, "Nur", "Phone", 2800.00, "2026-01-19")
    ]

    while True:

        print("\n========== Transaction Management System ==========")
        print("1. Display Transactions")
        print("2. Sort Transactions using Merge Sort")
        print("3. Search using Binary Search")
        print("4. Search using Linear Search")
        print("5. Performance Comparison")
        print("6. Exit")

        choice = input("Enter your choice: ")

        # Display
        if choice == "1":
            display_transactions(transactions)

        # Merge sort
        elif choice == "2":

            print("\nBefore Sorting:")
            display_transactions(transactions)

            merge_sort(transactions)

            print("\nAfter Sorting:")
            display_transactions(transactions)

        # Binary search
        elif choice == "3":

            target = int(input("Enter Transaction ID to search: "))

            merge_sort(transactions)

            result = binary_search(
                transactions,
                target,
                0,
                len(transactions) - 1
            )

            if result:
                print("\nTransaction Found:")
                print(result)
            else:
                print("\nTransaction not found.")

        # Linear search
        elif choice == "4":

            target = int(input("Enter Transaction ID to search: "))

            result = linear_search(transactions, target)

            if result:
                print("\nTransaction Found:")
                print(result)
            else:
                print("\nTransaction not found.")

        # Performance
        elif choice == "5":
            merge_time, binary_time, linear_time = performance_test(transactions)
            complexity_table(merge_time, binary_time, linear_time)

        # Exit
        elif choice == "6":
            print("\nExiting system...")
            break

        else:
            print("\nInvalid choice.")

# Run program
main()
