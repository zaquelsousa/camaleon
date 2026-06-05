import os
import json
from os.path import exists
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

#TODO create dir for store the themes
def createConfigDir():
    #path = "~/.config/camaleon"
    path = os.path.expanduser("~/.config/camaleon/themes")
    print(path)
    i = os.path.exists(path)
    if not i:
        #print("nao existe lol")
        os.makedirs(path)
        print(f"config created at: {path}")
    else:
        print(f"config already exists: {path}")
    #print(i)

def saveThemToJson(theme):
    themeName = theme.title.replace(" ", "") + ".json"
    filename = os.path.expanduser(f"~/.config/camaleon/themes/{themeName}")

    #print(filename)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(theme.toDict(), f, indent=4, ensure_ascii=False)
    print(f"Tema salvo em {filename}")

#TODO writes a func for updade data

def applyWallpaper(theme):
    current = os.path.expanduser("~/.config/camaleon/currentTheme.json")
    currentThemePath = theme.title.replace(" ", "") + ".json"

    c = {
        "currentIS": currentThemePath
    }
    if not os.path.exists(current):
        with open(current, "w", encoding="utf-8") as f:
            json.dump(c, f, indent=4, ensure_ascii=False)
    else:
        #se ja existe so abre a atualiza
        with open(current, "w", encoding="utf-8") as f:
            json.dump(c, f, indent=4, ensure_ascii=False)

    print(f"current theme is now: {theme.title}")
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
    pathThemes = os.path.expanduser("~/.config/camaleon/themes/")
    jsonFiles = []

    for file in os.listdir(pathThemes):
        if file.endswith(".json"):
            filePath = os.path.join(pathThemes, file)
            #print(file)
            
            with open(filePath, "r", encoding="utf-8") as f:
                j = json.load(f)
                jsonFiles.append(j)
            #print(j["title"])
    return jsonFiles


def getCurrentWallpaper():
    current = os.path.expanduser("~/.config/camaleon/currentTheme.json")
    with open(current, "r", encoding="utf-8") as f:
        data = json.load(f)

    #print("currentTheme")
    currentTheme = data["currentIS"]
    #print(currentTheme)
    path = f"themes/{currentTheme}"
    completePath = os.path.expanduser(f"~/.config/camaleon/{path}")
    with open(completePath, "r", encoding="utf=8") as f:
        data = json.load(f)

    t = Theme(data["title"], data["imagePath"])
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
    print(" -set 'title'   Set a specific theme as active, need to be passed as a string")
    print()
    print("Examples:")
    print(" python script.py -help")
    print(" python script.py -use")
    print(" python script.py -show")
    print(" python script.py -set \"My Dark Theme\"")
    print()



createConfigDir()
flag = None
if len(sys.argv) > 1:
    flag = sys.argv[1]
else:
    print("No arguments were passed.")
    print("Use -help for help.")
    sys.exit(1)

if flag == "-use":
    #this way I can in i3 just use end will find what is the corrent theme
    #allThemes = getAllThemeFiles()
    getCurrentWallpaper()

elif flag == "-new":
    createTheme()

#TODO fix this shit
elif flag == "-show":
    allThemes = getAllThemeFiles()
    for t in allThemes:
        print(f"{t["title"]} is active: {t["IsActive"]}")

#TODO fix this shit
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
