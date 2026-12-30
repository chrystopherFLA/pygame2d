# Pygame 2D Engine From Scratch

A 2D game engine and action-platformer built from the ground up in Python using **Pygame-CE**.

The goal of this project is to build core computer science and game engineering systems from scratch—without relying on high-level physics engines or pre-built frameworks—while serving as a custom canvas for original character illustrations and comic-style art.

## Engineering Roadmap & Milestones

- [x] **Milestone 0 & 0.5 — Core Game Loop & Rendering:** Event queue handling, double-buffered rendering (`flip`), fixed-FPS clock, and decoupled `Vector2` / `Rect` synchronization.
- [x] **Milestone 1 — Frame-Independent Sub-Pixel Movement:** Delta-time (`dt`) physics, Euclidean vector normalization for uniform 8-directional speed, and screen-boundary clamping.
- [x] **Milestone 2 — Axis-Separated AABB Collisions:** Custom Axis-Aligned Bounding Box overlap detection and X/Y sweep resolution to prevent corner snagging.
- [ ] **Milestone 3 — Kinematics & Platformer Physics:** Euler integration for gravity, terminal velocity, variable jump height, and coyote time.
- [ ] **Milestone 4 — Finite State Machine:** Polymorphic `State` and `StateMachine` architecture (`Idle`, `Run`, `Jump`, `Fall`, `Attack`) decoupled from rendering.
- [ ] **Milestone 5 — 2D Camera & Coordinate Spaces:** World-to-screen coordinate transformations using linear interpolation (`lerp`) and camera deadzones.
- [ ] **Milestone 6 — Data-Driven Levels & Animation Pipeline:** External `.json` level/cutscene definitions and frame-based sprite animation controllers.

## Tech Stack

- **Language:** Python 3.x
- **Library:** [Pygame-CE](https://pyga.me) (Community Edition)
- **Environment Manager:** [uv](https://astral.sh)

## How to Run Locally

Requires Python 3.12+ and [`uv`](https://astral.sh).

```bash
git clone https://github.com/chrystopherFLA/pygame2d.git
cd pygame2d
uv run main.py
```

## License

- **Source Code:** Licensed under the [MIT License](LICENSE).
- **Artwork & Visual Assets:** All original character illustrations, sprites, and comic assets are copyright of the author. All rights reserved.
