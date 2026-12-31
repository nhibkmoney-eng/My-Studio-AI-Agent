"""Jaipur sunrise. Make an original 4:5 SVG. Edit the town and time."""

from html import escape

town, time = 'JAIPUR', 'SAT · 6 AM'
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" width="800" height="1000">')
print('<rect width="800" height="1000" fill="#271747"/><circle cx="400" cy="515" r="340" fill="#ffac58"/>')
for i in range(9):
    x = i*92-14
    y = 374+abs(4-i)*48
    print(f'<rect x="{x}" y="{y}" width="92" height="{900-y}" fill="#ee675f"/>')
    print(f'<circle cx="{x+46}" cy="{y}" r="46" fill="#ee675f"/>')
    for j in range(y+20, 816, 100):
        print(f'<path d="M{x+18} {j+72}v-46q28-52 56 0v46z" fill="#562044"/>')
print('<rect y="843" width="800" height="157" fill="#271747"/>')
for y, size, label in [(65,25,'PHOTO WALK'),(163,94,town),(942,52,time)]:
    print(f'<text x="400" y="{y}" fill="#fff0bd" text-anchor="middle" font-family="sans-serif" font-weight="bold" letter-spacing="6" font-size="{size}">{escape(label)}</text>')
print('</svg>')
