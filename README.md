# Tren Urquiza · El Libertador ⇄ Federico Lacroze

PWA con los horarios de la Línea Urquiza (Metrovías, vigencia desde el 2 de marzo de 2026) entre El Libertador y Federico Lacroze. Funciona 100% offline una vez visitada.

## Estructura

- `index.html`: la app (HTML, CSS y JS en un solo archivo, con los horarios embebidos).
- `manifest.webmanifest`: metadatos para instalarla como app.
- `sw.js`: service worker que cachea todo para uso offline.
- `icons/`: íconos generados con `make_icons.py`.
- `netlify.toml`: configuración de deploy y headers.

## Actualizar horarios

1. Editá `SCHEDULES` en `index.html`.
2. Subí la versión de `CACHE` en `sw.js` (por ejemplo `tren-urquiza-v2`) para que los dispositivos tomen la actualización.

## Correr local

```bash
python3 -m http.server 8080
```

El service worker requiere `localhost` o HTTPS.
