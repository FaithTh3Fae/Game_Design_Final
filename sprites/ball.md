# bat.aseprite
**Image Size:** 128x64

**Frame Size:** 32x32

**Number of Animations:** 2

**Animations:**
- falling - row 0 - 4 frames
- landing - row 1 - 4 frames
- Idle - row 2 - 1 frame

**Code Example:**
```python
# Note: fps is set to 5 below; adjust as needed
ball_falling = Sprite("ball", frame_width=32, frame_height=32, row=0, frames=4, fps=2, loop=False)
ball_landing = Sprite("ball", frame_width=32, frame_height=32, row=1, frames=4, fps=2, loop=False)
ball_idle = Sprite("ball", frame_width=32, frame_height=32, spacing=1, row=2, frames=1, fps=1, loop=False)

# Define the Actor
ball = Actor(ball_idle)
```
