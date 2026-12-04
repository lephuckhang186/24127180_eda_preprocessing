# Lab 1: Tiền xử lý dữ liệu

**Sinh viên:** `Lê Phúc Khang` · **MSSV:** `24127180`

Báo cáo gồm EDA, tiền xử lý và so sánh kết quả trên **Adult Census Income** (bảng) và **Banking77** (văn bản). [Đọc báo cáo trên GitHub Pages](https://lephuckhang186.github.io/24127180_eda_preprocessing/).

- [Đề và rubric](https://hcmus-cs-ta.github.io/lab-book/data-mining/projects/preprocessing/)
- [Adult Census Income](https://huggingface.co/datasets/scikit-learn/adult-census-income) · 32.561 bản ghi, 14 đặc trưng, dự đoán nhóm thu nhập.
- [Banking77](https://huggingface.co/datasets/PolyAI/banking77) · 10.003 câu train, 3.080 câu test, phân loại 77 intent ngân hàng.

## Chuẩn bị môi trường và dữ liệu

Dự án dùng Python 3.12 và uv. Tại thư mục gốc của repo:

```powershell
uv sync --locked
uv run --no-sync python scripts/download_data.py
```

Dữ liệu gốc được tải vào `data/raw/` và không đưa vào Git. Nguồn tải được cố định theo phiên bản để tái lập dữ liệu; xem [hướng dẫn dữ liệu](data/README.md) và [manifest nguồn](data/sources.json).

## Bắt đầu chạy notebook

Mở thư mục gốc của repo trong VS Code, rồi mở notebook trong `book/`. Ở **Select Kernel**, chọn Python của `.venv` trong repo. Môi trường uv bao gồm nhóm phụ thuộc phát triển với `ipykernel` và `nbformat` để chạy và kiểm tra định dạng notebook.

Trong một ô code, chạy `import sys; print(sys.executable)` để xác nhận kernel thật sự là `.venv` của dự án. Việc cài kernel không tự xác nhận kernel đã được chọn trong giao diện VS Code.

Chạy các ô từ đầu đến cuối và lưu notebook kèm output. Năm chương gồm EDA và tiền xử lý Adult (01–02), EDA và tiền xử lý Banking77 (03–04), so sánh và kết luận (05).

### Sentence Transformer (nâng cao)

`sentence-transformers` nằm trong dependency của dự án nên `uv sync --locked` đã cài sẵn. Lần chạy đầu của [Notebook 04](book/04_preprocessing_text.ipynb) cần mạng để tải mô hình `all-MiniLM-L6-v2`; sau đó có thể đặt `DOWNLOAD_SENTENCE_MODEL = False` để chỉ dùng cache.

Chương 02 và 04 lưu bảng kết quả vào `data/processed/`; chương 05 đọc lại các bảng này nên cần chạy theo thứ tự 01 → 05. Chạy lại cả năm chương trên CPU mất khoảng 15 phút, chủ yếu ở chương 02 và 04. `requirements.txt` (xuất từ `uv.lock`) dành cho người dùng pip.

## Build Jupyter Book (v2 / MyST)

Cấu hình xuất bản nằm ở `book/myst.yml` và workflow triển khai GitHub Pages nằm ở `.github/workflows/deploy-book.yml`.

Để build HTML kiểm tra cục bộ (đầu ra nằm tại `book/_build/html`, được bỏ qua bởi Git):

```powershell
cd book
uv run --no-sync jupyter-book build --html
```

Để xem trước trực tiếp trên trình duyệt:

```powershell
cd book
uv run --no-sync jupyter-book start
```
