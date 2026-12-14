# Thực thi Bước 5 — thu thập dữ liệu, code Python, hình kết quả

Chỉ áp dụng sau gate EXECUTION. Mọi script nằm trong `<đề tài>/05_code/`, chạy từ thư mục đề tài bằng
`py -X utf8` trên Windows (PowerShell), thư viện khai báo trong `05_code/requirements.txt`.

## Thu thập dữ liệu

- Ưu tiên nguồn công bố gốc/API chính thức/dữ liệu mở có giấy phép rõ; crawl chỉ khi hợp lệ theo ToS và
  `robots.txt`, tốc độ vừa phải, có user-agent minh bạch, tôn trọng giới hạn.
- Mỗi nguồn ghi một dòng `04_data/sources.csv`:
  `nguon,url,ngay_lay,dinh_nghia_ky_don_vi,giay_phep_dieu_kien,file_luu,fallback_reason`.
- File `raw/` là bất biến: script thu thập ghi raw, script xử lý đọc raw → `processed/`; không sửa tay raw.
- Crawl phải idempotent (chạy lại không nhân đôi), có log số bản ghi/lỗi theo nguồn; lỗi một nhánh không
  xóa nhánh đã có.

## Code phân tích

- Mỗi bước một script đặt tên theo bước (`01_collect_*.py`, `02_clean_*.py`, `03_analysis_*.py`,
  `04_figures_*.py`) hoặc giữ tên mô tả ở đề cương; seed cố định cho ngẫu nhiên; output máy đọc được vào
  `07_results/tables/`, log vào `07_results/logs/`.
- Kiểm chứng tối thiểu: đối chiếu tổng mẫu, missing trước/sau làm sạch, chạy lại từ đầu bằng README nếu
  khả thi; ghi phiên bản thư viện quan trọng trong `requirements.txt` khi chạy thật.
- Không hard-code kết quả chờ sẵn từ Bước 3; nếu dữ liệu thật không khớp khung dự kiến, báo cáo trung thực
  và điều chỉnh diễn giải (ghi deviation trong STATE/approvals nếu đổi phương pháp trọng yếu — cần duyệt lại).

## Hình kết quả

- Mọi hình trích xuất thành ảnh trong `06_figures/`: PNG cho bài viết, thêm SVG khi cần chỉnh sửa.
  Tên theo số chương/hình trong bài (`hinh-4-1-....png`).
- Mỗi hình đăng ký `06_figures/figure-index.csv`:
  `figure_file,script,data_source,title_in_paper,meaning_one_line`.
- Hình phải tự chứa chú thích đơn vị/thời gian/nguồn số liệu trong caption của bài; nội dung trong ảnh dễ đọc,
  không cắt trục gây hiểu lầm.
- Trước Bước 6: mở/đếm lại file hình thật, `check --stage full` phải thấy ≥1 hình và mọi dòng index đều có file.
