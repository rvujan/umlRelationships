class Room:
    pass

class House:
    def __init__(self):
        self.room = Room()

h = House()
print("House has a room.")


#A house owns a room, this is what shows their Composition relationship.
