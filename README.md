**English** · [Tiếng Việt](README.vi.md) · [हिन्दी](README.hi.md)

[![My Studio · Android](media/banner.png)](https://ai.nhibk.app)

# My Studio — An AI Agent in the Palm of Your Hand

**Run Python directly on Android. Create professional videos. Generate voiceovers and dub footage with free or paid voices.**

[**Try My Studio on Android**](https://ai.nhibk.app) · [8 quick demos](media/README.md) · [Try a free project](examples/README.md)

**Tide 52 · Can you solve it in five moves?** [See the agent play](demos/tide/README.md) · [Download the game · 10 KB](demos/tide/Tide52.html)

I’ve built an AI Agent for Android that can perform many of the same tasks as an AI Agent running on a PC.

You no longer have to spend hours sitting in front of your computer. With just the phone in your pocket, you can take your AI anywhere, give it a task, and let it handle the work for you.

## v735 · Give your AI Agent a correction without starting over

You’ve attached a quote and asked Codex for a delivery checklist. While it works, a client asks for a shorter version.

> Turn this quote into a delivery checklist. Keep the dates and prices unchanged.

> Actually, make it a three-row table. End with the delivery date.

In **My Studio AI** on Android you can send follow-ups while the task runs. If a message needs to wait, check the queue or remove it without closing the keyboard. The queue holds up to 20 messages.

**Need the same file in a web form?** Ask the agent to select the chat attachment. Check the site, file path and size before approving. A site can read a file as soon as you select it, even before you press Submit.

In a phone test, Codex took three updates in the same turn and returned a table with the requested heading and final line. In a separate test, the browser selected the approved file on a local form. We submitted it separately and checked the bytes against the original.

Chat uses online AI providers only. DeepSeek API is still available. Downloaded speech models still run on your phone for transcripts and captions.

[Get the Android update](https://ai.nhibk.app/?lang=en) · [Release notes](https://ai.nhibk.app/?lang=en#versions)

## v734 · AI Agent checks its work and picks up where you left off

**A client corrects a payment after you’ve finished the invoice.** Can the agent update the balance without losing a row or changing your original? Download [payments.csv](examples/payments.csv), attach it in My Studio and try this:

> How much does the client still owe? List charges and payments separately. Check that all four entries are accounted for, then save the calculation in a new file. Leave the original alone.

Reopen the same chat and ask:

> The bank transfer was ₹4,000. Change only the Transfer entry in a copy, rerun the checks and show me the old and new balances side by side.

**Check the answer:** ₹9,600 in charges minus ₹5,400 paid leaves **₹4,200**. The corrected transfer brings the balance down to **₹3,200**.

The agent can reuse a checked workflow in the same chat and flag changed inputs before continuing. In a larger phone test, it caught a missing row, repaired the output and checked all **12,000 rows** against the source.

- **Browser:** Check the active tab and wait for the expected changes after a click, even when part of the page updates late.
- **Images:** Spot a blank tile or repeated frame in a grid and ask for just the affected area to be fixed.
- **2D video:** With flexible timing and an Android voice, a spoken scene can grow to fit the narration. In a Vietnamese test, the next scene kept its two seconds of silence. When two words sounded similar, the agent used the optional TinyASR tool to check the exported audio and reported both readings.

[Try My Studio on Android](https://ai.nhibk.app/?lang=en) · [What’s new in v734](https://ai.nhibk.app/?lang=en#versions)

## v733 · AI Agent for GPU-accelerated 2D video and dubbing

**Want to see how a shot will look before you edit a whole video?** Try this in My Studio:

> Make a six-second 2D scene in the rain. Move the camera closer, keep the character’s shoes in frame, and check the last frame after exporting.

The agent can check your phone’s GPU and video encoders, track the render and inspect selected frames. On a Realme 1, we exported a **720p, 60 fps** clip in H.265. All **360 frames** decoded, and both shoes stayed visible in the final frame. My Studio uses H.264 by default. You can request H.265 on supported phones.

**What if two people speak at once?** Try this in AI Dubbing Pro:

> Dub this clip in Vietnamese using one Android voice. Keep the original audio, add Vietnamese subtitles and check that the last line stays on screen long enough.

With the speech models installed, My Studio can separate overlapping lines and read them one after the other. On a **21-second test clip**, it dubbed all **6 lines**. The agent extended the last subtitle from **1.37 to 1.70 seconds** without changing the audio. Two lines were shortened, so check the wording if you need a verbatim transcript.

[Try My Studio on Android](https://ai.nhibk.app/?lang=en) · [What’s new in v733](https://ai.nhibk.app/?lang=en#versions)

## v732 · Transcribe a recording without downloading every speech tool

Have a meeting recording and just need a transcript? Start with **Multilingual speech**. For an interview, you can also add voice separation and speaker distinction. Vietnamese refinement is a separate option.

Go to **Settings → AI tool packs → Offline speech**. Check the space required and confirm the download on unmetered Wi-Fi. You can pause and resume. Once verified, the models can transcribe on your phone without a connection. Online AI features still need internet access.

**About 171 MB of speech models are now separate from the Android installer.** [See the release notes](https://ai.nhibk.app/?lang=en#versions).

## v731 · From a CSV to a checked report

> “Find the total value of these orders. Keep rows with zero units, check the total two ways and give me a spreadsheet and a short Word report.”

With v731, you can return to a saved project, see what changed and let the agent check its output before it finishes. In a phone test, a first pass dropped an item with zero stock. The agent found the missing row, fixed its helper and ran the same check again: **6 of 6 rows, total 261**.

Six new optional packs bring the total to **16**. Pick the ones you need in **Settings → AI tool packs**:

- **Developer Pro & Web Developer:** restore files from a checkpoint, build a TypeScript page and test it in separate tabs.
- **Data Science & Document Pro:** compare calculations, chart results and export reports.
- **Android Builder Pro & Creative Pro:** build a test APK from Kotlin without installing it, or render a 3D scene and review the preview.

Supported tasks can continue after you press Home. Android can still suspend background work. [See the v731 release notes](https://ai.nhibk.app/?lang=en#versions).

## v730 · Three tools to try on your phone

In **Settings → AI tool packs**, download only what you need. Here’s what we tried on a Realme 1.

| Ask My Studio | What you get |
|---|---|
| “Transcribe this Vietnamese interview and flag overlapping speech.” | [TinyASR](https://github.com/dkaraush/tinyasr) runs locally after setup. Save TXT, timed SRT subtitles and word timestamps in JSON. |
| “Build a toy rocket from shapes. Show the same scene in two projections.” | Two PNG previews and editable OBJ models with MTL materials. The images below are the actual phone outputs. |
| “Make a tap counter that works offline and package it for testing.” | A single self-contained HTML file packaged as a test APK with a fresh temporary key. It is **not** installed automatically or signed for store release. |

| 2.5D · Orthographic | 3D · Perspective |
|:---:|:---:|
| ![Toy rocket and launchpad](media/v730-rocket-25d.png) | ![Perspective view of the same scene](media/v730-rocket-3d.png) |

**How accurate was it?** Two short Vietnamese test clips included four moments when two voices overlapped. The raw transcripts matched 11 of 12 sentences. Asked to proofread a separate copy, Codex fixed the remaining word. That’s one test, not an accuracy guarantee. Keep the original and check names and timings. Text sent to an AI provider for review leaves your phone.

[The original 10 packs in v730](media/v730-tools.png) · [Release notes](https://ai.nhibk.app/?lang=en#versions)

## Four real tasks, one Android phone

These are recordings from my Realme 1, edited for time. The prompts and results are here so you can try the same tasks.

| [![Can it beat its own game?](demos/tide/Tide52-Realme.gif)](demos/tide/README.md) | [![Can a phone build an Android app?](demos/bento/cover.jpg)](demos/bento/Bento53.mp4) |
|---|---|
| **[▶ 01:16 · Can it beat its own game?](demos/tide/Tide52.mp4)** | **[▶ 01:16 · Can a phone build an Android app?](demos/bento/Bento53.mp4)** |
| I gave the agent the rules, not the route. Watch it build a puzzle and play it in My Studio’s browser. | The agent built a lunch counter APK on Android. I checked the package on a PC, then installed and tested it on the phone. |
| [Play Tide 52](demos/tide/Tide52.html) · [See the five moves](demos/tide/Tide52-Gameplay.mp4) · [Notes](demos/tide/README.md) | [Watch the uncut test](demos/bento/Bento53-Test.mp4) · [Notes](demos/bento/README.md) |

| [![A train ad in two languages](demos/harbor/cover.jpg)](demos/harbor/Harbor54-Story.mp4) | [![Would you take 15% off?](demos/quote/cover.jpg)](demos/quote/Quote51.mp4) |
|---|---|
| **[▶ 01:26 · A train ad in two languages](demos/harbor/Harbor54-Story.mp4)** | **[▶ 01:04 · Would you take 15% off?](demos/quote/Quote51.mp4)** |
| I described three scenes. The agent animated the trip, narrated it in English and dubbed it in Hindi. | A ₹60,000 shoot costs ₹36,000. Can I give the client a discount and still keep a 30% margin? |
| [English film](demos/harbor/Harbor54.mp4) · [Hindi film](demos/harbor/Harbor54HI.mp4) · [Notes](demos/harbor/README.md) | [Try the calculator](demos/quote/Quote51.html) · [Read the prompt](demos/quote/Prompt.txt) |

Watch the phone demos with English, Vietnamese or Hindi subtitles: download this repository as a ZIP, extract it and open [index.html](index.html). On GitHub, use **Download raw file** if a video does not play.

## What can this AI Agent do?

- 🌐 Control a web browser, search the internet, and summarize information.
- 💻 Write code, run Python **directly on your Android device**, and process data.
- 🎮 Create games from your ideas and playtest them in the browser.
- 📱 Help you build Android apps and generate APK files with a compatible build toolchain.
- 🎬 Automatically edit footage, assemble scenes, and export professional videos.
- 🎨 Create 2D animated videos from scripts.
- 🎙️ Generate voiceovers and dub videos using free and paid voice providers.
- 📊 Create Word documents, Excel spreadsheets, PowerPoint presentations, and charts.
- 📂 Manage files and folders much like you would on a PC.
- 🖥️ Build websites and much more.

You can choose from multiple AI providers, including **ChatGPT, the OpenAI API, Gemini, Claude, and DeepSeek**. The available tools depend on the provider and your setup.

## What about a 200 MB video?

I have a 10-minute video that’s over 200 MB. I give the AI access to the local file on my phone and describe how I want it edited.

The AI finds the right tools, analyzes the footage, edits the video, and exports the result. For this workflow, I don’t need to upload the entire video to an AI server.

If a supported tool is missing, the agent can ask me to download it. Once it’s installed, the agent can pick up where it left off without me having to repeat my instructions.

[Watch a separate 413 MB file check](media/local-file/local-file.mp4) · [See a 12-second clip edited down to 8.8 seconds](media/smart-cut/smart-cut.mp4)

> Local file processing does not mean every AI step is offline. Chat requires internet access. Depending on your provider and the tools you choose, prompts, selected frames, text or audio may be sent for processing.

## Why I built it

My goal is to give AI the ability to handle real work from start to finish, turning your instructions into finished results.

I built the first version of this app together with AI in just one month, and I’m still developing and improving it every day.

I named it **My Studio — An AI Agent in the Palm of Your Hand.**

**If you had an AI Agent like this on your phone, what would be the first task you’d give it?**

📲 Try it here: [**https://ai.nhibk.app**](https://ai.nhibk.app)

## Watch the agent at work

| [![Client quote](media/quote/cover.jpg)](media/quote/quote.mp4) | [![Python poster](media/poster/cover.jpg)](media/poster/poster.mp4) | [![Voiceover](media/voiceover/cover.jpg)](media/voiceover/voiceover.mp4) |
|---|---|---|
| [Client quote](media/quote/quote.mp4) | [Python poster](media/poster/poster.mp4) | [Voiceover](media/voiceover/voiceover.mp4) |

[▶ 8 quick demos & subtitles](media/README.md) · EN / VI / HI

## Free projects you can run yourself

Start with [Quote desk](examples/README.md). A client asks for four reels and six thumbnails. What happens to the balance when a second payment arrives? Open the local example, change one number and check the result.

| Collection | What you can try |
|---|---|
| [100 prompts](prompts/README.md) | Ask for a finished file and state how to check it. |
| [30 workflows](workflows/README.md) | Start from sample data. Change one thing. Check the result. |
| [20 Python projects](python/README.md) | Draw a poster, plan a route or shift subtitle cues. |
| [10 HTML games](games/README.md) | Play offline or test an agent with visible controls. |
| [Office & media templates](examples/README.md) | A brief, a pitch, payment data, captions and a printable quote. |

**No app or account needed for the examples.** Download this repository as a ZIP, extract it and open [index.html](index.html) in your browser. GitHub displays HTML as code. The Python examples need Python 3.10+. The independent projects are not My Studio’s internal code.

**About the app:** My Studio is a commercial Android app with a trial. AI accounts or API keys, subscriptions, optional downloads and paid voices may be required for some tasks. Review the terms in the app. [Download from the official website](https://ai.nhibk.app) · [Release history](https://ai.nhibk.app/?lang=en#versions).

[Share a use case or report a bug](CONTRIBUTING.md) · [Privacy and safe reporting](SECURITY.md)

If one of these examples helped you, **star the repository** to find it again.
