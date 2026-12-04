# Lab 1: Tiền xử lý dữ liệu (Data Preprocessing)

Báo cáo thực nghiệm Khai phá dữ liệu (Data Mining) — phân tích khám phá dữ liệu (**EDA**) và tiền xử lý dữ liệu (**Data Preprocessing**) trên hai miền dữ liệu:

- **Dữ liệu bảng (Tabular):** [Adult Census Income](https://huggingface.co/datasets/scikit-learn/adult-census-income) (`32.561` dòng, `14` đặc trưng đầu vào, nhãn nhị phân `income`).
- **Dữ liệu văn bản (Text):** [Banking77](https://huggingface.co/datasets/PolyAI/banking77) (`10.003` câu train, `3.080` câu test, `77` lớp intent).

## Thông tin đồ án

- **Sinh viên:** `Lê Phúc Khang` · **MSSV:** `24127180`
- **Repository:** [lephuckhang186/24127180_eda_preprocessing](https://github.com/lephuckhang186/24127180_eda_preprocessing)
- **Đề bài & Rubric:** [HCMUS Data Mining — Preprocessing Project](https://hcmus-cs-ta.github.io/lab-book/data-mining/projects/preprocessing/)

## Tái lập môi trường và dữ liệu

Dự án sử dụng **Python 3.12** và **uv**. Chạy từ thư mục gốc của repository:

```powershell
uv sync --locked
uv run --no-sync python scripts/download_data.py
```

Dữ liệu gốc được lưu cục bộ tại `data/raw/` (không đưa lên Git) và được đối chiếu tự động bằng dung lượng + mã băm **SHA-256** theo `data/sources.json`.

## Cấu trúc báo cáo

| Chương | Nội dung |
| :--- | :--- |
| 01 | [EDA dữ liệu bảng — Adult Census Income](01_eda_tabular.ipynb) |
| 02 | [Tiền xử lý dữ liệu bảng — Adult Census Income](02_preprocessing_tabular.ipynb) |
| 03 | [EDA dữ liệu văn bản — Banking77](03_eda_text.ipynb) |
| 04 | [Tiền xử lý dữ liệu văn bản — Banking77](04_preprocessing_text.ipynb) |
| 05 | [So sánh tổng hợp và kết luận](05_comparison_and_conclusion.ipynb) |
| Tóm tắt | [Báo cáo tóm tắt](report.md) |
