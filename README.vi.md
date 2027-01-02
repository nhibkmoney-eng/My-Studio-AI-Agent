[English](README.md) · **Tiếng Việt** · [हिन्दी](README.hi.md)

[![My Studio · Android](media/banner.png)](https://ai.nhibk.app)

# My Studio — AI Agent trong lòng bàn tay bạn

**Chạy Python trực tiếp trên Android. Dựng video chuyên nghiệp. Tạo giọng đọc và lồng tiếng với các lựa chọn miễn phí hoặc trả phí.**

[**Dùng thử trên Android**](https://ai.nhibk.app/?lang=vi) · [8 video ngắn](media/README.md) · [Thử dự án miễn phí](examples/README.md)

**Tide 52 · Bạn có thể thắng trong 5 nước không?** [Xem AI chơi](demos/tide/README.vi.md) · [Tải trò chơi · 10 KB](demos/tide/Tide52.html)

Mình đã xây dựng một AI Agent cho Android có thể làm nhiều công việc giống như một AI Agent trên máy tính.

Bạn không còn phải ngồi hàng giờ trước máy tính. Chỉ với chiếc điện thoại trong túi, bạn có thể mang AI theo mình đến bất cứ đâu, giao việc cho nó và để nó thực hiện giúp bạn.

## v735 · Đổi yêu cầu cho AI Agent mà không cần làm lại từ đầu

Bạn đã đính kèm báo giá và nhờ Codex lập danh sách giao hàng. Trong lúc AI làm, khách muốn bản ngắn hơn.

> Lập danh sách kiểm tra giao hàng từ báo giá này. Giữ nguyên ngày và đơn giá.

> Rút gọn thành bảng ba dòng nhé. Ghi ngày giao hàng ở cuối.

Trên Android, **My Studio AI** cho phép bạn gửi thêm chỉ dẫn khi AI đang làm. Nếu tin phải chờ, bạn có thể xem hàng đợi tối đa 20 tin và bỏ tin không cần thiết ngay cả khi bàn phím đang mở.

**Cần dùng tệp đó trên một biểu mẫu web?** Nhờ AI chọn tệp đã đính kèm. Kiểm tra địa chỉ trang, đường dẫn và dung lượng trước khi duyệt. Trang web có thể đọc tệp ngay khi bạn cho phép chọn, kể cả khi chưa bấm gửi.

Trong bài thử trên điện thoại, Codex nhận ba chỉ dẫn trong cùng một lượt, trả về đúng bảng, tiêu đề và dòng kết. Ở bài thử riêng trên biểu mẫu cục bộ, Browser chọn đúng tệp đã duyệt. Chúng tôi bấm gửi riêng và đối chiếu từng byte với tệp gốc.

Chat chỉ dùng AI trực tuyến, vẫn hỗ trợ DeepSeek API. Các mô hình nhận giọng đã tải vẫn chạy trên điện thoại để chép lời và làm phụ đề.

[Tải bản cập nhật Android](https://ai.nhibk.app/?lang=vi) · [Lịch sử phiên bản](https://ai.nhibk.app/?lang=vi#versions)

## v734 · AI Agent tự kiểm tra kết quả và tiếp tục việc đang làm dở

**Bạn vừa tính xong công nợ thì khách báo nhầm số tiền đã chuyển.** AI có thể tính lại mà không bỏ sót giao dịch hay sửa tệp gốc không? Tải [payments.csv](examples/payments.csv), đính kèm vào My Studio rồi thử:

> Khách còn nợ mình bao nhiêu? Tách riêng các khoản phải thu và các khoản đã thanh toán. Kiểm tra đủ bốn dòng rồi lưu phép tính vào tệp mới. Giữ nguyên bản gốc.

Mở lại cuộc trò chuyện đó và nhắn tiếp:

> Khách thực ra đã chuyển ₹4.000. Chỉ sửa dòng Transfer trên một bản sao, kiểm tra lại như lần trước và đặt hai số dư cũ, mới cạnh nhau để mình so sánh.

**Kết quả để bạn đối chiếu:** Tổng phải thu ₹9.600, khách đã trả ₹5.400, còn nợ **₹4.200**. Sau khi sửa khoản chuyển tiền, khách còn nợ **₹3.200**.

AI có thể dùng lại quy trình đã kiểm tra trong cùng cuộc trò chuyện và báo khi tệp đầu vào thay đổi. Trong một lần thử với bảng lớn trên điện thoại, AI phát hiện thiếu một dòng, sửa tệp kết quả rồi đối chiếu đủ **12.000 dòng** với bản gốc.

- **Trình duyệt:** AI kiểm tra đúng tab và chờ đủ dấu hiệu xác nhận sau khi bấm, kể cả khi một phần trang cập nhật chậm.
- **Hình ảnh:** AI có thể tìm ô trống hoặc khung hình lặp trong lưới ảnh. Bạn có thể yêu cầu chỉ sửa vùng bị lỗi.
- **Video 2D:** Khi bật căn thời lượng linh hoạt và dùng giọng Android, cảnh có lời có thể tự kéo dài để đọc hết câu. Trong bài thử tiếng Việt, cảnh sau vẫn giữ đúng hai giây im lặng. Khi nghe nhầm “dựng” thành “dẫn”, AI tự dùng công cụ TinyASR đã cài để nghe lại tệp xuất và báo cả hai cách nhận dạng.

[Dùng thử My Studio trên Android](https://ai.nhibk.app/?lang=vi) · [Có gì mới trong v734?](https://ai.nhibk.app/?lang=vi#versions)

## v733 · AI Agent dựng video 2D bằng GPU và lồng tiếng

**Muốn xem thử một cảnh trước khi dựng cả video?** Bạn có thể giao việc cho My Studio như sau:

> Dựng một cảnh 2D dài 6 giây dưới mưa. Đưa máy quay lại gần nhưng vẫn giữ trọn đôi giày của nhân vật trong hình. Xuất video rồi kiểm tra khung hình cuối.

AI có thể kiểm tra GPU và bộ mã hóa của điện thoại, theo dõi quá trình dựng và xem lại một số khung hình. Trên Realme 1, mình đã xuất video H.265 ở **720p, 60 khung hình/giây**. Cả **360 khung hình** đều giải mã được, khung cuối vẫn thấy trọn đôi giày. My Studio mặc định dùng H.264. Bạn có thể yêu cầu H.265 nếu máy hỗ trợ.

**Hai người nói cùng lúc thì sao?** Hãy thử trong AI Dubbing Pro:

> Lồng tiếng Việt cho video này bằng một giọng Android. Giữ âm thanh gốc, thêm phụ đề tiếng Việt và kiểm tra xem câu cuối có hiện đủ lâu để đọc không.

Khi đã cài các mô hình nhận giọng, My Studio có thể tách các câu nói chồng nhau để một giọng đọc lần lượt. Với **video thử nghiệm dài 21 giây**, ứng dụng đã lồng đủ **6 câu**. AI kéo dài thời gian hiển thị phụ đề cuối từ **1,37 lên 1,70 giây** mà không đổi âm thanh. Hai câu được rút gọn, nên bạn nhớ kiểm tra lại nếu cần giữ nguyên từng chữ.

[Dùng thử My Studio trên Android](https://ai.nhibk.app/?lang=vi) · [Có gì mới trong v733?](https://ai.nhibk.app/?lang=vi#versions)

## v732 · Chuyển bản ghi thành chữ mà không cần tải hết công cụ giọng nói

Bạn chỉ cần chép lời một cuộc họp? Hãy bắt đầu với **Đa ngôn ngữ**. Nếu đang làm phỏng vấn, bạn có thể tải thêm phần tách giọng và phân biệt người nói. Phần tinh chỉnh tiếng Việt cũng có thể tải riêng.

Vào **Cài đặt → Gói công cụ AI → Nhận giọng ngoại tuyến**. Kiểm tra dung lượng rồi xác nhận tải qua Wi-Fi không giới hạn dữ liệu. Bạn có thể tạm dừng rồi tải tiếp. Sau khi xác minh, mô hình có thể chuyển giọng nói thành chữ ngay trên điện thoại khi không có mạng. Các tính năng AI trực tuyến vẫn cần Internet.

**Khoảng 171 MB mô hình giọng nói đã được tách khỏi bộ cài Android.** [Xem lịch sử phiên bản](https://ai.nhibk.app/?lang=vi#versions).

## v731 · Từ bảng đơn hàng đến báo cáo đã đối chiếu

> “Tính tổng giá trị đơn hàng. Giữ cả dòng có số lượng bằng 0, kiểm tra tổng bằng hai cách rồi xuất bảng tính và một báo cáo Word ngắn.”

Mở lại dự án đã lưu để xem tiến độ và cho AI kiểm tra đầu ra trước khi hoàn tất. Trong một bài thử trên điện thoại, công cụ do AI viết ban đầu bỏ sót một mặt hàng hết kho. AI phát hiện thiếu dòng, sửa công cụ rồi chạy lại cùng phép thử: **đủ 6/6 dòng, tổng 261**.

Có thêm sáu nhóm tùy chọn, nâng tổng số lên **16**. Chọn nhóm cần dùng trong **Cài đặt → Gói công cụ AI**:

- **Developer Pro và Web Developer:** khôi phục tệp từ mốc đã lưu, dựng trang TypeScript và thử trên các tab riêng.
- **Data Science và Document Pro:** đối chiếu phép tính, vẽ biểu đồ và xuất báo cáo.
- **Android Builder Pro và Creative Pro:** tạo APK thử nghiệm từ Kotlin mà không tự cài, hoặc dựng cảnh 3D và kiểm tra ảnh xem trước.

Tác vụ được hỗ trợ có thể tiếp tục khi bạn về màn hình chính, trong giới hạn chạy nền của Android. [Xem lịch sử v731](https://ai.nhibk.app/?lang=vi#versions).

## v730 · Ba nhóm công cụ mới trên điện thoại

Vào **Cài đặt → Gói công cụ AI**, chọn nhóm cần tải. Đây là kết quả thử thật trên Realme 1.

| Thử yêu cầu | Kết quả |
|---|---|
| “Chép lời phỏng vấn tiếng Việt, đánh dấu chỗ hai người nói cùng lúc.” | [TinyASR](https://github.com/dkaraush/tinyasr) chạy trên máy sau khi tải mô hình. Nhận văn bản TXT, phụ đề SRT và thời gian từng từ trong JSON. |
| “Dựng tên lửa đồ chơi từ hình khối rồi cho mình xem theo hai góc chiếu.” | Hai ảnh PNG bên dưới và mô hình OBJ kèm vật liệu MTL. |
| “Tạo bộ đếm lượt chạm dùng ngoại tuyến, đóng gói để thử.” | Một tệp HTML độc lập được đóng thành APK thử bằng khóa tạm riêng. Không tự cài, không dùng để phát hành lên cửa hàng. |

| 2.5D · Chiếu song song | 3D · Phối cảnh |
|:---:|:---:|
| ![Tên lửa trên bệ phóng](media/v730-rocket-25d.png) | ![Cùng cảnh ở góc nhìn phối cảnh](media/v730-rocket-3d.png) |

**Kết quả nhận giọng:** Hai clip tiếng Việt có bốn đoạn hai người nói chồng. Bản thô khớp 11/12 câu. Khi được yêu cầu rà soát trên bản riêng, Codex sửa đúng từ còn sai. Kết quả này chỉ áp dụng cho hai clip thử. Hãy kiểm tra lại tên và mốc thời gian. Nếu dùng AI trực tuyến để rà soát, văn bản sẽ được gửi đến nhà cung cấp AI.

[10 nhóm công cụ của v730](media/v730-tools.png) · [Lịch sử phiên bản](https://ai.nhibk.app/?lang=vi#versions)

## Bốn việc thật trên một chiếc điện thoại Android

Mình quay trực tiếp trên Realme 1 rồi rút gọn thời gian chờ. Mỗi ví dụ đều có câu lệnh và kết quả để bạn thử lại.

| [![AI có chơi thắng game tự tạo không?](demos/tide/Tide52-Realme.gif)](demos/tide/README.vi.md) | [![Tạo ứng dụng ngay trên Android](demos/bento/cover.jpg)](demos/bento/Bento53.mp4) |
|---|---|
| **[▶ 01:16 · AI có chơi thắng game tự tạo không?](demos/tide/Tide52.mp4)** | **[▶ 01:16 · Tạo ứng dụng ngay trên Android](demos/bento/Bento53.mp4)** |
| Mình chỉ đưa luật chơi. AI tự tạo trò chơi và điều khiển tàu ngầm trong trình duyệt của My Studio. | AI tạo APK đếm đơn ăn trưa trên điện thoại. Mình kiểm tra gói trên PC, sau đó cài và thử trên máy thật. |
| [Chơi Tide 52](demos/tide/Tide52.html) · [Xem 5 nước đi](demos/tide/Tide52-Gameplay.mp4) · [Chi tiết](demos/tide/README.vi.md) | [Xem thử ứng dụng liên tục](demos/bento/Bento53-Test.mp4) · [Chi tiết](demos/bento/README.vi.md) |

| [![Một chuyến tàu, hai ngôn ngữ](demos/harbor/cover.jpg)](demos/harbor/Harbor54-Story.mp4) | [![Có nên giảm giá 15%?](demos/quote/cover.jpg)](demos/quote/Quote51.mp4) |
|---|---|
| **[▶ 01:26 · Một chuyến tàu, hai ngôn ngữ](demos/harbor/Harbor54-Story.mp4)** | **[▶ 01:04 · Có nên giảm giá 15%?](demos/quote/Quote51.mp4)** |
| Mình mô tả ba cảnh. AI dựng phim hoạt hình, tạo lời đọc tiếng Anh rồi lồng tiếng Hindi. | Báo giá ₹60.000, chi phí ₹36.000. Mình có thể giảm bao nhiêu mà vẫn giữ tỷ suất lợi nhuận 30%? |
| [Bản tiếng Anh](demos/harbor/Harbor54.mp4) · [Bản tiếng Hindi](demos/harbor/Harbor54HI.mp4) · [Chi tiết](demos/harbor/README.vi.md) | [Thử máy tính](demos/quote/Quote51.html) · [Xem câu lệnh](demos/quote/Prompt.txt) |

Để xem có phụ đề Anh, Việt hoặc Hindi, tải kho dưới dạng ZIP, giải nén rồi mở [index.html](index.html). Nếu GitHub không phát video, chọn **Download raw file**.

## AI Agent này làm được những gì?

- 🌐 Điều khiển trình duyệt, tìm kiếm trên Internet và tổng hợp thông tin.
- 💻 Viết mã, chạy Python trực tiếp trên thiết bị Android và xử lý dữ liệu.
- 🎮 Tạo game theo ý tưởng của bạn và tự chơi thử qua trình duyệt.
- 📱 Hỗ trợ lập trình ứng dụng Android và tạo tệp APK khi có bộ công cụ biên dịch tương thích.
- 🎬 Tự dựng, ghép cảnh và xuất video hoàn chỉnh.
- 🎨 Tạo video hoạt hình 2D từ kịch bản.
- 🎙️ Tạo giọng đọc và lồng tiếng video với nhiều nguồn giọng miễn phí hoặc trả phí.
- 📊 Tạo tài liệu Word, bảng tính Excel, bài thuyết trình PowerPoint và biểu đồ.
- 📂 Quản lý tệp, thư mục gần giống như trên máy tính.
- 🖥️ Tạo website và còn nhiều việc khác nữa.

Bạn có thể chọn **ChatGPT, API của OpenAI, Gemini, Claude hoặc DeepSeek**. Công cụ dùng được phụ thuộc vào nguồn AI và cách bạn thiết lập.

## Một video hơn 200 MB thì sao?

Mình có một video dài 10 phút, dung lượng hơn 200 MB. Mình chỉ cần cấp cho AI quyền đọc tệp ngay trên điện thoại rồi nói mình muốn dựng video như thế nào.

AI tự tìm công cụ phù hợp, phân tích cảnh quay, dựng và xuất video. Với cách làm này, mình không cần tải cả video lên máy chủ AI.

Nếu còn thiếu công cụ được hỗ trợ, AI có thể hỏi mình có muốn tải về không. Cài xong, AI có thể tiếp tục phần việc đang làm dở mà không cần mình nhắc lại yêu cầu.

[Xem bài thử riêng với tệp 413 MB](media/local-file/local-file.mp4) · [Xem AI rút video từ 12 xuống 8,8 giây](media/smart-cut/smart-cut.mp4)

> Xử lý tệp trên máy không có nghĩa là mọi thao tác AI đều ngoại tuyến. Chat cần Internet. Tùy nguồn AI và công cụ bạn chọn, câu lệnh, khung hình được chọn, văn bản hoặc âm thanh có thể được gửi đi để xử lý.

## Vì sao mình làm ứng dụng này?

Mình muốn AI có khả năng thực hiện công việc từ đầu đến cuối, biến yêu cầu của bạn thành sản phẩm dùng được.

Mình và AI đã cùng xây dựng phiên bản đầu tiên chỉ trong một tháng. Đến giờ mình vẫn tiếp tục phát triển và cải tiến mỗi ngày.

Mình đặt tên cho ứng dụng là **My Studio — AI Agent trong lòng bàn tay bạn.**

**Nếu có một AI Agent như vậy trên điện thoại, công việc đầu tiên bạn muốn giao cho nó là gì?**

📲 Trải nghiệm tại đây: [**https://ai.nhibk.app**](https://ai.nhibk.app/?lang=vi)

## Xem AI thực hiện công việc

| [![Báo giá](media/quote/cover.jpg)](media/quote/quote.mp4) | [![Poster Python](media/poster/cover.jpg)](media/poster/poster.mp4) | [![Lồng tiếng](media/voiceover/cover.jpg)](media/voiceover/voiceover.mp4) |
|---|---|---|
| [Báo giá](media/quote/quote.mp4) | [Poster Python](media/poster/poster.mp4) | [Lồng tiếng](media/voiceover/voiceover.mp4) |

[▶ 8 video ngắn và phụ đề](media/README.md) · EN / VI / HI

## Dự án miễn phí có thể tự chạy

Thử [bài báo giá](examples/README.md): khách đặt 4 video ngắn và 6 ảnh bìa. Khi khách trả thêm 3.000 rupee, số tiền còn lại là bao nhiêu? Thay một con số và tự kiểm tra.

- [100 câu lệnh](prompts/README.md) · [30 quy trình có kết quả đối chiếu](workflows/README.md)
- [20 dự án Python](python/README.md) · [10 game HTML](games/README.md) · [Mẫu Office và âm thanh](examples/README.md)

Không cần cài My Studio để thử các dự án mẫu tiếng Anh này. Tải kho về dạng ZIP, giải nén và mở [index.html](index.html) trong trình duyệt. Chọn phụ đề Tiếng Việt. Các ví dụ Python cần Python 3.10 trở lên. Đây là bài thực hành độc lập, không phải mã nguồn ứng dụng.

My Studio là ứng dụng Android thương mại có dùng thử. Một số tác vụ cần tài khoản AI hoặc API key, gói dịch vụ, công cụ tải thêm hoặc giọng trả phí. Xem điều kiện trong ứng dụng. [Tải bản chính thức](https://ai.nhibk.app/?lang=vi) · [Lịch sử phiên bản](https://ai.nhibk.app/?lang=vi#versions).

[Góp ý](CONTRIBUTING.md) · [Báo lỗi riêng tư](SECURITY.md)

Nếu thấy hữu ích, bạn có thể bấm **Star** để tìm lại kho này.
