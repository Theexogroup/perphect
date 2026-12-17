# perphect.com: instrucciones para Claude

- El sitio es estático. Se genera con `python3 tools/generar_sitio.py` desde la raíz y se publica con Cloudflare Pages (rama `main` = perphect.com, rama `rediseno` = vista previa).
- **No publiques en `main` sin la autorización explícita del usuario.** Trabaja en `rediseno`.
- Las fotos se cachean 1 día: al reemplazar una imagen, usa un nombre de archivo nuevo.

## Reglas editoriales
- **Permitido:** resumir, reordenar y dividir los textos de la fuente; ajustar el tono; crear títulos, etiquetas y llamados a la acción que reformulen ideas de la fuente.
- **Prohibido:**
  - agregar datos, cifras, resultados, promesas o garantías;
  - inventar clientes, casos, testimonios, equipo o premios;
  - usar precios, honorarios o inversión;
  - redefinir los términos propios.
- Los términos propios se escriben como en `docs/GLOSARIO.md`. Revisa todo texto nuevo contra ese glosario, incluido el blog.
- Cada cambio de texto se anota en `docs/REGISTRO-DE-TEXTOS.md`, con su marca: igual, resumido, reescrito, agregado o quitado.
- `docs/`, `tools/` y este archivo están bloqueados en la web mediante `_redirects`.
