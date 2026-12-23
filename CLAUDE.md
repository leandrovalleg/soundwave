# SoundWave: reglas de diseño

- Bordes: todo redondeado, siempre. Ningún menú, desplegable, ventana o resaltado puede dejar esquinas cuadradas, quedar pegado al borde ni dejar ver lo que hay debajo por las esquinas.
- Acento rojo #d71921.
- Una sola app, sin modo rápido. Aspecto al estilo Logic (maqueta aprobada): blanco por defecto y oscuro como alternativa, superficies planas, paneles blancos redondeados sobre fondo gris.
- Cada pista tiene un color vivo; los clips llevan una franja del color con el nombre y el cuerpo en un tono más claro. Notas, ondas, mezclador y escenas usan el color de la pista.
- Iconos: los de transporte (reproducir, parar, grabar, loop) son formas sólidas redondeadas; el resto, de puntos.
- Números de las pantallas (posición, BPM, tono, loop) en IBM Plex Mono Light, nada de píxeles. Títulos con la letra de puntos (Doto).
- Nada de neumorfismo, cristal, brillos (glow), relieve ni colores distintos por tipo de plugin.
- Formas de onda: las de siempre.
- Antes de un cambio visual grande, enseñar una vista previa con capturas de la app o HTML renderizado. No usar el lienzo de diseño.
- Probar en 1366×768 y 1920×1040, con tema claro y oscuro.
- Commits a nombre del usuario, sin líneas Co-Authored-By ni Claude-Session.
- Subir la rama de trabajo (ux) a GitHub después de cada parte, para no perder nada. No tocar main sin preguntar.
