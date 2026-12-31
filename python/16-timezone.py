"""Meeting planner. Convert a Vietnam meeting to India and UTC with fixed offsets."""

from datetime import datetime, timezone, timedelta
start = datetime(2026,12,31,9,30,tzinfo=timezone(timedelta(hours=7)))
for place, minutes in [('Vietnam',420),('India',330),('UTC',0)]:
    zone = timezone(timedelta(minutes=minutes))
    print(place, start.astimezone(zone).strftime('%H:%M'))
