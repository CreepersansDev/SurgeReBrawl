import csv

class Skins:
    def getSkinsIDSSpecificPrice(self, min, max):
        SkinsID = []
        with open('gameassets/csv_logic/skins.csv') as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            line_count = 0
            for row in csv_reader:
                if line_count == 0 or line_count == 1:
                    line_count += 1
                else:
                    if row[2].lower() != 'true':
                        skin_gem_price = row[15]
                        if (skin_gem_price != ''):
                            if int(skin_gem_price) >= min and int(skin_gem_price) <= max:
                                SkinsID.append(line_count - 2)
                    if row[0] != "":
                        line_count += 1

            return SkinsID
        
    def getSkinIdByName(name):
        with open('gameassets/csv_logic/skins.csv') as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            line_count = 0
            for row in csv_reader:

                if line_count == 0 or line_count == 1:
                    line_count += 1
                else:
                    if row[0] == name:
                        SkinID = (line_count - 2)
                        break
                    if row[0] != "":
                        line_count += 1
        return SkinID
    
    def getSkinInfoByID(id):
        with open('gameassets/csv_logic/skins.csv', encoding="utf-8") as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            line_count = 0
            for row in csv_reader:

                if line_count == 0 or line_count == 1:
                    line_count += 1
                else:
                    if line_count - 2 == id:
                        print(line_count)
                        SkinAll = {"Skin":row[0],"Blings": row[14], "Gems": row[15],"Coins" : row[17]}
                        if SkinAll['Blings'] == 0 and SkinAll['Gems'] == 0 and SkinAll['Coins'] == 0:
                            print(row)
                        break
                    if row[0] != "":
                        line_count += 1
        return SkinAll

    def getPlayerThumbnailsInfoByID(id):
            with open('gameassets/csv_logic/player_thumbnails.csv', encoding="utf-8") as csv_file:
                csv_reader = csv.reader(csv_file, delimiter=',')
                line_count = 0
                for row in csv_reader:
    
                    if line_count == 0 or line_count == 1:
                        line_count += 1
                    else:
                        if line_count - 2 == id:
                            print(line_count)
                            PlayerThumbnailsAll = {"PlayerThumbnails":row[0],"Blings": row[12], "Gems": row[13]}
                            if PlayerThumbnailsAll['Blings'] == 0 and PlayerThumbnailsAll['Gems'] == 0:
                                print(row)
                            break
                        if row[0] != "":
                            line_count += 1
            return PlayerThumbnailsAll

    def getPlayerPinsInfoByID(id):
                with open('gameassets/csv_logic/emotes.csv', encoding="utf-8") as csv_file:
                    csv_reader = csv.reader(csv_file, delimiter=',')
                    line_count = 0
                    for row in csv_reader:
        
                        if line_count == 0 or line_count == 1:
                            line_count += 1
                        else:
                            if line_count - 2 == id:
                                print(line_count)
                                PlayerPinsAll = {"PlayerPin":row[0],"Blings": row[17], "Gems": row[18]}
                                if PlayerPinsAll['Blings'] == 0 and PlayerPinsAll['Gems'] == 0:
                                    print(row)
                                break
                            if row[0] != "":
                                line_count += 1
                return PlayerPinsAll

    def getSkinBrawlerByName(name):
            with open('gameassets/csv_logic/skin_confs.csv', encoding="utf-8") as csv_file:
                csv_reader = csv.reader(csv_file, delimiter=',')
                line_count = 0
                for row in csv_reader:
                
                    if line_count == 0 or line_count == 1:
                        line_count += 1
                    else:
                        if row[0] == name:
                            SkinID = (line_count - 2)
                            print(SkinID)
                            break
                        if row[0] != "":
                            line_count += 1
            return SkinID

    def getSkinConfInfoByID(id):
            with open('gameassets/csv_logic/skin_confs.csv', encoding="utf-8") as csv_file:
                csv_reader = csv.reader(csv_file, delimiter=',')
                line_count = 0
                for row in csv_reader:
    
                    if line_count == 0 or line_count == 1:
                        line_count += 1
                    else:
                        if line_count - 2 == id:
                            print(line_count)
                            SkinAll = {"Skin":row[0],"Brawler": row[1],}
                            print(SkinAll)
                            break
                        if row[0] != "":
                            line_count += 1
            return SkinAll
    
    def getEmoteSkinByID(id):
        with open('gameassets/skins.csv') as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            line_count = 0
            for row in csv_reader:

                if line_count == 0 or line_count == 1:
                    line_count += 1
                else:
                    if line_count - 2 == id:
                        SkinEmote = {"Emote": row[5]}
                        break
                    if row[0] != "":
                        line_count += 1
        return SkinEmote
