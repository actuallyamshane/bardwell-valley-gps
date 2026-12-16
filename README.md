# Bardwell Valley GPS

Phone web app: live GPS distances to the front, centre and back of each green, hazard reach/carry, a shot tracker, and club + swing advice from my own club averages.

- `clubs.json`: average total distance per club in metres (`w: 1` marks wedges for clock-system advice).
- `course.json`: hole pins. Each hole: `{"n":1,"par":4,"tee":[lat,lon],"green":{"f":[..],"c":[..],"b":[..]},"hazards":[{"name":"Creek","f":[..],"b":[..]}]}`.
- `course.json` is generated from the bhb-gps repo (`public/courses/bardwell-valley.json`) with `python3 tools/convert_bhb.py <that file> course.json`. Front/back are the green polygon ends along the approach line; hazards are bunkers, water and creek within 22 m of the line.
- Pins can also be recorded on the course with **Map the course**; copy the output into `course.json`.

Open on the phone over HTTPS (GitHub Pages), allow location, then Add to Home Screen.
