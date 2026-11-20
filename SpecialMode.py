from Heart.Messaging import Messaging
from Heart.Utils.Player import Player

def sendTest(calling_instance):
    fields = {}
    fields["Socket"] = calling_instance.client
    Messaging.sendMessage(20161, fields, Player)
