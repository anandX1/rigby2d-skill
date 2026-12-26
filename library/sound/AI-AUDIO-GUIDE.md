# Making game audio with AI: licence, prompts, finishing, devices

16 December 2026. Goes with the [slot sound research](SLOT-SOUND-RESEARCH.md). Facts come from the makers' own pages, linked at the end, read on this date. This is a reading of the terms, not legal advice.

## 1. Licence first: this decides the tool

| | Real-money slot allowed? | Notes |
|---|---|---|
| **ElevenLabs** | **Not as the policy reads.** Its Prohibited Use Policy (updated 9 October 2026) bans "Operating or facilitating real-money gambling", and it covers the sounds you create | Needs written permission from ElevenLabs. Separately, the music rights table says "For Individual Use Only" up to the Pro plan, and excludes "Studio Games" on every plan below the top Enterprise one. A game under $500,000 revenue from a company under $1,000,000 counts as an "Indie Game" and is fine on that point |
| **Stable Audio** (Stability AI) | **No gambling clause found** in its Acceptable Use Policy (30 September 2026) or Terms | Commercial use inside games is allowed on every plan, including Free. Its policy does ban manipulative or deceptive techniques, which our own rules also ban |
| **Stable Audio 3 Small**, on our own PC | Same policy, Community License | Free under $1,000,000 yearly revenue, but commercial users must register. The two small models need about 2 GB, so they should fit this PC (GTX 1650, 4 GB). Not tested |
| **Suno** | No gambling clause found in its Terms | Paid plans only for commercial use. Good at songs, weak at single effects |
| **Kenney, CC0 sounds** | Yes | Already used as layers in our drafts |

Check again before every release. Keep a list of which tool made which file.

## 2. Which job goes to which kind of tool

- **Music:** AI music model, with our own draft loop uploaded as the guide. A prompt alone cannot hold our four-note hook.
- **Big one-off sounds** (bonus fanfare, banner, bomb): AI effects.
- **Very short, very frequent sounds** (landing, tick, buttons): recorded CC0 samples or our own synthesis. AI models are weak under half a second, and we need exact pitch there.
- **Chimes and chain notes:** our own synthesis. They must be in tune with the music to the cent.

## 3. Prompting

### Effects
1. **Name four things: the object, the action, the room, the microphone.** "A wooden rubber stamp hits inked paper, dead room, close microphone."
2. **Describe an action and a place, not a category.** "Win sound" gives the average of everything.
3. **One sound per prompt.** Make the parts alone and layer them. Both makers recommend this or note that long sequences and exact counts are not reliable.
4. **Say what must be absent:** no music, no voice, no echo.
5. **ElevenLabs:** 450 characters at most. Four results per press. Choose SFX v3; v2 is being removed on 1 March 2027. Prompt influence starts at 30%: use 50-70% for real objects and 30-40% for fantasy sounds. Download WAV (48 kHz).
6. **Stable Audio:** start with `TrackType: SFX`. It learned from Freesound descriptions, so write like a careful recordist. Set a short duration.

### Music
1. **Always decide five things:** genre, mood, instruments, tempo, era. Whatever is left open comes out average.
2. **Use studio words**: close-mic'd, bone-dry, tape saturation, plate reverb. They really change the result.
3. **State tempo and key as numbers.** Both hold tempo well enough to layer.
4. **For loops, forbid things:** no intro, no ending, no fade, no vocals, no crash cymbals.
5. **Upload our own draft as the guide.** ElevenLabs calls it Audio Reference (about 30 s; it copies the feel, not the notes). Stable Audio calls it audio-to-audio, and it stays close to the actual music when the input strength is high.
6. **Never name an artist, song, label or game.** ElevenLabs forbids it and it is bad practice anywhere.
7. **ElevenLabs:** choose Music v2.5; v1 is being removed on 31 January 2027.
8. **Stable Audio:** start with `TrackType: Music, VocalType: Instrumental`.

### Choosing a take
Listen three times: once for character, once at very low volume, once ten times in a row. Reject anything with a late start, voices, hiss or a wrong note. If four takes fail, change the prompt, not the number of tries.

## 4. Finishing, done by our tool

Drop a take in `audio/raw/<name>.wav` and run `python audio/make_draft.py <name>`. In order:

1. Moves a tail that was generated before the hit back behind it (common on our earlier games).
2. Cuts to the exact start, so the sound meets its picture.
3. Removes rumble under 30 Hz. Softens fizz above 7 kHz and glare at 2.5-5.5 kHz if there is too much.
4. Gives deep hits a body at 330-1500 Hz so small speakers can play them.
5. Makes bass mono under 120 Hz.
6. Sets the level planned for that sound, with a soft limit below -1 dB.
7. Music: finds the beat, cuts exactly 16 bars, fits them to 30.000 s, hides the seam.
8. Packs as OGG and MP3 and keeps a clean WAV.

## 5. Headphones and speakers

There is no reliable way for a web game to know what the player listens on. So the aim is **one mix that survives everything**, plus a small adjustment on phones.

`python audio/check_devices.py` plays each sound through models of five listening situations:

| Model | What it does | What can go wrong |
|---|---|---|
| Phone speaker | Nothing under 400 Hz, one channel | Deep hits vanish |
| Laptop | Nothing under 200 Hz | Bass line thins out |
| Bluetooth speaker | One channel, some bass | Wide stereo sounds cancel |
| Cheap earbuds | Boosted 2.5-6 kHz | Coins and bells turn sharp |
| Headphones | Everything | Clicks and hard panning become annoying |

These are filter models, good for finding faults. Final approval needs real ears on a real phone, a laptop and earbuds.

**In the player:** phones get less deep bass and 2 dB more level, sounds never pan more than 60% to a side, and a limiter sits on the output.

**What we cannot fix:** Bluetooth headphones add a delay, and an iPhone's silent switch can mute web games.

## Sources

[ElevenLabs use policy](https://elevenlabs.io/use-policy) · [music terms](https://elevenlabs.io/music-terms) · [effects guide](https://elevenlabs.io/docs/overview/capabilities/sound-effects) · [music prompting](https://elevenlabs.io/docs/overview/capabilities/music/best-practices) · [Stable Audio commercial use](https://kb.stability.ai/knowledge-base/stable-audio-commerical-and-usage-licensing) · [Stability use policy](https://stability.ai/use-policy) · [Stable Audio 3 prompting](https://github.com/Stability-AI/stable-audio-3/blob/main/docs/guides/prompting.md) · [Stable Audio 3 models](https://github.com/Stability-AI/stable-audio-3) · [Suno terms](https://suno.com/terms)
