#!/bin/bash
# Crops every shot to 9:16 on its subject and scales to 1080x1920 (lanczos + light sharpen).
set -e
cd "$(dirname "$0")/.."
M=assets/my_footage; P=assets/footage; O=assets/prep; mkdir -p $O
GRADE="eq=contrast=1.07:saturation=1.06:gamma=0.98,curves=preset=medium_contrast:master=0/0 0.5/0.5 1/0.98"
img () { # name src crop_filter (+ uniform news grade)
  ffmpeg -hide_banner -loglevel error -y -i "$2" -vf "$3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,$GRADE,format=yuvj420p" -q:v 2 "$O/$1.jpg"; }
vid () { # name src start dur crop_filter
  ffmpeg -hide_banner -loglevel error -y -ss "$3" -t "$4" -i "$2" -an -vf "$5,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4:5:5:0.0,$GRADE,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -movflags +faststart "$O/$1.mp4"; }
FULL="crop='min(iw,ih*9/16)':'min(ih,iw*16/9)'"     # already ~9:16 portrait: trim to exact ratio
img 01-driver   $M/01-sayeq-m3asseb.png        "$FULL"
img 02-comments $M/02-commentaires-screenshot.png "$FULL"
img 03-nador    $M/03-nador.png                "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':(iw-ow)/2:ih-oh"   # keep the sign (bottom)
img 04-gavel    $M/04-matraqa-9adi.jpg         "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':40:0"          # gavel + hand on the left
img 05-lawyer   $M/05-mo7ami-mahkama-idariya.png "$FULL"
img 06-court    $M/06-mahkama-idariya-bab.png  "$FULL"
img 07-garage1  $M/07-garage-mikanisyan-1.png  "$FULL"
img 08-garage2  $M/08-garage-mikanisyan-2.png  "$FULL"
img 09-devis    $M/09-facture-garage.png       "$FULL"
img 10-radar    $M/10-dark-radar.png           "$FULL"
img 11-constat  $M/11-police-constat.png       "$FULL"
img 12-phone    $M/12-tswira-l7ofra-telephone.png "$FULL"
img 15-peage    $M/15-peage-autoroute.png      "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':(iw-ow)/2:ih-oh"   # toll gates at the bottom
img 16-commune  $M/16-baladiya-mohammedia.png  "$FULL"
img 17-hole1    $M/17-7ofra-1.jpg              "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':150:0"         # hole right of centre
img 18-hole2    $M/18-7ofra-2.jpg              "$FULL"
img 20-wheel    $M/20-roue-mkhsra.jpg          "$FULL"
img px-flat     $P/px-flat-tire.jpg            "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':40:0"
vid v-pothole-a $P/px-pothole-water.mp4 2  3   "$FULL"
vid v-pothole-b $P/px-pothole-water.mp4 30 3   "$FULL"
vid v-pothole-c $P/px-pothole-water.mp4 55 4   "$FULL"
vid v-trucks    $P/px-trucks.mp4        1  4   "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':1300:0"        # the two trucks
vid v-stade-a   $M/22-mal3ab-hassan2-benslimane.mp4 2  3 "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':(iw-ow)/2:0"
vid v-stade-b   $M/22-mal3ab-hassan2-benslimane.mp4 18 3 "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':(iw-ow)/2:0"
vid v-stade-c   $M/22-mal3ab-hassan2-benslimane.mp4 38 3 "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':(iw-ow)/2:0"
ls $O | wc -l
