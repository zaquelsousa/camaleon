import os
import json
import sys

class Theme:
    def __init__(self, title, imagemPath):
        self.title = title
        self.imagePath = imagemPath
        self.active = False

    def toDict(self):
        return{
            "title": self.title,
            "imagePath": self.imagePath,
            "IsActive": self.active
        }

def saveThemToJson(theme):
    filename = theme.title.replace(" ", "") + ".json"
    #print(filename)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(theme.toDict(), f, indent=4, ensure_ascii=False)
    print(f"Tema salvo em {filename}")

#TODO writes a func for updade data

def applyWallpaper(theme):
    print(f"theme is now: {theme.title}")
    theme.active = True
    saveThemToJson(theme)
    os.system(f"feh --bg-fill {theme.imagePath}")

def createTheme():
    os.system("clear")
    title = input("title: ")
    imagePath = input("Image path: ")

    t = Theme(title, imagePath)
    saveThemToJson(t)
    os.system("clear")
    apply = input(f"do you want to apply the {title} theme?[y/n]")
    if apply.lower() == "y":
        applyWallpaper(t)
    else:
        print("theme create")



def getAllThemeFiles():
    pasta = "."
    jsonFiles = []

    for file in os.listdir(pasta):
        if file.endswith(".json"):
            filePath = os.path.join(pasta, file)
            #print(file)
            
            with open(filePath, "r", encoding="utf-8") as f:
                j = json.load(f)
                jsonFiles.append(j)
            #print(j["title"])
    return jsonFiles


def getCurrentWallpaper(allThemes):
    for file in allThemes:
        if file["IsActive"]:
            #print(file)
            t = Theme(file["title"], file["imagePath"])
            applyWallpaper(t)


#theme = Theme("Night city de dia", "~/wallpapers/nightCity.jpg")
#saveThemToJson(theme)
#createTheme()


def printHelp():
    print("Theme Manager - Help")
    print("=" * 40)
    print("Usage: python script.py [FLAG] [ARGUMENTS]")
    print()
    print("Available Flags:")
    print()
    print(" -help          Show this help message")
    print(" -use           Detect and apply the current theme (useful for i3)")
    print(" -new           Create a new theme")
    print(" -show          List all themes and show which one is active")
    print(" -set <title>   Set a specific theme as active")
    print()
    print("Examples:")
    print(" python script.py -help")
    print(" python script.py -use")
    print(" python script.py -show")
    print(" python script.py -set \"My Dark Theme\"")
    print()

flag = None
if len(sys.argv) > 1:
    flag = sys.argv[1]
else:
    print("No arguments were passed.")
    print("Use -help for help.")
    sys.exit(1)

if flag == "-use":
    #this way I can in i3 just use end will find what is the corrent theme
    allThemes = getAllThemeFiles()
    getCurrentWallpaper(allThemes)

elif flag == "-new":
    createTheme()

elif flag == "-show":
    allThemes = getAllThemeFiles()
    for t in allThemes:
        print(f"{t["title"]} is active: {t["IsActive"]}")

elif flag == "-set":
    allThemes = getAllThemeFiles()
    title = sys.argv[2]
    for t in allThemes:
        if t["IsActive"]:
            tm = Theme(t["title"], t["imagePath"])
            tm.active = False
            saveThemToJson(tm)
        if t["title"] == title:
            tm = Theme(t["title"], t["imagePath"])   
            applyWallpaper(tm)

elif flag == "-help":
    printHelp()
