# Lab 1: Tiền xử lý dữ liệu

Hai phần đã chọn: **Adult Census Income** (bảng) và **Banking77** (văn bản).

- [Đề và rubric](https://hcmus-cs-ta.github.io/lab-book/data-mining/projects/preprocessing/)
- [Adult Census Income](https://huggingface.co/datasets/scikit-learn/adult-census-income)
- [Banking77](https://huggingface.co/datasets/PolyAI/banking77)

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

Các file notebook ban đầu chỉ có cấu trúc hợp lệ, chưa chứa bài giải. Sinh viên tự thêm Markdown giải thích, code và nhận xét theo từng bước hướng dẫn.

Các notebook và nội dung báo cáo nằm trong `book/`.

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
