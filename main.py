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

def openThemeFromJson(theme):
    with open(theme.title, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    return Theme(data["title"], data["imagePath"])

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


def getCurrentWallpaper():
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
            if j["IsActive"]:
                t = Theme(j["title"], j["imagePath"])
                applyWallpaper(t)

#theme = Theme("Night city de dia", "~/wallpapers/nightCity.jpg")
#saveThemToJson(theme)
#createTheme()

flag = None
if len(sys.argv) > 1:
    flag = sys.argv[1]
else:
    print("no arguments was passed use -help for help")

if flag == "-use":
    #this way I can in i3 just use end will find what is the corrent theme
    getCurrentWallpaper()
elif flag == "-new":
    createTheme()
