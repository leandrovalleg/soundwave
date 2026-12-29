# SoundWave: reglas de diseño

- Bordes: todo redondeado, siempre. Ningún menú, desplegable, ventana o resaltado puede dejar esquinas cuadradas, quedar pegado al borde ni dejar ver lo que hay debajo por las esquinas.
- Un solo acento: el rojo de SoundWave (#d71921), con tonos elegibles en AJUSTES > Apariencia (carmín, cereza, coral, bermellón, granate, rubí). Los temas EVA y Claude traen su propio acento.
- Una sola app, sin modo rápido. Superficies planas, paneles redondeados sobre fondo gris; claro por defecto (grises suaves, sin blanco puro), con temas Oscuro, EVA 00/01/02 y Claude. Proporciones de Ableton: pistas compactas, botones y desplegables con esquinas pequeñas (4 px), minimalista (I/O oculto por defecto).
- Cada pista tiene un color de la paleta de los plugins (rosa, amarillo, lila, turquesa, naranja, azul); los clips llevan una franja del color con el nombre y el cuerpo en un tono más claro. Notas, ondas, mezclador y escenas usan el color de la pista.
- Iconos: pixel art minimalista de 16×16 con línea de 1 píxel, en tonos neutros (tinta y detalles en gris); el rojo solo en grabar y en botones rojos activos. Animación de 12 fotogramas al pasar el ratón.
- Números de las pantallas (posición, BPM, tono, loop) en IBM Plex Mono Light, nada de píxeles. Títulos con la letra de puntos (Doto).
- Nada de neumorfismo, cristal, brillos (glow), relieve ni colores distintos por tipo de plugin.
- Animaciones suaves en todo: hover, pulsar, activar, cambios de vista, pestañas, diálogos, scroll y zoom.
- Formas de onda: las de siempre.
- Antes de un cambio visual grande, enseñar una vista previa con capturas de la app o HTML renderizado. No usar el lienzo de diseño.
- Probar en 1366×768 y 1920×1040, con tema claro y oscuro.
- Commits a nombre del usuario, sin líneas Co-Authored-By ni Claude-Session.
- Subir la rama de trabajo (ux) a GitHub después de cada parte, para no perder nada. No tocar main sin preguntar.
