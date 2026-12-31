[English](README.md) · [Tiếng Việt](README.vi.md) · [हिन्दी](README.hi.md)

# Chỉ cần mô tả quán cơm, điện thoại có thể tạo một ứng dụng không?

Tôi đưa [My Studio](https://ai.nhibk.app) giá hai món và một yêu cầu: nếu bấm nhầm giữa giờ bán, tôi muốn sửa ngay mà không nhập lại cả đơn.

[![Bento 53 chạy trên điện thoại Android](cover.jpg)](Bento53.mp4)

**[Xem video · 1:16](Bento53.mp4)** · [Thử đơn hàng liền mạch · 0:32](Bento53-Test.mp4) · [Câu lệnh đã dùng](Prompt.txt)

## AI đã làm gì?

Ngay trong Demo Lab của My Studio, AI Agent viết ứng dụng Java **Bento 53**, tạo và ký APK thử bằng công cụ có sẵn trên điện thoại, rồi trả về cả bộ cài và tệp ZIP mã nguồn của ví dụ. Ứng dụng chạy riêng bên ngoài cửa sổ chat.

Tôi dùng PC kiểm tra mã, chữ ký và xác nhận APK không yêu cầu quyền nào. Tôi dùng ADB để cài riêng trên chính chiếc điện thoại đó, bấm thử và khởi động lại ứng dụng. AI không tự cài đặt hay tự bấm trong phần thử đơn.

| Thao tác | Kết quả trên Realme 1 |
| --- | --- |
| Thêm hai phần cơm | 120 → 240 rupee |
| Thêm một ly trà | 3 món · 270 rupee |
| Bấm nhầm thêm trà | 4 món · 300 rupee |
| Hoàn tác | Chỉ bỏ ly trà thừa · 270 rupee |
| Tắt hẳn ứng dụng rồi mở lại | 2 phần cơm, 1 ly trà · 270 rupee |

Video thứ hai giữ nguyên tốc độ, hai ô đều lấy từ cùng một đoạn quay liên tục. Bản có lời kể tiếng Anh dùng giọng AI, rút ngắn thời gian chờ và đánh dấu vị trí bấm. Phụ đề: [Tiếng Anh](Bento53.en.srt) · [Tiếng Việt](Bento53.vi.srt) · [Tiếng Hindi](Bento53.hi.srt).

Đây là ví dụ minh họa, chưa phải phần mềm bán hàng hoàn chỉnh. Bento 53 lưu đơn trên máy, không có nghĩa hội thoại AI chạy ngoại tuyến. Bộ giới thiệu không chứa APK, khóa ký hay mã nguồn.
