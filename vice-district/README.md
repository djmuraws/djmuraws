# Vice District — CARLA Downtown

An original open-world browser driving and action prototype using the CARLA Town10HD city environment. This is separate from the historical Bay City game.

![Downtown asset preview](preview.jpg)

## Run locally

Clone or download this repository, then run:

```sh
cd vice-district
python3 -m http.server 8080
```

Open http://localhost:8080/ in a modern WebGL browser. The game loads about 38 MB of compressed 3D assets. The asset parts must remain together in the assets folder. The browser needs support for DecompressionStream and WebGL. Desktop keyboard controls and on-screen touch controls are included.

## Structure

- index.html: game, rendering engine and UI.
- assets/: gzip-compressed glTF city and vehicle models, split into transport-friendly parts.
- preview.jpg: city asset preview.

## Third-party attribution

City and vehicle models: CARLA Simulator contributors, [CARLA](https://github.com/carla-simulator/carla), version 0.9.16, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). glTF conversion source: [ThreeMojo CARLA asset manifest](https://github.com/SethKitchen/ThreeMojo/blob/main/assets/carla/manifest.json). Models were converted, optimized, compressed and split for browser loading. Three.js r128 and GLTFLoader are MIT-licensed; see the included source and [upstream license](https://github.com/mrdoob/three.js/blob/r128/LICENSE). The game is not associated with Rockstar Games or CARLA.

This repository contains the prototype, not a separately deployed GitHub Pages site. Performance and gameplay need further device testing.
