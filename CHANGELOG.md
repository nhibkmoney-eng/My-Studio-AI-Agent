# My Studio · Android

[Official release history](https://ai.nhibk.app/?lang=en#versions)

## v735 · 2 January 2027

- **My Studio AI** is the new app name on Android. Install the update over My Studio, without clearing app data.
- **AI Agent chat:** Send new instructions to a running Codex task. Review up to 20 waiting messages and remove a queued message while the keyboard is open.
- **Browser:** Use a chat attachment in a file input. Review the destination and file details before approving. A website may read selected files immediately. Submission is a separate action in the demo.
- **Providers:** Chat is online only. DeepSeek API remains available. A chat with an unavailable provider requires an explicit provider choice and confirmation before continuing. Downloaded speech recognition models are unaffected.

[Android release notes](https://ai.nhibk.app/?lang=en#versions)

## v734 · 2 January 2027

- **AI Agent project memory:** Return to a saved chat, check whether inputs changed and continue from a checkpoint. Reuse a verified workflow with new files in that chat.
- **Data checks and repair:** Define the expected row count, columns and calculations. The agent can flag a mismatch, fix the output and check it again without overwriting the source.
- **Local file checks:** Inspect images, audio, 3D models, text, CSV files and subtitles. For image grids, compare blank or repeated tiles and verify which areas changed after an edit.
- **Browser:** Confirm the intended tab and wait for multiple page changes after a click. In a two-tab test, the agent clicked once, waited for the delayed result and caught a check aimed at the wrong tab.
- **2D narration:** Estimate Vietnamese speech duration before rendering. Fixed timing flags lines that do not fit. Flexible timing with Android voices can extend the speaking scene based on the actual audio without shortening the next scene.
- **Speech review:** Keep the first transcript separate from the original script. With TinyASR installed and permission to run it, the agent can cross-check uncertain Vietnamese words in a short local export. Review conflicting readings before publishing captions.
- [Update My Studio on Android](https://ai.nhibk.app/?lang=en#versions) without uninstalling the app or clearing your data.

## v733 · 2 January 2027

- **GPU-accelerated 2D video:** AI Agent can check device capabilities, add camera moves and effects such as rain, follow render progress and review selected frames. H.264 is the default. H.265 and frame rates up to 60 fps depend on hardware support.
- **AI Dubbing Pro:** with the speech models installed, overlapping dialogue can be separated and narrated in sequence by one Android voice. Timing takes nearby pauses into account so a line has room to finish.
- **Subtitle review:** on a 21-second Vietnamese test clip, the agent extended the final subtitle, exported a separate copy and compared the two versions. The audio stayed identical. Review wording as well as timing: two of the six lines were paraphrased.
- **Smaller installer:** the two sample videos now download on first use and stay on the phone for replay. The signed installer is about 26 MB smaller than v732.
- [Update My Studio on Android](https://ai.nhibk.app/?lang=en#versions) without uninstalling the app or clearing your data.

## v732 · 1 January 2027

- The signed Android installer is now about 351 MB. About 171 MB of compressed speech models are delivered separately.
- Choose multilingual transcription, voice separation and speaker distinction, or Vietnamese refinement in **Settings → AI tool packs → Offline speech**. The app shows the storage needed before downloading.
- Pause and resume model downloads on unmetered Wi-Fi. Files are checked before use. Local recognition works offline after setup; online AI still requires a connection.
- Improved first-run guidance and a smaller offline preview video. [Update in place](https://ai.nhibk.app/?lang=en#versions) without uninstalling My Studio or clearing app data.

## v731 · 1 January 2027

- Resume a saved project with its file references, task list and checkpoints.
- Run and monitor terminal jobs, compare changes and restore files from a checkpoint.
- Six optional packs: Developer Pro, Web Developer, Data Science, Document Pro, Android Builder Pro and Creative Pro. **16 packs** in total.
- Test local pages in separate browser tabs. Build Kotlin test APKs without installing them automatically.
- Check saved outputs, repair a helper and rerun the failed check. Visual review is for selected previews.
- Background processing: on a Realme 1, a six-batch test completed 12,000 rows after pressing Home. The CPU lock was released when work finished. This is not a guarantee against Android stopping a task.

[Get My Studio for Android](https://ai.nhibk.app/?lang=en) · [Release history](https://ai.nhibk.app/?lang=en#versions)

## v730 · 1 January 2027

- Three optional tool packs: local TinyASR transcription, geometric scenes in 2.5D and 3D, and offline single-file HTML to test APK.
- Two-voice overlap detection preserves source timestamps. Review transcripts before publishing.
- [Realme 1 examples and test results](README.md#v730--three-tools-to-try-on-your-phone).

## Demo collection

- Added four Realme 1 recordings with subtitles in English, Vietnamese and Hindi. [Watch and try them](README.md).
- Added the playable Tide 52 puzzle, Quote 51 calculator, a separate app test and both language editions of the train ad. No APK or internal app code is distributed here.

## v728 · 31 December 2026

- AI Director Pro suggests a story across multiple clips. Find scene highlights and review an assembled rough cut.
- Use project B-roll, keep original audio and preview automatic reframing.
- Group dialogue by speaker, review Vietnamese captions and flag uncertain overlapping speech.
- Balance levels, fade a separate music track at the end, and use a more compact offline installer.

The Android app is distributed separately. This repository contains teaching examples and demos, not the app build.
