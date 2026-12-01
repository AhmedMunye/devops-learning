#!/bin/bash

mkdir -p Battlefield

cd Battlefield

touch knight.txt sorcerer.txt rogue.txt

mkdir -p ../Archive

if [ -f knight.txt ]; then

mv knight.txt ../Archive

fi

echo "Contents of Battlefield:"
ls

echo "Contents of Archive:"
ls ../Archive