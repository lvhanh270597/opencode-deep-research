# Quy trình và cổng duyệt (workflow & gates)

## Cây thư mục chuẩn của một đề tài

```text
<research-root>/<slug-chủ-đề>/
├── STATE.json                 # trạng thái, gate, phiên bản — nguồn sự thật của tiến độ
├── 00_admin/
│   ├── question.md            # câu hỏi gốc, lĩnh vực, diễn giải đã confirm
│   ├── approvals.md           # nhật ký duyệt (ai, khi nào, nội dung) — đồng bộ STATE.json
│   └── ueh-format-source.md   # văn bản UEH đã tra cứu + URL + ngày
├── 01_plan/
│   └── research-plan.md       # kế hoạch 3 khía cạnh, câu hỏi phụ, timeline
├── 02_literature/
│   ├── literature-50.csv      # bảng chỉ điểm ≥50 nghiên cứu (xem literature-protocol.md)
│   ├── search-log.csv         # truy vấn, cơ sở dữ liệu, ngày, số kết quả
│   ├── papers/                # toàn văn tải hợp pháp (open access/tác giả chia sẻ)
│   └── notes/                 # ghi chú đọc từng bài
├── 03_manuscript/
│   ├── 00-paper-outline-UEH.md  # Bước 3: đề cương + bài viết ≥5000 từ (chưa dữ liệu)
│   └── 01-paper-full.md         # Bước 6: bản hoàn chỉnh có dữ liệu/kết quả/hàm ý
├── 04_data/
│   ├── raw/                   # dữ liệu gốc bất biến
│   ├── processed/             # dữ liệu đã làm sạch (sinh từ raw bằng code)
│   ├── sources.csv            # sổ nguồn: URL, ngày lấy, giấy phép/ToS, hash nếu có
│   └── data-dictionary.md     # định nghĩa biến, đơn vị, kỳ, tần suất
├── 05_code/
│   ├── crawl_*.py / collect_*.py
│   ├── analysis_*.py / models_*.py
│   ├── figures_*.py
│   ├── requirements.txt
│   └── README.md              # cách chạy lại toàn bộ pipeline
├── 06_figures/
│   ├── figure-index.csv       # file hình, script sinh, dữ liệu nguồn, ý nghĩa
│   └── *.png / *.svg
└── 07_results/
    ├── tables/                # bảng kết quả máy đọc được (.csv)
    └── logs/                  # log chạy
```

Slug: viết thường, bỏ dấu tiếng Việt, nối bằng `-`, tối đa ~60 ký tự; vd.
`anh-huong-chinh-sach-tien-te-den-hanh-vi-tiet-kiem`. Đặt tên thư mục từ khóa chính của chủ đề,
không dùng câu hỏi nguyên văn làm tên.

## Máy trạng thái (STATE.json)

Các trường tối thiểu: `question`, `domain`, `domain_confirmed`, `stage`
(`intake|planning|outline|awaiting_review|outline_approved|executing|writing_results|done|blocked`),
`gates: {domain, outline_review, execution}`, `counts: {literature_verified, words_outline, words_full, figures}`,
`updated_at`. Cập nhật qua script (`init` tạo, `approve` ghi gate + chuyển `stage`, `check --update-state`
ghi `counts` và chuyển `stage` khi đạt; `check`/`status` không có flag này chỉ đọc, không tự sửa).

## Các cổng

1. **Gate DOMAIN (Bước 1).** Chỉ khi top>=2 cách hiểu hợp lý hoặc lĩnh vực mơ hồ: hỏi người dùng
   (công cụ question, khuyến nghị lên đầu), dừng chờ trả lời, ghi quyết định. Câu rõ ràng thì tự xác
   nhận và nêu diễn giải trong báo cáo — không hỏi thừa.
2. **Gate REVIEW (hết Bước 3).** Bài/đề cương hoàn tất đạt `check --stage outline`; **giao file Markdown
   trong thread** theo "Quy tắc giao tài liệu duyệt trong thread" ở SKILL.md (hiển thị file cho người dùng
   + gói duyệt trong chat + hỏi duyệt bằng công cụ question); dừng chờ chọn. Báo đường dẫn thôi là chưa đạt
   yêu cầu gate. Sửa theo góp ý thì quay lại Bước 3 và chạy lại check.
3. **Gate EXECUTION (trước Bước 5).** Cần câu approve tường minh của người dùng cho phương pháp + nguồn
   dữ liệu cụ thể. Ghi bằng `approve --gate execution --note "<nội dung duyệt>"`. Chỉ sau đó mới crawl/
   khảo sát/chạy mô hình. Nếu nguồn dữ liệu cần thay đổi trọng yếu so với kế hoạch đã duyệt → dừng, báo
   cáo, chờ duyệt bổ sung.
4. **Hoàn tất (Bước 6).** `check --stage full --update-state` phải đạt; nếu thiếu hình/kết quả/chưa hết
   placeholder thì trạng thái vẫn `writing_results`, không tuyên bố hoàn thành. Bài định tính không cần
   hình có thể dùng `--min-figures 0` nếu người dùng đồng ý.
5. **Xuất bản (Bước 7, tuỳ chọn — không phải gate).** Chỉ sau khi `check --stage full` đạt và người dùng
   đồng ý: copy bài hoàn chỉnh sang repo share `ai-it-thesis-portfolio/papers/<english-slug>.md`, **copy kèm ảnh
   vào `papers/image/<slug-vắn>/` và đổi đường dẫn ảnh trong `.md` thành tương đối `image/<slug-vắn>/...`**
   (mọi tên thư mục/tệp trong repo share dùng tiếng Anh kebab-case),
   làm sạch ghi chú quy trình/placeholder/đường dẫn nội bộ, thêm 1 dòng vào README (tệp + đề tài), commit &
   push và kiểm tra mọi đích ảnh tồn tại (chi tiết ở SKILL.md Bước 7).

## Kỷ luật làm việc khi có lỗi nguồn

Retry một lần, đổi nguồn tương đương uy tín tương đương (ưu tiên nhà công bố gốc), giữ nguyên định nghĩa
chỉ tiêu/kỳ/đơn vị; ghi vào `sources.csv` cột `fallback_reason`. Lỗi toàn cục (mạng/websearch hỏng) thì
ghi `blocked` kèm bằng chứng lỗi và tiếp tục phần độc lập khác; không bịa dữ liệu thay thế.
