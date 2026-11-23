class Inventory:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

inv = Inventory(["Pen", "Book", "Laptop"])
print("Total items:", len(inv))
print("First item:", inv[0])
print("Second item:", inv[1])