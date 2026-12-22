# A Light Below

A 3D deep-sea game that runs in the browser. You are an anglerfish. A giant squid takes your whale-skeleton home and scatters your three friends. Free each one on the way down, hide from the squid, outrun it, then win your home back.

**[Play it](https://naomiboruchowicz.github.io/a-light-below/)**

![Four anglerfish above a glowing whale skeleton as a giant squid attacks](cover.jpg)

## Controls

| | Mouse and keys | Touch | Controller |
|---|---|---|---|
| Swim | Move the mouse, or arrow keys / WASD | Drag | Left stick |
| Flare | Click or F | Flare button | A |
| Go dark | Space | Go dark button | B |
| Dash | Shift | Dash button | Right trigger |

## How it is made

One HTML file, built with Three.js. The fish, the squid and the skeleton are generated in code; there are no 3D model files. The only image in the game is the loading picture, which is a render of the same fish.

`python3 tools/real.py` rebuilds `index.html` from `v4.html` and the files in `tools/`.
