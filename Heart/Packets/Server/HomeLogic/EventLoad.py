import random

from Heart.Logic.LogicCommandManager import LogicCommandManager
from Heart.Packets.PiranhaMessage import PiranhaMessage
from JsonHandler.JsonHandler import JsonLoadData

class EventLoad(PiranhaMessage):
    def _write_map_pool(self, maps1, maps2, modifiers):
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeVInt(-1)
        self.writeBoolean(False)
        self.writeBoolean(False)
        
        for m_list in (maps1, maps2):
            self.writeVInt(len(m_list))
            for map_id in m_list:
                self.writeDataReference(15, map_id)

        self.writeVInt(len(modifiers))
        for mod in modifiers:
            self.writeVInt(mod)


    def encode(self):
        events = JsonLoadData.EventsData
        # Это тоже починить
        self.writeVInt(36) # event slot id
        for i in range(36):
            self.writeVInt(i+1)

        self.writeVInt(len(events)) #Event Count    
        

        for i in events:    
        
            self.writeVInt(-1)
            self.writeVInt(i["IDEvent"])
            self.writeVInt(1) # idk
            self.writeVInt(0) #TimeType
            self.writeVInt(i["TimeLeft"]) # time left
            self.writeVInt(i["TokensCount"]) 
            GODZILLAMaps = [737, 729, 730] 
            self.writeDataReference(15, i["MapId"]) # map id
            self.writeVInt(3)
            self.writeVInt(2) # type
            self.writeString("")
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeVInt(len(i["modficator"])) #Modficator
            print(len(i["modficator"]))
            for modficator in i["modficator"]:
                print(modficator)
                self.writeVInt(modficator)
            self.writeVInt(0)
            self.writeVInt(0)              
            if i["IDEvent"] == 13: # MapMaker map structure array
                self.writeBoolean(True)
                self.writeVInt(0)
                self.writeVInt(0)
                self.writeString("")
                self.writeVInt(0)        
                self.writeLong(0, 1) 
                self.writeDataReference(0, 0)
                self.writeString("")
                self.writeVInt(0)
                self.writeVInt(1)
                self.writeVInt(0)
                self.writeVInt(2)
                self.writeVInt(0)
                self.writeVInt(0)
            else:
                self.writeBoolean(False)
                
        
        
            self.writeVInt(0)
        
            if i["IDEvent"] == 14:#ranked array
                self.writeBoolean(True)
                self.writeVInt(24)
                self.writeString("BSCR-55 Brawl")
                self.writeVInt(1)
                self.writeVInt(1)
                self.writeVInt(1)
                self.writeBoolean(True)
                self.writeVInt(1)
                self.writeVInt(1)
                self.writeBoolean(True)
                self.writeVInt(0)
                self.writeVInt(0)
                self.writeDataReference(0,0)
                self.writeVInt(0)
                        
                self.writeVInt(1)
                self.writeVInt(0)
                self.writeVInt(0)
                        
                self.writeVInt(1)
                self.writeVInt(0)
                self.writeVInt(0)
                        

                EventLoad._write_map_pool(self,
                    i["rankedmaps"], 
                    i["rankedmaps2"], 
                    i["rankedmodifier"]
                )
                self.writeVInt(5) #idk? 
            elif i["IDEvent"] == 35:
                self.writeBoolean(False) # Power League array entr  
   
                EventLoad._write_map_pool(self,
                    i["ClubPiggyMaps"], 
                    i["ClubPiggyMaps2"], 
                    i["ClubPiggyModifier"]
                )
                self.writeVInt(2)
            else:
                self.writeBoolean(False)
        
                self.writeVInt(0)
                self.writeVInt(0)
                self.writeBoolean(True) #String
                self.writeString(i["Text"])
                self.writeVInt(0)
                self.writeBoolean(False) #String
                """
                self.writeString("/idk_collab_sb.sc")
                self.writeVInt(0)
                """
        
                self.writeBoolean(False) #String
                """
                self.writeString("/idk_collab_sb.sc")
                self.writeVInt(0)
                """
        
                self.writeVInt(-1)
                print(i["eventON"])
                self.writeBoolean(i["eventON"]) #врубить штука для эвента
                if i["eventON"] == True:
                    self.writeStringReference("a354a1b7f0242152ceab560a696c6e61c76c2874")
                    self.writeStringReference("/690fcb08-841f-429c-b748-ee39b1063976_collab_godzilla.sc")
                self.writeBoolean(i["eventON"]) #крутой эвент врубится
                if i["eventON"] == True:
                    self.writeVInt(7)
                    self.writeVInt(7)
                    self.writeVInt(7)
                    self.writeVInt(7)
                    self.writeVInt(7)
                    self.writeVInt(7)
                    self.writeVInt(7)
            
                self.writeVInt(-1)
                self.writeVInt(1) 
        
                self.writeVInt(1)
                self.writeDataReference(0, 0)
        
                self.writeVInt(1) #
                self.writeVInt(0)
        
                self.writeVInt(0)
            if i["IDEvent"] == 35:
                self.writeBoolean(True) 
                self.writeVInt(2)
                self.writeVInt(7)
                        
                self.writeVInt(len(i["ClubPiggyRewards"])) #Count
                for reward in i["ClubPiggyRewards"]:
                    self.writeVInt(reward)

            else:
                self.writeBoolean(False)
            self.writeBoolean(True) 
            self.writeVInt(1) 
            self.writeVInt(1) #Count?
            self.writeVInt(1)
            self.writeBoolean(False)
            self.writeVInt(1) #Count 1
            self.writeVInt(1) #Count 2
            self.writeBoolean(True)
            self.writeVInt(1)
            self.writeVInt(1)
            self.writeDataReference(0,0)
            self.writeVInt(1)
            self.writeVInt(1)

        

        

