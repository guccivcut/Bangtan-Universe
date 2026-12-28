# 1230 — For TaeTae

Personal, unofficial birthday tribute. No affiliation with V, BTS or BIGHIT MUSIC.

## Draft photographs

All five draft images are sourced from Wikimedia Commons and listed as CC BY 3.0. The display crops, scales, and color-adjusts the photographs for the mosaic.

- [White Day Special 03 (cropped)](https://commons.wikimedia.org/wiki/File:V_for_Dispatch_White_Day_Special,_27_February_2019_03_(cropped).jpg) — Dispatch.
- [Boy With Luv behind the scenes 04 (cropped)](https://commons.wikimedia.org/wiki/File:V_for_Dispatch_%22Boy_With_Luv%22_MV_behind_the_scene_shooting,_15_March_2019_04_(cropped).jpg) — Min Kyung-bin for Dispatch.
- [White Day Special 01](https://commons.wikimedia.org/wiki/File:V_for_Dispatch_White_Day_Special,_27_February_2019_01.jpg) — Dispatch.
- [White Day Special 02](https://commons.wikimedia.org/wiki/File:V_for_Dispatch_White_Day_Special,_27_February_2019_02.jpg) — Dispatch.
- [Las Vegas 01](https://commons.wikimedia.org/wiki/File:V_during_a_photoshoot_for_Korea_Dispatch_in_Las_Vegas,_May_2019_01.jpg) — Dispatch.

[CC BY 3.0 license](https://creativecommons.org/licenses/by/3.0/). Check each source page and applicable personality rights before public release.

## Local development

Run `python prepare_photos.py` from this folder to download the five draft photographs and generate assets/photos.json. Run `python -m http.server 8000` and open http://localhost:8000. The site uses locally hosted images when the manifest exists.

To expand the mosaic, add properly licensed photographs to assets/ and append objects with url and optional horizontal focus (0 to 1) to assets/photos.json. First photo is the mosaic target. The present draft repeats source photos across 1,230 color-matched tiles.

Winter Bear: a winter landscape is the temporary fallback until the authorized original cover is placed at assets/winter-bear.jpg. No official audio file is bundled. [Official Winter Bear video](https://www.youtube.com/watch?v=pk7ESz6vtyA). Add only authorized music and artwork. The final text is Happy Birthday, TaeTae / With all my love.

This is a development draft, not a published site.
