"""Batch rename preview. Plan new names in memory. No filesystem changes."""

from pathlib import Path
names = ['river.MOV','cafe.mp4','hill.JPG']
dest = [f'scene-{i:02}'+Path(name).suffix.lower() for i,name in enumerate(names,1)]
if len(set(dest))!=len(names) or set(dest)&{x.lower() for x in names}:
    raise ValueError('Collision')
for old,new in zip(names,dest):
    print(old,'→',new)
