# Báo cáo tóm tắt

Phân tích đầy đủ, hình và bảng nằm ở [chương 05](05_comparison_and_conclusion.ipynb).

| Câu hỏi | Adult Census Income | Banking77 |
| --- | --- | --- |
| Vấn đề dữ liệu chính | Thiếu đồng thời `workclass`/`occupation`; capital lệch mạnh; lớp `>50K` chiếm 24,08% | 77 intent, 35–187 câu mỗi lớp; câu ngắn |
| Quyết định tiền xử lý | Giữ mức `Missing`, one-hot, bỏ `education`, không lọc ngoại lai | Giữ stop words; stemming có lợi cho TF-IDF |
| Pipeline đề xuất | Random Forest trên cấu hình tham chiếu | Embedding `all-MiniLM-L6-v2` + LinearSVC |
| Đánh giá cuối | Holdout F1-macro 0,7898 | Test F1-macro 0,9289 |
| Hạn chế chính | Recall lớp `>50K` là 0,6167 | Nhầm giữa các intent gần nghĩa |
