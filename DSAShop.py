# DSA Assignment
# Name - Marakandage Chanuka Desitha Perera
# Curtin ID - 21206287
# Date - 22/10/2023
# Group Member - Janitha Sahan 21521184
# References - Lecture 3,4,6,7

# Define a class for a doubly linked list node

class DSALinkedList:
    class DSAListNode:			# Define a class for a node in the linked list
        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):			# Constructor to initialize the node with a value
        self.head = None

    def insertFirst(self, newValue):		 # Method to insert a new node at the beginning of the list
        newNd = self.DSAListNode(newValue)
        if self.isEmpty():
            self.head = newNd
        else:
            newNd.next = self.head
            self.head = newNd

    def insertLast(self, newValue):		# Method to insert a new node at the end of the list
        newNd = self.DSAListNode(newValue)	# Create a new node
        if self.isEmpty():			# If the list is empty, set the new node as the head
            self.head = newNd
        else:
            currNd = self.head			 # Traverse the list to find the last node and update its next pointer to the new node
            while currNd.next is not None:
                currNd = currNd.next
            currNd.next = newNd

    def isEmpty(self):
        return self.head is None

    def peekFirst(self):			# Method to get the value of the first node in the list
        if self.isEmpty():
            raise Exception("List is empty")
        return self.head.value

    def peekLast(self):				# Method to get the value of the last node in the list
        if self.isEmpty():
            raise Exception("List is empty")
        currNd = self.head
        while currNd.next is not None:
            currNd = currNd.next
        return currNd.value

    def removeFirst(self):			# Method to remove the first node from the list and return its value
        if self.isEmpty():
            raise Exception("List is empty")
        nodeValue = self.head.value
        self.head = self.head.next
        return nodeValue

    def removeLast(self):			# Method to remove the last node from the list and return its value
        if self.isEmpty():
            raise Exception("List is empty")
        elif self.head.next is None:
            nodeValue = self.head.value
            self.head = None
            return nodeValue
        else:
            prevNd = None
            currNd = self.head
            while currNd.next is not None:
                prevNd = currNd
                currNd = currNd.next
            prevNd.next = None
            nodeValue = currNd.value
            return nodeValue
# Define a class for hash table entries
class DSAHashEntry:
    def __init__(self, key=None, value=None):		# Constructor to initialize the hash entry with key, value, and state
        self.key = key
        self.value = value
        self.state = 'FREE'

class DSAHashTable:				# Define a class for a hash table
    def __init__(self, size=101):
        initial_entry = DSAHashEntry()
        self.hashArray = [initial_entry] * size
        self.numEntries = 0
        self.loadFactor = 0.0
        self.upperThreshold = 0.75
        self.lowerThreshold = 0.25
        self.valuesSet = set()
        self.duplicates = []

    def hash(self, key):				# Hash function to calculate the index for a given key
        return sum(ord(c) for c in key) % len(self.hashArray)

    def double_hash(self, key):
        return (5 - (sum(ord(c) for c in key) % 5))

    def put(self, key, value):			# Method to insert a key-value pair into the hash table
        if value in self.valuesSet:
            self.duplicates.append(value)
            return

        if self.loadFactor > self.upperThreshold:
            self.resize(self.next_prime(2 * len(self.hashArray)))

        hash_value = self.hash(key)
        step = self.double_hash(key)

        while self.hashArray[hash_value].state == 'USED':
            if self.hashArray[hash_value].key == key:
                self.hashArray[hash_value].value = value
                return
            hash_value = (hash_value + step) % len(self.hashArray)

        self.hashArray[hash_value] = DSAHashEntry(key, value)
        self.hashArray[hash_value].state = 'USED'
        self.numEntries += 1
        self.loadFactor = self.numEntries / len(self.hashArray)
        self.valuesSet.add(value)

    def find(self, key):			# Method to find the index of a key in the hash table
        hash_value = self.hash(key)
        step = self.double_hash(key)

        while self.hashArray[hash_value].state != 'FREE':
            if self.hashArray[hash_value].key == key:
                return hash_value
            hash_value = (hash_value + step) % len(self.hashArray)
        return None

    def resize(self, new_size):			# Method to resize the hash table to a new size
        old_array = self.hashArray
        new_hash_array = [DSAHashEntry() for _ in range(new_size)]
        self.numEntries = 0
        self.valuesSet.clear()

        for i in range(len(old_array)):
            entry = old_array[i]
            if entry.state == 'USED':
                self.put(entry.key, entry.value)

        self.hashArray = new_hash_array

    def next_prime(self, num):		 # Method to find the next prime number greater than or equal to the specified number
        def is_prime(n):
            if n <= 1:
                return False
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    return False
            return True

        prime = num
        while not is_prime(prime):
            prime += 1
        return prime
