import os

ENTRY = """Mahogany Teakwood, inspired-by (original blend, not the proprietary formula)
One 240 ml jar (7.5 cm wide). Weigh: 175 g soy wax (464-type); 14 g candle fragrance (8% of wax) = 5 g rich mahogany, 4 g black teakwood, 3 g dark oak, 2 g frosted lavender; one pre-tabbed ECO-8 cotton wick.
1. Stick wick dead-center; warm jar in hot tap water, dry (fewer wet spots).
2. Melt wax in a double boiler to 75C/167F, thermometer in, no direct heat. Off heat, cool to 68C/154F.
3. Stir the three wood oils in slowly, 2 min. At 62C/144F add lavender, stir 30 sec: last and cooler keeps its frosted lift from cooking off.
4. Pour slowly at 58-60C/136-140F down the wall; hold back 20 g, kept warm in the bath, to fill sinkholes after 1 hour. Center wick with a clothespin.
5. Cool undisturbed 24 hours, then lid and cure 10-14 days; lit early, soy smells mostly of lavender.
Safety: trim wick to 5 mm before each burn; 2-3 hours to a full melt pool, never over 4 hours or unattended; stop at 1 cm of wax left.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
