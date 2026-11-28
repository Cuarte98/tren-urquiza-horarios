"""Genera los íconos PNG de la PWA (verde Urquiza con un tren simple)."""
import os
from PIL import Image, ImageDraw

GREEN = (0, 125, 109, 255)
DARK = (0, 92, 80, 255)
WHITE = (255, 255, 255, 255)
AMBER = (245, 158, 11, 255)


def draw_icon(size, safe=1.0, rounded=True):
    """safe < 1 reduce el dibujo para respetar la zona segura de íconos maskable."""
    s = size * 4  # supersampling
    img = Image.new("RGBA", (s, s), GREEN if not rounded else (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if rounded:
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.22), fill=GREEN)

    c = s / 2
    u = s * safe / 100  # unidad: 1% del lado útil

    def box(x0, y0, x1, y1):
        return [c + x0 * u, c + y0 * u, c + x1 * u, c + y1 * u]

    # Cuerpo del tren
    d.rounded_rectangle(box(-26, -30, 26, 22), radius=int(8 * u), fill=WHITE)
    # Parabrisas
    d.rounded_rectangle(box(-19, -22, 19, -2), radius=int(4 * u), fill=DARK)
    # Luces
    d.ellipse(box(-17, 8, -9, 16), fill=AMBER)
    d.ellipse(box(9, 8, 17, 16), fill=AMBER)
    # Vías
    d.rounded_rectangle(box(-34, 30, 34, 34), radius=int(2 * u), fill=WHITE)
    d.polygon([(c + -18 * u, c + 22 * u), (c + -26 * u, c + 34 * u),
               (c + -21 * u, c + 34 * u), (c + -14 * u, c + 22 * u)], fill=WHITE)
    d.polygon([(c + 18 * u, c + 22 * u), (c + 26 * u, c + 34 * u),
               (c + 21 * u, c + 34 * u), (c + 14 * u, c + 22 * u)], fill=WHITE)

    return img.resize((size, size), Image.LANCZOS)


os.makedirs("icons", exist_ok=True)
draw_icon(192).save("icons/icon-192.png")
draw_icon(512).save("icons/icon-512.png")
draw_icon(512, safe=0.72, rounded=False).save("icons/icon-maskable-512.png")
# iOS no aplica máscara propia con transparencia: fondo sólido
draw_icon(180, rounded=False).convert("RGB").save("icons/apple-touch-icon.png")
print("ok")
