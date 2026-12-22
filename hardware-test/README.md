# hardware-test — plugins como aparatos físicos

Prueba de diseño: cada plugin de SoundWave como un instrumento de hardware hiperrealista (Blender) y su UI en JUCE construida a partir de esos renders.

- `pulse3.py`: modelo de PULSE en Blender (bpy). Uso: `python pulse3.py -- alu front|hero|macro|layer_bg|layer_pressed MUESTRAS PORCENTAJE`.
- `PulseHW/`: VST3/Standalone de prueba (motor de Pulse sin tocar + UI por capas). Se compila con `cmake -B build -G Ninja && ninja -C build`.
- `out/`: renders y las capas que usa el plugin (`layer_bg.png`, `layer_pressed.png`, a 2x).
- `plan.py` / `proto.py`: plano vectorial y prototipo HTML de la pantalla animada.

Blender: `uv venv -p 3.11 .venv && uv pip install -p .venv bpy`.
