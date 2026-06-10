# Camaleon

Camaleon is a simple theme manager for my Linux setup.

It saves wallpaper themes as JSON files and uses `feh` to apply them. The main goal is to make it easy to save, switch, and reload wallpapers, especially when using i3.

## What it does

- Creates new themes
- Saves themes in `~/.config/camaleon/themes`
- Applies wallpapers with `feh`
- Saves the current active theme
- Reloads the current theme on startup
- Lists saved themes

## Requirements

- Python
- feh

On Arch Linux:

```bash
sudo pacman -S feh
```

## How to use

```bash
python camaleon.py --help
```

This will show all available commands and how to use them.


## Notes

This project was made for my own Linux setup and to practice Python, JSON files, command line arguments, and small CLI tools.
