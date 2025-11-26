from bluedot import BlueDot
from signal import pause
from sense_hat import SenseHat

sense = SenseHat()
bd = BlueDot()

# Výchozí barva kreslení (bílá)
color = (255, 255, 255)

def draw(pos):
    """Kreslí pixel na pozici podle dotyku v BlueDot."""
    # pos.x a pos.y jsou hodnoty mezi 0–1, převedeme na 0–7
    x = int(pos.x * 8)
    y = int(pos.y * 8)

    # Ochrana proti výjimečnému případu x=8
    if x > 7: x = 7
    if y > 7: y = 7

    sense.set_pixel(x, y, color)

def clear():
    """Vymaže matici po dlouhém podržení tlačítka."""
    sense.clear()

# Události:
# - při táhnutí prstem se kreslí
bd.when_moved = draw

# - dlouhým podržením lze "smazat"
bd.when_held = clear

pause()