# Define a class for a node in the shop network
class ShopNode:
    def __init__(self, shop_name, category, location, rating, shop_number):
        self.shop_name = shop_name
        self.category = category
        self.location = location
        self.rating = rating
        self.shop_number = shop_number
        self.prev = None
        self.next = None
        self.edges = []

    def getShopName(self):		# Method to get the shop name
        return self.shop_name

    def addEdge(self, shop_number):	# Method to add an edge to another shop node in the adjacency list
        if shop_number not in [shop.shop_number for shop in self.edges]:
            adjacent_shop = graph.getShopNodeByNumber(shop_number)
            if adjacent_shop:
                self.edges.append(adjacent_shop)
                adjacent_shop.edges.append(self)
 # Method to check if an edge exists to a specific shop node
    def hasEdge(self, shop):
        return shop in self.edges
# Method to remove an edge to another shop node in the adjacency list
    def removeEdge(self, shop_number):
        adjacent_shop = graph.getShopNodeByNumber(shop_number)
        if adjacent_shop in self.edges:
            self.edges.remove(adjacent_shop)
            adjacent_shop.edges.remove(self)

    def getAdjacentShops(self):
        return self.edges

    def updateShopInfo(self, shop_name=None, category=None, location=None, rating=None):
        if shop_name:
            self.shop_name = shop_name
        if category:
            self.category = category
        if location:
            self.location = location
        if rating is not None:
            if 1 <= rating <= 5:
                self.rating = rating
            else:
                raise ValueError("Rating must be between 1 and 5.")
# Define a class for a node containing shop information in a linked list
class ShopInfoNode:
    def __init__(self, shop_number, shop_name, category, location, rating):
        self.shop_number = shop_number
        self.shop_name = shop_name
        self.category = category
        self.location = location
        self.rating = rating
        self.next = None
