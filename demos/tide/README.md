[English](README.md) · [Tiếng Việt](README.vi.md) · [हिन्दी](README.hi.md)

# Can an Android AI agent beat its own game?

I asked [My Studio](https://ai.nhibk.app) to build a pocket-size submarine puzzle. Then I handed it the controls. The agent had to collect a pearl, avoid the lava and dock in just five moves. I never gave it the route.

**Watch the purple pointer. It’s the agent, not autoplay.**

[![Tide 52 — five moves to get home](Tide52-Realme.gif)](Tide52-Gameplay.mp4)

*First round at normal speed. The right panel is a close-up of the same phone screen.*

[Play by hand · 10 KB HTML](Tide52.html) · [My Studio](../../README.md)

[Watch the build and playtest · 1:16](Tide52.mp4) · [Gameplay only · 0:42](Tide52-Gameplay.mp4) · [The three prompts](Prompts.txt)

## Try to beat it

1. Download [Tide52.html](Tide52.html) and open the file in a browser. No install, sign-in or network is needed to play by hand.
2. Tap the arrows to collect the pearl, then reach the dock. Even if the dock is right next to you, a visit without the pearl does not count.
3. **Retry** keeps the board. **New map** deals another puzzle. Can you solve it in five moves?

## What happened on the phone?

Watch the purple pointer. It belongs to My Studio's browser agent, not to the HTML game. The agent read each new board and pressed the controls. The operator started the tasks and switched views, but did not steer. My Studio used a temporary loopback address on the phone to open the game.

<details><summary>Spoilers: the two routes in the video</summary>

- First dive: Up → Right → Up → Down → Down.
- Second dive: Right → Right → Up → Down → Left.

Both runs ended with **Pearl delivered!** The second run includes the agent pressing **New map**. Your board may differ.
</details>

The English walkthrough is narrated by AI. Waiting during creation and loading was shortened. The silent gameplay cut pairs the browser view and a close-up from the same Realme 1 recording at normal speed. There is one cut between rounds. There is no built-in autoplay. The downloadable game is the exact file used in both rounds.

The example is a small HTML game, not the source code of My Studio. The two recorded rounds are demonstrations, not a claim that the agent wins every game.

**SRT** · [English](Tide52.en.srt) · [Tiếng Việt](Tide52.vi.srt) · [हिन्दी](Tide52.hi.srt)
