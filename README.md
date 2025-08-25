An attempt to localization godot game （尝试汉化 godot 游戏 Gullet）

## Target

Game: [Gullet](https://store.steampowered.com/app/3100790/GULLET/)

## Usage

replace `gullet.pck` with the one in [release](https://github.com/kurikomoe/gullet_chs/releases)



## Screenshot 

![](./docs/1.png)

![](./docs/2.png)

![](./docs/3.png)



## Tutorial & Tools

Unpack&Repack: https://github.com/GDRETools/gdsdecomp

### Approach 1

You can edit the godot project extracted by gdsdecomp in Godot editor

Then build the project, unzip the build.zip, then replace assets via gdsdecomp


### Approach 2

Extract the files as well as the remap files.

Then edit the files in text format.



### Tips

scn & tscn: binary format and text format

res & tres: binary format and text format


#### How to edit images

1. Use approach 1 to extract the project
2. Open the project, locate the image, view in explore, use anything to edit it
3. Pack the project, extract the image, then reimport it to orig pck


