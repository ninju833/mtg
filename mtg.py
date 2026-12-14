# save creature class for after general card class is established, make subclass
# 
# 
# 
# 
# 
# 
# 
# 
#  class Creature:
#     def __init__(self, name, type, cost, power, toughness, ability, color, state):

#         self.name = name
#         self.type = type
#         self.cost = cost
#         self.power = power
#         self.toughness = toughness
#         self.ability = ability
#         self.color = color
#         self.state = state

#     @property
#     def setState(self):

#         return self._state

#     @setState.setter

#     def setState(self, tapped, sick, attacking, blocking, stacked):

#         self._state = {
#             "tapped": tapped,
#             "sick": sick,
#             "attacking": attacking,
#             "blocking": blocking,
#             "stacked": stacked
#         }

#     @property

#     def attack(self):

#         self._state = "attacking"

#     #unsure, may change later

#     @attack.setter

#     def attack(self):

#         self.state = "attacking"

    #use setState to change state attribute to attacking if possible ^

    #commit test

    