# Define a class for a queue data structure
class DSAQueue:
    class DSAQueueNode:		 # Define a class for a node in the queue
        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, value):
        new_node = self.DSAQueueNode(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def dequeue(self):
        if not self.head:
            raise Exception("Queue is empty")
        value = self.head.value
        self.head = self.head.next
        return value

    def is_empty(self):
        return self.head is None
# Define a class for a stack data structure
class DSAStack:
    class DSAStackNode:
        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = self.DSAStackNode(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if not self.top:
            raise Exception("Stack is empty")
        value = self.top.value
        self.top = self.top.next
        return value

    def is_empty(self):
        return self.top is None
# Define a class for managing shops and their relationships
class DSAShop:
    def __init__(self):
        self.head = None
        self.tail = None
        self.hash_table = {}

    def getShopNodeByNumber(self, shop_number):
        current = self.head
        while current:
            if current.shop_number == shop_number:
                return current
            current = current.next
        return None

    def addShopNode(self, shop_name, category, location, rating, shop_number):
        new_shop_node = ShopNode(shop_name, category, location, rating, shop_number)
        if not self.head:
            self.head = new_shop_node
            self.tail = new_shop_node
        else:
            new_shop_node.prev = self.tail
            self.tail.next = new_shop_node
            self.tail = new_shop_node
            current = self.head
            while current:
                new_shop_node.addEdge(current.shop_number)
                current.addEdge(new_shop_node)
                current = current.next
        if category not in self.hash_table:
            self.hash_table[category] = ShopInfoNode(shop_number, shop_name, category, location, rating)
        else:
            current = self.hash_table[category]
            while current.next:
                current = current.next
            current.next = ShopInfoNode(shop_number, shop_name, category, location, rating)
        return new_shop_node

    def removeShopNode(self, shop_node):
        if shop_node.prev:
            shop_node.prev.next = shop_node.next
        else:
            self.head = shop_node.next
        if shop_node.next:
            shop_node.next.prev = shop_node.prev
        else:
            self.tail = shop_node.prev
        for shop in shop_node.getAdjacentShops():
            shop.removeEdge(shop_node)
        del shop_node

    def updateShopInfo(self, shop_node, shop_name=None, category=None, location=None, rating=None):
        shop_node.updateShopInfo(shop_name, category, location, rating)

    def displayShops(self):
        current = self.head
        while current:
            print(f"Shop Name: {current.shop_name}, Category: {current.category}, Location: {current.location}, Rating: {current.rating}")
            current = current.next

    def displayShopsByCategory(self, category):
        if category in self.hash_table:
            current = self.hash_table[category]
            while current:
                print(f"Shop Number: {current.shop_number}, Shop Name: {current.shop_name}, Location: {current.location}, Rating: {current.rating}")
                current = current.next
        else:
            print("No shops in the specified category.")

    def categoryExists(self, category):
        return category in self.hash_table
# Finding Path for DFS
    def findPathDFS(self, source_number, destination_number):
        source_shop = self.getShopNodeByNumber(source_number)
        destination_shop = self.getShopNodeByNumber(destination_number)
        if source_shop and destination_shop:
            visited = set()
            path = []
            stack = DSAStack()
            stack.push(source_shop)
            while not stack.is_empty():
                current_shop = stack.pop()
                if current_shop.shop_number not in visited:
                    visited.add(current_shop.shop_number)
                    path.append(current_shop)
                    if current_shop == destination_shop:
                        return path
                    adjacent_shops = [shop for shop in current_shop.getAdjacentShops() if shop.shop_number not in visited]
                    for shop in reversed(adjacent_shops):
                        stack.push(shop)
            raise ValueError("No path found between the specified shops.")
        else:
            raise ValueError("Invalid shop numbers provided.")
# Finding path for BFS
    def findPathBFS(self, source_number, destination_number):
        source_shop = self.getShopNodeByNumber(source_number)
        destination_shop = self.getShopNodeByNumber(destination_number)
        if source_shop and destination_shop:
            visited = set()
            queue = DSAQueue()
            queue.enqueue([source_shop])
            while not queue.is_empty():
                current_path = queue.dequeue()
                current_shop = current_path[-1]
                if current_shop.shop_number not in visited:
                    visited.add(current_shop.shop_number)
                    path = list(current_path)
                    path.append(current_shop)
                    if current_shop == destination_shop:
                        return path
                    adjacent_shops = [shop for shop in current_shop.getAdjacentShops() if shop.shop_number not in visited]
                    for shop in adjacent_shops:
                        new_path = list(path)
                        new_path.append(shop)
                        queue.enqueue(new_path)
            raise ValueError("No path found between the specified shops.")
        else:
            raise ValueError("Invalid shop numbers provided.")
# Interactive menu
def interactive_menu(graph):
    while True:
        print("""\nInteractive Menu:
1. Add Shop
2. Delete Shop
3. Update Shop Information
4. Add a connection between shops
5. Remove connection between shops
6. Display Shops
7. Find Path (DFS)
8. Find Path (BFS)
9. Display Shops by Category
10. Exit""")
        choice = input("Enter your choice: ")
        try:
            if choice == "1":
                shop_number = int(input("Enter shop number: "))
                shop_name = input("Enter shop name: ")
                category = input("Enter category: ")
                location = input("Enter location: ")
                rating = float(input("Enter rating (1-5): "))
                if 1 <= rating <= 5:
                    graph.addShopNode(shop_name, category, location, rating, shop_number)
                    print("Shop added!")
                else:
                    print("Error: Rating must be between 1 and 5.")
            elif choice == "2":
                shop_number = int(input("Enter shop number to delete: "))
                shop_node = graph.getShopNodeByNumber(shop_number)
                if shop_node:
                    graph.removeShopNode(shop_node)
                    print(f"Shop {shop_number} removed!")
                else:
                    print("Shop not found!")
            elif choice == "3":
                shop_number = int(input("Enter shop number to update: "))
                shop_node = graph.getShopNodeByNumber(shop_number)
                if shop_node:
                    new_shop_name = input("Enter new shop name (press enter to skip): ")
                    category = input("Enter new category (press enter to skip): ")
                    location = input("Enter new location (press enter to skip): ")
                    rating = input("Enter new rating (press enter to skip): ")
                    graph.updateShopInfo(
                        shop_node,
                        new_shop_name if new_shop_name else None,
                        category if category else None,
                        location if location else None,
                        float(rating) if rating else None
                    )
                    print(f"Shop {shop_number} information updated!")
                else:
                    print("Shop not found!")
            elif choice == "4":
                shop_number1 = int(input("Enter first shop number: "))
                shop_number2 = int(input("Enter second shop number: "))
                shop1 = graph.getShopNodeByNumber(shop_number1)
                shop2 = graph.getShopNodeByNumber(shop_number2)
                if shop1 and shop2:
                    shop1.addEdge(shop_number2)
                    print(f"Connection added between {shop_number1} and {shop_number2}!")
                else:
                    print("One or both shops not found!")
            elif choice == "5":
                shop_number1 = int(input("Enter first shop number: "))
                shop_number2 = int(input("Enter second shop number: "))
                shop1 = graph.getShopNodeByNumber(shop_number1)
                shop2 = graph.getShopNodeByNumber(shop_number2)
                if shop1 and shop2:
                    shop1.removeEdge(shop_number2)
                    print(f"Connection removed between {shop_number1} and {shop_number2}!")
                else:
                    print("One or both shops not found!")
            elif choice == "6":
                graph.displayShops()
            elif choice == "7":
                source_number = int(input("Enter source shop number: "))
                destination_number = int(input("Enter destination shop number: "))
                try:
                    path = graph.findPathDFS(source_number, destination_number)
                    print("DFS Path:")
                    for shop in path:
                        print(f"Shop Name: {shop.shop_name}, Shop Number: {shop.shop_number}")
                except ValueError as e:
                    print(f"Error: {e}")
            elif choice == "8":
                source_number = int(input("Enter source shop number: "))
                destination_number = int(input("Enter destination shop number: "))
                try:
                    path = graph.findPathBFS(source_number, destination_number)
                    print("BFS Path:")
                    for shop in path:
                        print(f"Shop Name: {shop.shop_name}, Shop Number: {shop.shop_number}")
                except ValueError as e:
                    print(f"Error: {e}")
            elif choice == "9":
                category = input("Enter category to display shops: ")
                if graph.categoryExists(category):
                    graph.displayShopsByCategory(category)
                else:
                    print("Invalid category or no shops in the specified category.")
            elif choice == "10":
                print("Exiting...")
                break
            else:
                print("Invalid choice! Please try again.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    graph = DSAShop()
    interactive_menu(graph)

