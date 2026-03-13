# Mô hình ngôn ngữ Bigram tiếng Việt (mức âm tiết)

## Mô tả
- Xây dựng mô hình bigram cho tiếng Việt ở mức âm tiết (mỗi token là một âm tiết/từ sau khi tách theo khoảng trắng).
- Sử dụng token `<s>` (bắt đầu câu) và `</s>` (kết thúc câu).
- Chức năng: tính xác suất câu, sinh câu từ mô hình.

## Tập dữ liệu
- Corpus đặt trong thư mục `corpus/Van hoa` (có thể có thư mục con). Định dạng: file văn bản (.txt), encoding UTF-8 / UTF-16 / Windows-1258.
- Nếu nộp bài: ghi rõ link tải corpus hoặc đường dẫn đến tập dữ liệu đã dùng.

## Cách chạy
```bash
python simple_bigram_language_model.py
```
Chương trình sẽ: (1) đọc toàn bộ file trong `corpus/Van hoa`, (2) xây bigram với `<s>` và `</s>`, (3) in xác suất câu "Hôm nay trời đẹp lắm", (4) in 5 câu sinh ra từ mô hình.

## Kết quả cần nộp
- **Link mã nguồn** (và link đến tập dữ liệu nếu có).
- **Xác suất** của một số câu (ví dụ: "Hôm nay trời đẹp lắm" và vài câu khác).
- **Một số câu sinh ra** từ mô hình bigram.
