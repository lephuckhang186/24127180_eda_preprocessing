# Dữ liệu của Lab 1

Các file nhỏ nên được tải về máy để học và chạy lại. `raw/` và `processed/` được bỏ qua bởi Git; repo giữ mã tải, đường dẫn công khai và thông tin nguồn thay vì sao chép dữ liệu gốc lên GitHub.

## Tải lại

Chạy từ thư mục gốc của repo:

```powershell
uv run --no-sync python scripts/download_data.py
```

Script chỉ tải file dữ liệu, không thực hiện EDA, tiền xử lý hay huấn luyện. Nếu file local khớp SHA-256 trong manifest, script dùng lại file đó và không cần mạng. Script không ghi đè một file có nội dung khác bản nguồn. `sources.json` ghi URL cố định theo phiên bản, dung lượng và SHA-256 để đối chiếu.

## Adult Census Income

- Nguồn lựa chọn: https://huggingface.co/datasets/scikit-learn/adult-census-income
- Nguồn gốc và trích dẫn: https://archive.ics.uci.edu/dataset/2/adult (Becker, Kohavi).
- File local: `raw/adult/adult.csv`.
- Bản lựa chọn có 32.561 dòng, 14 thuộc tính đầu vào và nhãn `income`. Đây là bản 32.561 dòng, không phải toàn bộ 48.842 dòng của UCI.
- Giữ nguyên ký hiệu thiếu `?`; việc nhận diện và xử lý missing thuộc thí nghiệm của sinh viên.

## Banking77

- Dataset card: https://huggingface.co/datasets/PolyAI/banking77
- Nguồn CSV chính thức: https://github.com/PolyAI-LDN/task-specific-datasets/tree/master/banking_data
- Trích dẫn: Casanueva et al. (2020), *Efficient Intent Detection with Dual Sentence Encoders*.
- File local: `raw/banking77/train.csv`, `test.csv`, `categories.json`.
- Train: 10.003 câu; test: 3.080 câu; 77 intent.
- CSV chính thức có cột `text` và `category` (tên intent). Dataset card Hugging Face trình bày nhãn số `label`; khi cần mã hóa nhãn phải ghi lại ánh xạ, không giả định mọi bản sao dùng cùng thứ tự.
- Giữ test chính thức riêng trong quá trình lựa chọn phương pháp.
- Tải CSV từ repository chính thức giúp tránh phụ thuộc vào dataset loading script cũ trên Hugging Face.

## Sử dụng trong notebook

Nếu kernel chạy tại thư mục `book/`, đường dẫn tới Adult là `../data/raw/adult/adult.csv`, tới Banking77 train là `../data/raw/banking77/train.csv`. Kiểm tra thư mục làm việc của kernel trước khi đọc.

Khi bắt đầu viết notebook, cần có ô code gọi bước chuẩn bị dữ liệu để người chấm tái chạy được từ repo mới tải về. Với kernel ở `book/`, có thể gọi `%run ../scripts/download_data.py` trước khi đọc CSV; notebook phải kèm Markdown giải thích bước này.

Các nguồn trên được tải về nguyên bản. Dataset card của bản Adult trên Hugging Face ghi CC0, trong khi nguồn UCI ghi CC BY 4.0; giữ trích dẫn nguồn gốc. Banking77 ghi CC BY 4.0 trên dataset card. Chưa có phân tích hay kết luận học thuật được thực hiện trong bước chuẩn bị này.
