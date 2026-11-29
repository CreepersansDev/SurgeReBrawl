from Heart.Logic.LogicCommandManager import LogicCommandManager

from Heart.Packets.PiranhaMessage import PiranhaMessage
from Heart.Messaging import Messaging
from Heart.Utils.Player import Player

class EndClientTurnMessage(PiranhaMessage):
    def __init__(self, messageData):
        super().__init__(messageData)
        self.messageVersion = 0

    def encode(self, fields):
        pass

    def decode(self):
        fields = {}
        self.readBoolean()
        fields["Tick"] = self.readVInt()
        fields["Checksum"] = self.readVInt()
        fields["CommandsCount"] = self.readVInt()
        super().decode(fields)
        fields["Commands"] = []
        for i in range(fields["CommandsCount"]):
            fields["Commands"].append({"ID": self.readVInt()})
            if LogicCommandManager.commandExist(fields["Commands"][i]["ID"]):
                command = LogicCommandManager.createCommand(fields["Commands"][i]["ID"])
                print("Command", LogicCommandManager.getCommandsName(fields["Commands"][i]["ID"]))
                if command is not None:
                    fields["Commands"][i]["Fields"] = command.decode(self)
                    fields["Commands"][i]["Instance"] = command
            
        return fields

    def execute(message, calling_instance, fields):
        fields["Socket"] = calling_instance.client
        print("команда вроде: ",fields["Commands"])
        for command in fields["Commands"]:
            if "Instance" not in command.keys():
                return

            if hasattr(command["Instance"], 'execute'):
                command["Instance"].execute(calling_instance, command["Fields"])
            #if command["ID"] == 519:
                #fields["Command"] = {"ID": 228}
                #Messaging.sendMessage(24111, fields,Player)
                #pass
            print("Я ТУТТ       АВВВАААААААААААААААААААААААААААААААААААААА",command["ID"])
            #Messaging.sendMessage(20161, fields, calling_instance.player)
                
    def getMessageType(self):
        return 14102

    def getMessageVersion(self):
        return self.messageVersion