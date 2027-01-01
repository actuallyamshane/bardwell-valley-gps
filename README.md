# Golf GPS (Bardwell Valley + Marrickville + North Nowra)

Phone web app: live GPS distances to the front, centre and back of each green, hazard reach/carry, a shot tracker, and club + swing advice from my own club averages.

- `clubs.json`: average total distance per club in metres (`w: 1` marks wedges for clock-system advice).
- `course.json` (Bardwell Valley) , `course-marrickville.json` and `course-north-nowra.json` (Nowra Golf Club): hole pins. Pick the course at the top of the app; it also offers to switch when GPS puts you at the other course.
- Hole pins format. Each hole: `{"n":1,"par":4,"tee":[lat,lon],"green":{"f":[..],"c":[..],"b":[..]},"hazards":[{"name":"Creek","f":[..],"b":[..]}]}`.
- All are generated from the bhb-gps repo with `python3 tools/convert_bhb.py <bhb-gps>/public/courses/bardwell-valley.json course.json` and `... marrickville.json course-marrickville.json` (same for `north-nowra.json`). Front/back are the green polygon ends along the approach line; hazards are bunkers, water and creek within 22 m of the line.
- Pins can also be recorded on the course with **Map the course**; copy the output into `course.json`.

Open on the phone over HTTPS (GitHub Pages), allow location, then Add to Home Screen.
