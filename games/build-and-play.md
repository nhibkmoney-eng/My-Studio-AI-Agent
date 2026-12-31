# From an idea to a playable game

[Watch a browser game on Realme 1](../media/browser/browser.mp4) · [Explore 10 standalone games](README.md)

A browser game, a website and an Android APK are different outputs. Here are three starting points. Use an empty project, your own assets and synthetic data.

## 1 · Create a game and ask the agent to play

> Make a one-file HTML game called Crystal Run for my phone. Use three lanes and a visible crystal. For round one put it on the left, then in the middle, then on the left. Display its lane, round and score as plain text. Use three real HTML buttons labeled Left, Middle and Right. Include Restart and a failure state. Do not add autoplay, analytics, external dependencies or hidden controls. Save the file in this project.

> Open the game in My Studio’s browser. Act as a player. Read the visible state before each move and use the browser pointer to press the matching button. Do not read or modify the source, inject moves or call game functions. Play once. Report the visible score. If you cannot open the file or access a control, stop and tell me where it failed.

**What to check:** the pointer chooses Left → Middle → Left, the end state reads 3/3 and a wrong first tap loses. Change the sequence in a new copy to test whether the agent reads the screen rather than repeating the same moves. For a ready-made exercise use [Crystal Run](01-crystal-run.html). If your browser blocks local HTML, use an approved local preview or play it manually without changing your security settings.

## 2 · Build a small app to your brief

> Make a mobile-first quote calculator with fields for reels, thumbnails, unit prices, deposit and payment. Use integer paise for calculations. Show overpayment as credit. Give me an offline HTML prototype first, with a reset button and printable page. Use only fictional data. Test a zero amount, an overpayment and a negative entry. Show your results.

[Compare with Quote desk](../examples/quote-desk.html) · [Expected figures](../examples/README.md)

## 3 · Request an Android test build

> In a new project, check whether compatible JDK, Android SDK, Gradle and build tools are already available. List any missing packages, download size and permissions before installing anything. If the environment supports it, build a minimal offline Android version of the quote calculator. Use a fresh sample application ID. Do not access another project's files, signing keys or account. Generate a debug APK for local testing only. Verify the build result, app ID and requested permissions. Do not install, upload or publish it. If blocked, report the exact missing requirement and preserve the prototype.

A web page does not become an APK by renaming it. Building depends on tool availability, device compatibility and storage. This repository does not contain a compiled app, signing material or the My Studio application source.

## Tiếng Việt · Thử ngay

> Hãy tạo game HTML một tệp có ba làn, mỗi lượt hiện rõ vị trí viên pha lê bằng chữ và có ba nút Trái, Giữa, Phải. Không tự động chơi. Mở game trong trình duyệt My Studio, quan sát trạng thái từng lượt rồi tự dùng chuột bấm đúng nút. Không đọc mã nguồn để tìm đáp án. Báo điểm thật sau ba lượt. Nếu thiếu quyền hoặc không mở được tệp thì nói rõ.

## हिन्दी · ख़ुद आज़माएँ

> एक HTML फ़ाइल में तीन लेन वाला गेम बनाओ। हर राउंड में क्रिस्टल की जगह शब्दों में भी दिखाओ। बाएँ, बीच और दाएँ के लिए अलग बटन रखो। ऑटोप्ले मत जोड़ना। My Studio के ब्राउज़र में गेम खोलो, हर चाल से पहले स्क्रीन पढ़ो और पॉइंटर से सही बटन दबाओ। जवाब के लिए सोर्स कोड मत देखना। तीन राउंड के बाद असली स्कोर बताओ। अगर अनुमति या फ़ाइल के कारण काम रुके तो बताओ।

[Back to My Studio](../README.md)
