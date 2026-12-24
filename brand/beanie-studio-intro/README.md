# "Beanie Studio Presents" intro

The first screen of every Beanie Studio game. The metal hat puts itself together, the name lands, and it fades out. It lasts 3.6 seconds and has no sound.

## Use the live version in a web game
This is the original, not a recording. It is sharp at any screen size and is under 100 KB in total. While the game is still loading, it stays on screen and shows a thin progress line.

1. Copy `hat.js`, `intro.css` and `assets/` into the game, keeping them together.
2. Put this on the page:
```html
<link rel="stylesheet" href="intro/intro.css">
<div id="intro"><canvas role="img" aria-label="Beanie Studio presents"></canvas></div>
<script type="module" src="intro/hat.js"></script>
```
3. Tell it how loading is going, from a module script that comes after `hat.js`:
```js
Hat.load(0.5);      // 0 to 1, as files arrive
Hat.next();         // the game's first screen is ready
await Hat.over;     // the intro is gone: start the game
```

**`Hat.next()` must be called, or the intro never leaves.** Call it when loading fails too, so the player sees the error message.

- A tap, Space or Enter skips the intro, but only after `Hat.next()`.
- `?nosplash` in the address turns it off for testing.
- Players who ask for reduced motion see the finished hat straight away.
- To see it running, serve this folder (`python -m http.server`) and open `demo.html`. It doesn't run from a double-clicked file.

## Use the video anywhere else
For trailers, social posts, or an engine that can't run the live version. All are 60 frames a second, MP4 (H.264), with no sound.

| File in `video/` | Use |
|---|---|
| `beanie-intro-landscape-1920x1080-high.mp4` | Editing, trailers |
| `beanie-intro-landscape-1920x1080-small.mp4` | Web, in a game |
| `beanie-intro-portrait-1080x1920-high.mp4` | Editing, shorts and reels |
| `beanie-intro-portrait-1080x1920-small.mp4` | Phones, in a game |

## Keep it the same in every game
Don't change the hat, name, colours, timing or order. Don't stretch or crop it.

## Rights
The Beanie Studio name, hat and intro are for Beanie Studio projects only. Being in a public repository does not give anyone else permission to use them. The Fredoka font is under the SIL Open Font License: keep `assets/Fredoka-OFL.txt` with it.
