 # https://github.com/ninju833/mtg.git

class Card:

    def __init__(self, name, type, cost, ability, color):

        self.name = name
        self.type = type
        self.cost = cost
        self.ability = ability
        self.color = color

    

class Creature(Card):
    
    def __init__(self, name, type, cost, power, toughness, ability, color, state):

        super().__init__(name, type, cost, ability, color)


        self.name = name
        self.type = type
        self.cost = cost
        self.power = power
        self.toughness = toughness
        self.ability = ability
        self.color = color
        self.state = state

#finish functions after card class is finished 12.14.2026
#######################################################################################################3
    # @property
    # def setState(self):

    #     return self._state

    # @setState.setter

    # def setState(self, value):

    #     self._state = value

    # @property

    # def attack(self):

    #     self._state = "attacking"

    # #unsure, may change later

    # @attack.setter

    # def attack(self):

    #     self._state = "attacking"

    #use setState to change state attribute to attacking if possible ^

    #12.11.2026


##########################################################################################################