class CreateHashTable:
    #Hash Table with simple chaining
    #modified from the DSA1 ZyBooks example in Chapter 4.10
    def __init__(self, capacity=40):
        self.list = []
        for i in range(capacity):
            self.list.append([])

    #Inserts item to HashTable
    def insert(self, key, value):
        #
        bucket = hash(key) % len(self.list)
        bucket_list = self.list[bucket]

        for k_v in bucket_list:
            if k_v[0] == key:
                k_v[1] = value
                return True

        key_value = [key, value]
        bucket_list.append(key_value)
        return True

    #Search for items in HashTable
    def lookup(self, key):
        bucket = hash(key) % len(self.list)
        bucket_list = self.list[bucket]

        for pr in bucket_list:
            if key == pr[0]:
                return pr[1]
        #Returns 'None' if there is no pair match
        return None

    #Removes item from HashTable
    def delete(self, key):
        spot = hash(key) % len(self.list)
        dest = self.list[spot]
        #If key is found, then it is removed from HashTable
        if key in dest:
            dest.remove(key)

