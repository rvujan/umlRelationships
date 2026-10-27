class Player:
    pass

class Team:
    def __init__(self, player):
        self.player = player

p = Player()
t = Team(p)
print("Team has a player.")

#The team receives an existing player, the player can exist even without the team, showing a weak relationship.
