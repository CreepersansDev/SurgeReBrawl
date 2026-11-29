import json
import math
import random
from Heart.Packets.Server.HomeLogic.ShopLoad import ShopInfo
from JsonHandler.JsonHandler import JsonLoadData
from DB.DatabaseHandler import DatabaseHandler
from Heart.Record.ByteStreamHelper import ByteStreamHelper
from Heart.Packets.PiranhaMessage import PiranhaMessage
from Heart.Packets.Server.HomeLogic.EventLoad import EventLoad

class OwnHomeDataMessage(PiranhaMessage):
    def __init__(self, messageData):
        super().__init__(messageData)
        self.messageVersion = 0

    def encode(self, fields, player):
        JsonLoadData.Preload()
        
        self.writeVInt(1688816070)
        self.writeVInt(1191532375)
        self.writeVInt(2023189)
        self.writeVInt(73530)

        self.writeVInt(player.Trophies)
        self.writeVInt(player.HighestTrophies)
        self.writeVInt(player.HighestTrophies) 
        self.writeVInt(player.TrophyRoadTier)
        self.writeVInt(player.Experience)
        self.writeDataReference(28, player.Thumbnail)
        self.writeDataReference(43, player.Namecolor)

        self.writeVInt(843)
        for x in range(843):
            self.writeVInt(x)

        
        self.writeVInt(len(player.SelectedSkins))
        for x in player.SelectedSkins:
            #print(player.SelectedSkins[x]['skinID'])
            self.writeDataReference(29, player.SelectedSkins[x]['skinID'])

        self.writeVInt(0) # Randomizer Skin Selected

        

        self.writeVInt(0) # Current Random Skin

        self.writeVInt(len(player.OwnedSkins))
        for x in player.OwnedSkins:
            self.writeDataReference(29, x)

        self.writeVInt(0) # Unlocked Skin Purchase Option

        self.writeVInt(0)  # New Item State

        self.writeVInt(0)
        self.writeVInt(player.HighestTrophies)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(115)
        self.writeVInt(4444) # Конец трофейной
        self.writeVInt(15)
        self.writeVInt(13)  #brawl pass season timer

        self.writeVInt(120)
        self.writeVInt(200)
        self.writeVInt(0)

        self.writeBoolean(True)
        self.writeVInt(2)
        self.writeVInt(2)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        
        ShopInfo.encode(self,player)

        self.writeVInt(40) # quest token
        self.writeVInt(1428) # time

        self.writeVInt(0)

        self.writeVInt(1)
        self.writeVInt(30)

        self.writeByte(1) # count brawlers selected
        for i in range(1):
            self.writeDataReference(16, player.SelectedBrawlers[1]) # selected brawler
        self.writeString(player.Region) # location
        self.writeString(player.ContentCreator) # supported creator

        self.writeVInt(39)# count
        
        #первое значение это кол-во, а второе айди
        self.writeVLong(312312,1)
        self.writeVLong(1, 2)  # Unknown
        self.writeVLong(player.TokensGained, 3)  # Tokens Gained
        player.TokensGained = 0
        self.writeVLong(player.TrophiesGained, 4)  # Trophies Gained
        self.writeVLong(555,5)
        player.TrophiesGained = 0
        self.writeVLong(player.IntValueEntry['DemoAccount'], 6)  # Demo Account
        self.writeVLong(0, 7)  # Invites Blocked
        self.writeVLong(0, 8)  # Star Points Gained
        self.writeVLong(1, 9)  # Show Star Points
        self.writeVLong(0, 10)  # Power Play Trophies Gained
        self.writeVLong(2311,11)
        self.writeVLong(1, 12)  # Unknown
        self.writeVLong(23333,13)
        self.writeVLong(player.CoinsGained, 14)  # Coins Gained
        player.CoinsGained = 0
        self.writeVLong(player.IntValueEntry['SocialAge'], 15)  # AgeScreen | 3 = underage (disable social media) | 1 = age popup
        self.writeVLong(1, 16)
        self.writeVLong(0, 17)  # Team Chat Muted
        self.writeVLong(player.IntValueEntry['EsportButton'], 18)  # Esport Button
        self.writeVLong(0, 19)  # Champion Ship Lives Buy Popup
        self.writeVLong(player.GemsGained, 20)  # Gems Gaine
        player.GemsGained = 0
        self.writeVLong(0, 21)  # Looking For Team State
        self.writeVLong(1, 22)
        self.writeVLong(0, 23)  # Club Trophies Gained
        self.writeVLong(1, 24)  # Have already watched club league stupid animation
        self.writeVLong(23,25)
        self.writeVLong(23,26)
        self.writeVLong(23,27)
        self.writeVLong(32447, 28)  # делит
        self.writeVLong(1,29)
        self.writeVLong(23,30) #крутые лягушки
        self.writeVLong(1,31)
        self.writeVLong(player.BlingGained, 32)  # Bling Gained
        player.BlingGained = 0
        self.writeVLong(25,33) # хромо кредиты
        self.writeVLong(1,34)
        self.writeVLong(1,35)
        self.writeVLong(1,36)
        self.writeVLong(player.IntValueEntry['WinStreak'], 37)  # WinStreak
        self.writeVLong(0, 38)
        self.writeVLong(1,39)
        
        self.writeVInt(1)
        for i in range(1):
            self.writeVInt(1)
            self.writeVInt(1)
            self.writeDataReference(0,0)

        self.writeVInt(1)
        for season in range(1): 
            self.writeVInt(player.battlepass-1) #bp
            self.writeVInt(99999999) #tokens
            self.writeBoolean(True)
            self.writeVInt(0)
            self.writeBoolean(False)
            self.writeBoolean(True)
            self.writeInt(0)
            self.writeInt(0)
            self.writeInt(0)
            self.writeInt(0)
            self.writeBoolean(True)
            self.writeInt(0)
            self.writeInt(0)
            self.writeInt(0)
            self.writeInt(0)
            self.writeBoolean(True)
            self.writeBoolean(True)
            self.writeInt(0)
            self.writeInt(0)
            self.writeInt(0)
            self.writeInt(0)

        self.writeVInt(1)
        for i in range(1):
            self.writeVInt(1)
            self.writeVInt(1)
        

        self.writeBoolean(True)
        self.writeVInt(0)
        for i in range(0):
            self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        for i in range(0):
            self.writeVInt(0)

        self.writeBoolean(True) # Vanity items
        self.writeVInt(len(player.OwnedThumbnails)+len(player.OwnedPins)+len(player.OwnedSprays))
        for x in player.OwnedThumbnails:
            self.writeVInt(28)
            self.writeVInt(x)
            self.writeVInt(0)
        for x in player.OwnedPins:
            self.writeVInt(52)
            self.writeVInt(x)
            self.writeVInt(0)
        for x in player.OwnedSprays:
            self.writeVInt(68)
            self.writeVInt(x)
            self.writeVInt(0)

        self.writeBoolean(True) # Power league season data
        self.writeVInt(3) # 0 - жди 1 новый сезон 
        self.writeVInt(2) # поинты
        self.writeVInt(19) # текущий ранг
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(90000) # максимально поинтов
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1) # повышение
        
        self.writeVInt(0) # sub_87333C

        self.writeInt(0)
        self.writeVInt(0)
        self.writeDataReference(16, player.ProfileBrawler)
        
        self.writeBoolean(False)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)

        self.writeVInt(0)

        EventLoad.encode(self)

        self.writeVInt(0)
       
        ByteStreamHelper.encodeIntList(self, [20, 35, 75, 140, 290, 480, 800, 1250, 1875, 2800]) #HeroUplevel in money
        ByteStreamHelper.encodeIntList(self, [30, 80, 170, 360]) # Gems? Coins Price
        ByteStreamHelper.encodeIntList(self, [300, 880, 2040, 4680]) # Shop Coins Amount

        self.writeVInt(1)  # через сколько будет разблокирован новый бравлер
        for i in range(1):
         self.writeDataReference(16, 81)
         self.writeInt(10000) #brawl pass season timer)  # Время в формате Unix timestamp
         self.writeInt(3500)
         self.writeInt(3400)
         self.writeBoolean(True)

        self.writeVInt(1)
        self.writeVInt(41000000+99) # theme
        self.writeVInt(1)

        self.writeVInt(1) #Custom Event
        
        self.writeVInt(3)
        self.writeVInt(3)
        self.writeVInt(3)
        self.writeVInt(3)
       
        self.writeBoolean(False) # a1[37] + 4 * v13++
        
        
        ShopSet = JsonLoadData.ShopSet
        self.writeVInt(len(ShopSet)) # Shop Offers
        for SS in ShopSet:
            self.writeBoolean(True)
            self.writeString(SS["SUBTITLE"]) #SUBTITLE
            self.writeVInt(0) #TID
        
            self.writeVInt(0)       
            self.writeDataReference(69, SS["offerID"]) #offer id

            self.writeVInt(0) #idk
        
            self.writeString(SS["Background"]) #Background
        
            self.writeBoolean(True) #boolean
            self.writeString(SS["TITLE"])  #TITLE
            self.writeVInt(0) #TID
        

        
            self.writeVInt(1) #count?
            self.writeVInt(1)
            self.writeVInt(2)
        
            self.writeString("")

            self.writeDataReference(SS["ExtraID"][0],SS["ExtraID"][1])
        
        self.writeVInt(0) #a1[43] + 4 * v15++
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeString("idk lol")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeString("idk2")
        self.writeVInt(0)
        """
        
        ByteStreamHelper.encodeIntList(self, [1, 2])        
        ByteStreamHelper.encodeIntList(self, [1, -64])        
        ByteStreamHelper.encodeIntList(self, [1, 4])
        ByteStreamHelper.encodeIntList(self, [0, 29, 79, 169, 349, 699])
        ByteStreamHelper.encodeIntList(self, [0, 160, 450, 500, 1250, 2500])

        self.writeLong(0, 1)

        self.writeVInt(6) # Notification factory
        for i in range(6):
            self.writeVInt(81) #type
            self.writeInt(i) # count
            self.writeBoolean(False)
            self.writeInt(0) # time ago
            self.writeString("иди нахер это пока что твой последний нотиф блин") #text
            self.writeVInt(0)
            self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0) 
        self.writeVInt(0)
        self.writeBoolean(False) # Login Calendar
        for i in range(0): # главный цикл
            self.writeVInt(1)
            for j in range(1): # LogicLoginCalendarTrack::encode
                self.writeVInt(0)
                self.writeVInt(1)
                for x in range(1): #LogicLoginCalendarDay::encode
                    self.writeVInt(0)
                    self.writeVInt(1)
                    for chet in range(1): #LogicLoginCalendarRewardOption::encode
                        self.writeVInt(1)  # ItemType
                        self.writeVInt(1337) # Amount
                        self.writeDataReference(0,0)  # CsvID
                        self.writeVInt(0) # SkinID
                        self.writeBoolean(False)# надеюсь оно не ебёнется
            self.writeVInt(1)
            for i in range(1):
                self.writeVInt(1)
                for j in range(1): # LogicLoginCalendarTrack::encode
                    self.writeVInt(0)
                    self.writeVInt(1)
                    for x in range(1): #LogicLoginCalendarDay::encode
                        self.writeVInt(0)
                        self.writeVInt(1)
                        for chet in range(1): #LogicLoginCalendarRewardOption::encode
                            self.writeVInt(1)  # ItemType
                            self.writeVInt(1337) # Amount
                            self.writeDataReference(0,0)  # CsvID
                            self.writeVInt(0) # SkinID
                            self.writeBoolean(False)# надеюсь оно не ебёнется
            self.writeVInt(1)
            self.writeVInt(1)
            self.writeVInt(1)
            self.writeVInt(1)

            self.writeVInt(1)
            self.writeVInt(0) # хз крашит
            self.writeVInt(1)
            self.writeVInt(1)
            
        
                        


        self.writeVInt(0)
        self.writeBoolean(True) # Starr Road
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)

        self.writeVInt(0) # Дорога старр
        for i in range(0):
            self.writeDataReference(16, 1+i)
            self.writeVInt(10+i*30) # CreditsNeeded
            self.writeVInt(10+i*30) # GemsNeeded
            self.writeVInt(0)
            self.writeVInt(0) # CollectedCredits
            self.writeVInt(0)
            self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)

        
        self.writeVInt(82) # Mastery
        for i in range(82):
            self.writeVInt(999999) #count MasteryPoints
            self.writeVInt(1) #reward claimed?
            self.writeDataReference(16,i)
    
        #BattleCard
        self.writeDataReference(100,1)#xd
        self.writeDataReference(28,0) #Icon
        self.writeDataReference(28,0)#Icon2
        self.writeDataReference(52,0)#Pin
        self.writeDataReference(76,0)#Title
        self.writeBoolean(True)
        self.writeBoolean(True)
        self.writeBoolean(True)
        self.writeBoolean(True)

        self.writeVInt(0) #Brawler's BattleCards

        self.writeVInt(5)
        for i in range(5):
            self.writeDataReference(80, i)
            self.writeVInt(1) # LogicGemOffer::encode (оно типо спавнит предмет)
            self.writeVInt(1) # ? (а ето мб редкость ну я потом чекну)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeInt(-1788180018)
        self.writeVInt(0) 
        self.writeVInt(0) #сколько пройдено
        self.writeVInt(86400*24)
        self.writeVInt(4)
        self.writeVInt(2)
        self.writeVInt(2)
        self.writeVInt(2)
        self.writeVInt(2)
        self.writeVInt(1)
        self.writeVInt(6)
        self.writeVInt(1)
        self.writeVInt(0)

        self.writeBoolean(True) # Piggy
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeBoolean(True) #Event?
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        
        self.writeVInt(1) #count godzilla items
        self.writeVInt(1)
        self.writeVInt(1)

        self.writeVInt(1)
        self.writeVInt(1)
        
        self.writeVInt(1) #idk wtf?
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(29, 29)
        self.writeVInt(1)

        # end LogicClientHome

        self.writeVLong(player.ID[0], player.ID[1])
        self.writeVLong(player.ID[0], player.ID[1])
        self.writeVLong(player.ID[0], player.ID[1])
        self.writeStringReference(player.Name)
        self.writeBoolean(player.Registered)
        self.writeInt(-1)

        self.writeVInt(17)
        unlocked_brawler = [i['CardID'] for x,i in player.OwnedBrawlers.items()]
        self.writeVInt(len(unlocked_brawler) + 4)
        for x in unlocked_brawler:
            self.writeDataReference(23, x)
            self.writeVInt(-1)
            self.writeVInt(1)

        self.writeDataReference(5, 8)
        self.writeVInt(-1)
        self.writeVInt(player.Coins)
        
        self.writeDataReference(5, 21)
        self.writeVInt(-1)
        self.writeVInt(player.FameCredits)
        
        self.writeDataReference(5, 22)
        self.writeVInt(-1)
        self.writeVInt(player.PowerPoints) # Power Points

        self.writeDataReference(5, 23)
        self.writeVInt(-1)
        self.writeVInt(player.Blings)

        self.writeVInt(len(player.OwnedBrawlers)) # HeroScore
        for x,i in player.OwnedBrawlers.items():
            self.writeDataReference(16, x)
            self.writeVInt(-1)
            self.writeVInt(i["Trophies"])

        self.writeVInt(len(player.OwnedBrawlers)) # HeroHighScore
        for x,i in player.OwnedBrawlers.items():
            self.writeDataReference(16, x)
            self.writeVInt(-1)
            self.writeVInt(i["HighestTrophies"])

        self.writeVInt(0) # Array

        self.writeVInt(0) # HeroPower
        
        self.writeVInt(len(player.OwnedBrawlers)) # HeroLevel
        for x,i in player.OwnedBrawlers.items():
            self.writeDataReference(16, x)
            self.writeVInt(-1)
            self.writeVInt(i["PowerLevel"]-1)

        self.writeVInt(1) # hero star power gadget and hypercharge
        self.writeDataReference(23, 729)
        self.writeVInt(-1)
        self.writeVInt(1)


        self.writeVInt(len(player.OwnedBrawlers)) # HeroSeenState
        for x,i in player.OwnedBrawlers.items():
            self.writeDataReference(16, x)
            self.writeVInt(-1)
            self.writeVInt(2)

        self.writeVInt(0) # Array
        self.writeVInt(0) # Array
        self.writeVInt(0) # Array
        self.writeVInt(0) # Array
        self.writeVInt(0) # Array
        self.writeVInt(0) # Array
        self.writeVInt(0) # Array
        self.writeVInt(0) # Array
        self.writeVInt(0) # Array

        self.writeVInt(player.Gems) # Diamonds
        self.writeVInt(player.Gems) # Free Diamonds
        self.writeVInt(10) # Player Level
        self.writeVInt(1)
        self.writeVInt(0) # CumulativePurchasedDiamonds or Avatar User Level Tier | 10000 < Level Tier = 3 | 1000 < Level Tier = 2 | 0 < Level Tier = 1
        self.writeVInt(100) # Battle Count
        self.writeVInt(10) # WinCount
        self.writeVInt(80) # LoseCount
        self.writeVInt(50) # WinLooseStreak
        self.writeVInt(20) # NpcWinCount
        self.writeVInt(0) # NpcLoseCount
        self.writeVInt(2) # TutorialState | shouldGoToFirstTutorialBattle = State == 0
        self.writeVInt(12)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString()
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)

    def decode(self):
        fields = {}
        return fields

    def execute(message, calling_instance, fields):
        pass

    def getMessageType(self):
        return 24101

    def getMessageVersion(self):
        return self.messageVersion
