# SoundWave

DAW minimalista y colección de plugins VST3 propios. Código abierto bajo GPLv3.

**Beta 0.9** · Windows · macOS (Apple Silicon e Intel) · Linux (Ubuntu/Debian, .deb)

## Descargar
Página de descargas: https://github.com/leandrovalleg/soundwave/releases/tag/latest

| Sistema | Archivo |
|---|---|
| Windows | [SoundWave-Setup.exe](https://github.com/leandrovalleg/soundwave/releases/download/latest/SoundWave-Setup.exe): instala la app, los 17 plugins VST3 y el acceso directo |
| Mac M1–M5 | [SoundWave-Mac-AppleSilicon.dmg](https://github.com/leandrovalleg/soundwave/releases/download/latest/SoundWave-Mac-AppleSilicon.dmg) |
| Mac Intel | [SoundWave-Mac-Intel.dmg](https://github.com/leandrovalleg/soundwave/releases/download/latest/SoundWave-Mac-Intel.dmg) (sin exportar MP3 por ahora) |
| Linux (Ubuntu 22.04+, Debian 12+) | [SoundWave-Linux.deb](https://github.com/leandrovalleg/soundwave/releases/download/latest/SoundWave-Linux.deb): `sudo apt install ./SoundWave-Linux.deb` (app, plugins en `/usr/lib/vst3` y abre los .swd con doble clic) |
| Manual | [SoundWave-Manual.pdf](https://github.com/leandrovalleg/soundwave/releases/download/latest/SoundWave-Manual.pdf) |

En Mac: arrastra SoundWave a Aplicaciones y la primera vez ábrelo con clic derecho → Abrir (la app no está firmada por Apple).
Los plugins van dentro de la app; para usarlos en otros DAW copia `Plugins/VST3` y `Plugins/AU` del .dmg a `~/Library/Audio/Plug-Ins`.

## Qué tiene
- Pistas de audio y MIDI, grabación, piano roll, clips con cortar/duplicar/recortar.
- Vista TIMELINE y vista GRID para lanzar clips en directo (Tab).
- Retornos A (reverb) y B (delay), y hasta H si añades más, con envíos en cada pista.
- Librería de samples y plugins con buscador y filtros; arrastra a una pista.
- Cadena de plugins por pista (reordenar arrastrando), hosting de VST3 (y AU en Mac).
- Exportar a WAV o MP3. Tour de bienvenida y manual en PDF.

## Contenido
- `app/` — la app: TIMELINE y GRID (Tab), navegador de librerías, plugins VST3, exportar WAV/MP3, ajustes de audio.
- `plugins/` — Prism (EQ), Squeeze (compresor), Flux (EQ dinámico), Glow (válvula), Wall (limitador), Gate,
  Space (reverb), Room (convolución), Echo (delay), Swirl (chorus), Jet (flanger), Orbit (phaser),
  Sway (auto-pan), Crush (bitcrusher), Tune (afinación), Tide (sinte wavetable).
- `plugins/SWDesign.h` — sistema de diseño compartido. `docs/app-spec.md` — especificación.

## Compilar
```
git clone --recursive https://github.com/leandrovalleg/soundwave
cmake -B build && cmake --build build --config Release
cmake -S app -B app/build && cmake --build app/build --config Release
```

## Licencias
SoundWave: GPLv3. JUCE (AGPLv3), Tracktion Engine (GPLv3), Doto y Space Mono (OFL), LAME (LGPL).
