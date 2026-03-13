# Mô hình ngôn ngữ Bigram tiếng Việt (mức âm tiết)

## Mô tả
- Xây dựng mô hình bigram cho tiếng Việt ở mức âm tiết (mỗi token là một âm tiết/từ sau khi tách theo khoảng trắng).
- Sử dụng token `<s>` (bắt đầu câu) và `</s>` (kết thúc câu).
- Chức năng: tính xác suất câu, sinh câu từ mô hình.

## Tập dữ liệu
- Corpus đặt trong thư mục `corpus`. Định dạng: file văn bản (.txt), encoding UTF-8 / UTF-16 / Windows-1258.

## Cách chạy
```bash
python simple_bigram_language_model.py
```
