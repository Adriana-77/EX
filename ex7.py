class PhoneBook:

    def __init__(self):
        self.size = 10
        self.count = 0
        self.table = [[] for i in range(self.size)]

    def hash_function(self, key):

        total = 0

        for char in key:
            total += ord(char)

        return total % self.size

    def add(self, name, phone):

        index = self.hash_function(name)

        for item in self.table[index]:

            if item[0] == name:
                item[1] = phone
                return

        self.table[index].append([name, phone])
        self.count += 1

    def get(self, name):

        index = self.hash_function(name)

        for item in self.table[index]:

            if item[0] == name:
                return item[1]

        return None

    def remove(self, name):

        index = self.hash_function(name)

        for item in self.table[index]:

            if item[0] == name:
                self.table[index].remove(item)
                self.count -= 1
                return True

        return False

    def contains(self, name):
        return self.get(name) is not None

    def length(self):
        return self.count


phonebook = PhoneBook()

phonebook.add("Іван", "0671234567")
phonebook.add("Марія", "0997654321")

print(phonebook.get("Іван"))
print(phonebook.contains("Марія"))
print(phonebook.length())