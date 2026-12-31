[English](README.md) · [Tiếng Việt](README.vi.md) · [हिन्दी](README.hi.md)

# Can my phone build an app for a lunch stall?

I gave [My Studio](https://ai.nhibk.app) two prices and a problem: a stray tap at lunchtime should not mean entering the whole order again.

[![Bento 53 on Android: from a prompt to an installed app](cover.jpg)](Bento53.mp4)

**[Watch the story · 1:16](Bento53.mp4)** · [Uncut order test · 0:32](Bento53-Test.mp4) · [Read the prompt](Prompt.txt)

## What was built on the phone?

In My Studio's Demo Lab, the AI agent wrote a small Java app called **Bento 53**, built and signed a test APK using local Android tools and returned a ZIP with the source. Once installed, Bento 53 runs as a separate Android app outside the chat. The phone had the build tools available beforehand.

On a PC I inspected the sample, verified the signature and checked that the app requested no permissions. I installed it with ADB as a separate application, then used ADB to operate the app on the same phone. The agent did not install the APK or control the test taps.

## Try the order

| Test | What the phone showed |
| --- | --- |
| Tap rice twice | Rs 120 → Rs 240 |
| Add one tea | 3 items · Rs 270 |
| Tap tea again by mistake | 4 items · Rs 300 |
| Undo | Only the extra tea was removed · Rs 270 |
| Stop the app process and reopen it | 2 rice, 1 tea · Rs 270 |

The second video shows the order and restart at normal speed. Both panels are crops of the same continuous recording. The narrated version shortens waiting time and highlights taps. English AI narration. [English captions](Bento53.en.srt) · [Vietnamese](Bento53.vi.srt) · [Hindi](Bento53.hi.srt)

This is a demonstration, not a production point-of-sale app. The sample order is stored locally. This does not mean the AI conversation is offline. This media kit contains no APK, signing material or app source code.
