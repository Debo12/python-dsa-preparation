class HashMap:
    def __init__(self, size=7):
        self.data = [None]*size

    def __hash__(self, key):
        hash_val = 0
        for letter in key:
            hash_val = (hash_val+ord(letter)*23) % len(self.data)
        return hash_val

    def print(self):
        for key, val in enumerate(self.data):
            print(f"{key} : {val}")

    def set_item(self, key, val):
        hashed_key = self.__hash__(key=key)
        if self.data[hashed_key] is None:
            self.data[hashed_key] = []

        for i in range(len(self.data[hashed_key])):
            if self.data[hashed_key][i][0] == key:
                self.data[hashed_key][i][1] = val
                return
        self.data[hashed_key].append([key, val])

    def get_item(self, key):
        hashed_key = self.__hash__(key=key)
        if self.data[hashed_key]:
            for i in range(len(self.data[hashed_key])):
                if self.data[hashed_key][i][0] == key:
                    return self.data[hashed_key][i][1]
        return

    def keys(self):
        all_keys = []
        for i in range(len(self.data)):
            if self.data[i] is not None:
                for j in range(len(self.data[i])):
                    all_keys.append(self.data[i][j][0])
        return all_keys




hashmap = HashMap(8)

hashmap.set_item("bolts", 1400)
hashmap.set_item("washers", 50)
hashmap.set_item("lumber", 70)

print(hashmap.get_item("lumber"))

print(hashmap.keys())

hashmap.print()