# deep-research — OpenCode skill

Skill nghiên cứu chuyên sâu: từ một câu hỏi đầu vào, skill đi qua 6 bước nghiên cứu + 1 bước xuất bản tuỳ chọn — (1) xác định lĩnh vực (hỏi lại nếu mơ hồ), (2) kế hoạch đa khía cạnh đời thường / tâm linh / khoa học với bảng tối thiểu 50 nghiên cứu đã kiểm chứng, (3) bài nghiên cứu ≥5.000 từ theo **format luận văn hướng ứng dụng UEH** (mặc định mẫu Master of Finance hướng Ứng dụng, UEH-8340201, 5 chương; ngành/hướng/mã số điền theo đề tài nếu khác) — phần mở đầu gồm bìa chính/phụ, lời cam đoan, mục lục, danh mục kí hiệu/bảng/hình và Tóm tắt & Abstract 4 đoạn; (4) thư mục theo chủ đề nghiên cứu, (5) thực thi (thu thập dữ liệu, code Python, hình kết quả) **chỉ sau khi người dùng duyệt**, (6) điền kết quả + hàm ý chính sách vào bài, (7) tuỳ chọn copy bài hoàn chỉnh vào repo share `ai-it-thesis-portfolio` kèm ảnh trong `papers/image/<slug>/` (tên thư mục/tệp tiếng Anh kebab-case, đường dẫn ảnh tương đối trong bài) và 1 dòng README.

Cấu trúc repo chính là thư mục skill (thư mục gốc chứa `SKILL.md`):

```text
SKILL.md                     # quy trình 6 bước + 1 bước xuất bản tuỳ chọn, cổng duyệt, quy tắc giao tài liệu trong thread
references/
  workflow-gates.md          # cây thư mục đề tài, máy trạng thái, các gate
  ueh-format.md              # chuẩn trình bày UEH theo mẫu applied (5 chương, Tóm tắt & Abstract)
  ueh-applied-template-blueprint.md # bản mẫu applied gốc do người dùng cung cấp (nguồn chuẩn của skill)
  literature-protocol.md     # giao thức xây bảng ≥50 nghiên cứu
  research-design.md         # đề xuất phương pháp (Chương 3)
  execution-python.md        # thu thập dữ liệu, code, hình
  policy-implications.md     # hàm ý chính sách/quản trị theo đề tài
  manuscript-outline.md      # dàn ý + ngân sách từ
scripts/
  deep_research.py           # scaffold thư mục đề tài, ghi gate, validate (stdlib)
  test_deep_research.py      # test cho script trên
```

## Cài đặt

Yêu cầu: OpenCode và Python 3.10+. Chỉ phần lõi của skill dùng thư viện chuẩn; phân tích biểu đồ khi thực thi nghiên cứu dùng thêm `numpy` và `matplotlib`.

Cài global (dùng ở mọi dự án) — clone thẳng vào thư mục skill:

```sh
git clone https://github.com/lvhanh270597/opencode-deep-research.git ~/.config/opencode/skills/deep-research
```

Trên Windows (PowerShell):

```powershell
git clone https://github.com/lvhanh270597/opencode-deep-research.git $env:USERPROFILE\.config\opencode\skills\deep-research
```

Trên Windows, nếu muốn giữ repo ở root chuẩn và không có 2 bản sao, clone repo về root rồi tạo junction tại thư mục skill (sửa/push một chỗ):

```powershell
git clone https://github.com/lvhanh270597/opencode-deep-research.git D:\git\github.com\lvhanh270597\opencode-deep-research
New-Item -ItemType Junction -Path $env:USERPROFILE\.config\opencode\skills\deep-research -Target D:\git\github.com\lvhanh270597\opencode-deep-research
```

Cài theo dự án: clone vào `<dự án>/.opencode/skills/deep-research` theo cách tương tự. Sau đó nạp skill trong OpenCode bằng id `deep-research` (hoặc nhắc `@deep-research` kèm câu hỏi).

## Dùng thử script hỗ trợ

```sh
py -X utf8 scripts/deep_research.py init --root ./research --question "Câu hỏi của bạn?" --domain "Lĩnh vực dự kiến"
py -X utf8 scripts/deep_research.py status --project ./research/<slug-chu-de>
py -X utf8 scripts/deep_research.py check --project ./research/<slug-chu-de> --stage outline --update-state
py -X utf8 scripts/deep_research.py check --project ./research/<slug-chu-de> --stage full --update-state
py -X utf8 scripts/test_deep_research.py   # 6 test: slugify, luồng đầy đủ, chống ghi đè, --root mặc định/--force, stage approve, --min-figures 0
```

Ghi chú script: `check --stage full --min-figures 0` cho bài định tính không có hình; `check --update-state` ghi
`counts` (và chuyển `stage` khi đạt) vào `STATE.json`; `init --force` xoá thư mục cũ và tạo lại từ đầu.

## Nguyên tắc nổi bật của skill

- Không bịa nguồn: nghiên cứu trong bảng phải kiểm chứng được (DOI/URL); không đủ 50 thì báo đúng số tìm được.
- Có cổng duyệt: không thu thập dữ liệu/crawl/chạy mô hình trước khi người dùng duyệt phương pháp; tài liệu cần duyệt được đưa vào ngay thread kèm nút chọn đồng ý/sửa/chưa duyệt.
- Tách bạch tri thức đời thường, tâm linh và khoa học; dữ liệu và hình kết quả phải tái lập được từ code trong thư mục đề tài.
