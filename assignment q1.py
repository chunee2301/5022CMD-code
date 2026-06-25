import time

# Medicine class
class Medicine:
    def __init__(self, product_id, name, category, quantity, price):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.price = price

    def __str__(self):
        return f"ID: {self.product_id}, Name: {self.name}, Category: {self.category}, Quantity: {self.quantity}, Price: RM{self.price}"

# Hash table class
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    # Hash function
    def hash_function(self, key):
        return key % self.size

    # Insert function
    def insert(self, medicine):
        index = self.hash_function(medicine.product_id)

        while self.table[index] is not None:
            index = (index + 1) % self.size

        self.table[index] = medicine

    # Search function
    def search(self, product_id):
        index = self.hash_function(product_id)
        start_index = index

        while self.table[index] is not None:

            if self.table[index].product_id == product_id:
                return self.table[index]

            index = (index + 1) % self.size

            if index == start_index:
                break

        return None

    # Display function
    def display(self):
        print("\n========== Pharmacy Inventory ==========")

        for i in range(self.size):

            if self.table[i] is not None:
                print(f"Index {i}: {self.table[i]}")
            else:
                print(f"Index {i}: Empty")

# Array search
def array_search(array, product_id):

    for medicine in array:

        if medicine.product_id == product_id:
            return medicine

    return None

# Performance test
def performance_test(hash_table, medicine_array):

    print("\n========== Performance Comparison ==========")

    search_key = 122

    start_hash = time.perf_counter_ns()
    hash_table.search(search_key)
    end_hash = time.perf_counter_ns()

    hash_time = end_hash - start_hash

    start_array = time.perf_counter_ns()
    array_search(medicine_array, search_key)
    end_array = time.perf_counter_ns()

    array_time = end_array - start_array

    print(f"\nSearching Existing Record ({search_key})")
    print(f"Hash Table Search Time: {hash_time} ns")
    print(f"Array Search Time: {array_time} ns")

    search_key = 999

    start_hash = time.perf_counter_ns()
    hash_table.search(search_key)
    end_hash = time.perf_counter_ns()

    hash_time = end_hash - start_hash

    start_array = time.perf_counter_ns()
    array_search(medicine_array, search_key)
    end_array = time.perf_counter_ns()

    array_time = end_array - start_array

    print(f"\nSearching Non-existing Record ({search_key})")
    print(f"Hash Table Search Time: {hash_time} ns")
    print(f"Array Search Time: {array_time} ns")

# Main program
def main():

    inventory = HashTable(10)

    medicine1 = Medicine(101, "Panadol", "Tablet", 50, 12.50)
    medicine2 = Medicine(102, "Cough Syrup", "Syrup", 30, 18.00)
    medicine3 = Medicine(112, "Vitamin C", "Supplement", 40, 25.00)
    medicine4 = Medicine(122, "Ibuprofen", "Tablet", 20, 15.00)

    inventory.insert(medicine1)
    inventory.insert(medicine2)
    inventory.insert(medicine3)
    inventory.insert(medicine4)

    medicine_array = [
        medicine1,
        medicine2,
        medicine3,
        medicine4
    ]

    while True:

        print("\n========== Pharmacy Inventory System ==========")
        print("1. Display Inventory")
        print("2. Insert Medicine")
        print("3. Search Medicine")
        print("4. Performance Comparison")
        print("5. Exit")

        choice = input("Enter your choice: ")

        # Display
        if choice == "1":
            inventory.display()

        # Insert
        elif choice == "2":

            try:
                product_id = int(input("Enter Product ID: "))
                name = input("Enter Medicine Name: ")
                category = input("Enter Category: ")
                quantity = int(input("Enter Quantity: "))
                price = float(input("Enter Price: RM"))

                new_medicine = Medicine(
                    product_id,
                    name,
                    category,
                    quantity,
                    price
                )

                inventory.insert(new_medicine)
                medicine_array.append(new_medicine)

                print("\nMedicine inserted successfully!")

            except ValueError:
                print("\nInvalid input.")

        # Search
        elif choice == "3":

            try:
                search_id = int(input("Enter Product ID to search: "))

                result = inventory.search(search_id)

                if result:
                    print("\nMedicine Found:")
                    print(result)
                else:
                    print("\nMedicine not found.")

            except ValueError:
                print("\nInvalid input.")

        # Performance
        elif choice == "4":
            performance_test(inventory, medicine_array)

        # Exit
        elif choice == "5":
            print("\nExiting system...")
            break

        else:
            print("\nInvalid choice.")

# Run program
main()
