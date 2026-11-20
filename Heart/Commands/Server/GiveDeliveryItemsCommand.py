import json

from DB.DatabaseHandler import DatabaseHandler
from Heart.Commands.LogicServerCommand import LogicServerCommand


class GiveDeliveryItemsCommand(LogicServerCommand):
    def __init__(self, commandData):
        super().__init__(commandData)

    #табличка предметов
    """
    типы сундуков:
    9 - 
    10 - мелкий ящик
    11 - мегаящик
    12 - средний ящик
    13 - омегаящик 
    100 - сразу выдаёт

    Предметы: 
    1 - боец
    2 - удвоители опыта
    3 - крашит наверно надо в DF прописать
    4 - либо мутация либо гаджет либо гипер 23,0 - вместо нуля что угодно из metatype в cards
    5 - крашит наверно надо в DF прописать
    8 - гемасик
    9 - гем либо скин 29,0 - вместо 0 что угодно из skins.csv
    10 -
    11 - либо иконка,спрей и ещё такая чепуха 28,0 и тд
    12 - старпоинт
    22 - кредит 
    23 - хромокредит
    """


    def encode(self, fields):
        db_instance = DatabaseHandler()
        player_data = json.loads(db_instance.getPlayerEntry(fields["PlayerID"])[2])
        self.writeVInt(4)
        boxes = player_data['delivery_items']['Boxes']
        self.writeVInt(len(boxes)) # сундучела 
        for i in boxes:
            self.writeVInt(i['Type']) #тип сундука
            reward = i['Items']
            self.writeVInt(len(reward))
            for rewards in reward:
                self.writeVInt(rewards['Amount'])
                if rewards['DataRef'][0] == 16:
                    self.writeDataReference(rewards['DataRef'][0], rewards['DataRef'][1]) # ScId 16
                else:
                    self.writeDataReference(0, 0)
                self.writeVInt(rewards['RewardID']) # Reward I
                if rewards['DataRef'][0] == 29:
                    self.writeDataReference(rewards['DataRef'][0], rewards['DataRef'][1]) # ScId 2
                else:
                    self.writeDataReference(0, 0)
                if rewards['DataRef'][0] == 52 or rewards['DataRef'][0] == 28:
                    self.writeDataReference(rewards['DataRef'][0], rewards['DataRef'][1]) # ScId 52 or 2
                else:
                    self.writeDataReference(0, 0)
                if rewards['DataRef'][0] == 23:
                    self.writeDataReference(rewards['DataRef'][0], rewards['DataRef'][1]) # ScId 2
                else:
                    self.writeDataReference(0, 0)

                
                self.writeVInt(0)
                self.writeVInt(0)
                self.writeVInt(0)
                self.writeVInt(0)
        self.writeBoolean(False) #гарантийка
        if True:
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeVInt(1)
            self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        LogicServerCommand.encode(self, fields)
        return self.messagePayload

    def decode(self, calling_instance):
        fields = {}
        

    def getCommandType(self):
        return 203