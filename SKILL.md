---
name: deep-research
description: Nghiên cứu chuyên sâu từ một câu hỏi đầu vào — xác định lĩnh vực, lập kế hoạch đa khía cạnh (đời thường, tâm linh, khoa học với bảng ≥50 nghiên cứu đã kiểm chứng), viết bài nghiên cứu ≥5000 từ theo format luận văn hướng ứng dụng UEH (5 chương; mặc định mẫu Master of Finance 8340201, linh hoạt ngành/hướng theo đề tài), lưu vào thư mục theo chủ đề, chỉ khi người dùng duyệt mới thu thập dữ liệu bằng Python, trích xuất hình ảnh kết quả, điền kết quả + hàm ý vào bài, và tuỳ chọn xuất bản bài hoàn chỉnh vào repo share.
---

# Deep Research — từ câu hỏi đến bài nghiên cứu hoàn chỉnh

Skill chạy trong dự án/OpenCode qua thư mục của skill này; nạp bằng công cụ `skill` với id `deep-research`.
Đường dẫn trong tài liệu là tương đối so với thư mục chứa `SKILL.md` này. Nếu skill được nạp từ bản sao
project (`.opencode/skills/deep-research/`), mọi đường dẫn tương đối vẫn trỏ đúng trong bản sao đó.

## Nguyên tắc bất biến (không ngoại lệ)

1. **Không bịa nguồn.** Mọi nghiên cứu trong bảng 50, mọi số liệu, mọi trích dẫn phải kiểm chứng được
   (DOI/URL/trang nhà xuất bản/thư viện). Không tìm đủ 50 thì báo đúng số tìm được và lý do — tuyệt đối
   không bịa thêm cho đủ.
2. **Có cổng duyệt (gate).** Không thu thập dữ liệu, không crawl, không chạy mô hình trước khi người dùng
   duyệt phương pháp ở Bước 3. Không tự suy diễn phê duyệt từ im lặng.
3. **Tách loại tri thức.** Khía cạnh đời thường = quan sát/thực tiễn; tâm linh = niềm tin/giá trị/truyền thống;
   khoa học = bằng chứng kiểm chứng được. Không trình bày niềm tin như kết quả thực nghiệm và ngược lại;
   ghi rõ nhãn epistemic cho từng nhận định quan trọng.
4. **Tái lập được.** Mọi dữ liệu, code, hình phải trace ngược về nguồn + lệnh chạy; lưu log, không sửa tay
   số liệu trong file kết quả.
5. **Đạo đức/pháp lý khi thu dữ liệu:** tôn trọng robots/ToS, không bypass paywall trái phép, không thu dữ
   liệu cá nhân nhạy cảm khi chưa có cơ sở đồng ý; dữ liệu người tham gia khảo sát/phỏng vấn phải ẩn danh.
   Tuân thủ quy định UEH về đạo văn và sử dụng AI trong sản phẩm học thuật khi áp dụng.

## Các bước — tổng quan

| Bước | Việc | Sản phẩm bắt buộc | Dừng ở gate? |
|---|---|---|---|
| 1 | Xác định lĩnh vực + diễn giải câu hỏi | `00_admin/question.md` | **Có** — không chắc thì hỏi lại và dừng |
| 2 | Kế hoạch đa khía cạnh + bảng ≥50 nghiên cứu | `01_plan/research-plan.md`, `02_literature/literature-50.csv` | Không (nhưng báo cáo trước Bước 3) |
| 3 | Đề cương/bài nghiên cứu UEH ≥5000 từ (chưa có dữ liệu/kết quả) | `03_manuscript/00-paper-outline-UEH.md` | **Có** — chờ người dùng review |
| 4 | Tạo thư mục con theo chủ đề trong thư mục gốc nghiên cứu | cây thư mục chuẩn (gọi script `init`) | Không |
| 5 | Thực thi: thu dữ liệu, code Python, hình kết quả | `04_data/`, `05_code/`, `06_figures/` | **Có** — chỉ chạy sau khi người dùng approve |
| 6 | Điền dữ liệu + kết quả + hàm ý chính sách/quản trị vào bài | `03_manuscript/01-paper-full.md` | Báo cáo cuối + validate |
| 7 | Xuất bản vào repo share (tuỳ chọn, chỉ khi người dùng đồng ý) | bản copy trong `ai-it-thesis-portfolio/papers/` + ảnh trong `papers/image/<slug-vắn>/` (link tương đối) + 1 dòng README; mọi tên thư mục/tên file dùng tiếng Anh kebab-case | Không (tuỳ chọn) |

Chi tiết từng bước: [workflow và cổng duyệt](references/workflow-gates.md).

## Bước 0 — Sau khi nạp skill: scaffold thư mục

Ngay khi câu hỏi đủ rõ để đặt slug (kể cả khi lĩnh vực còn phải confirm ở Bước 1, dùng slug tạm),
tạo cây thư mục bằng script của skill (đường dẫn từ thư mục gốc dự án hiện tại):

```powershell
py -X utf8 -B <skill-dir>/scripts/deep_research.py init --root <research-root> --question "<câu hỏi gốc>" --domain "<lĩnh vực dự kiến>"
```

- `<research-root>`: mặc định là thư mục làm việc hiện tại; nếu người dùng nói "trong Agent này" thì là
  thư mục Agent hiện tại (`D:\Agent` khi phiên chạy ở đó). Không tự tạo ở nơi khác.
- Script tạo thư mục `<slug-chủ-đề>/` với các thư mục đánh số `00_admin` … `06_figures` (xem
  workflow-gates.md), sẵn template câu hỏi, kế hoạch, bảng văn hiến 50 nghiên cứu, đề cương UEH.
- Nếu thư mục chủ đề đã tồn tại: không ghi đè; đọc `STATE.json` và tiếp tục từ bước hiện tại.
- `--force` chỉ dùng khi người dùng yêu cầu tạo lại từ đầu.

Kiểm tra tiến độ bất cứ lúc nào:

```powershell
py -X utf8 -B <skill-dir>/scripts/deep_research.py status --project <research-root>/<slug>
py -X utf8 -B <skill-dir>/scripts/deep_research.py check --project <research-root>/<slug> --stage outline
py -X utf8 -B <skill-dir>/scripts/deep_research.py check --project <research-root>/<slug> --stage full
```

`check` trả mã 0 nếu đạt chuẩn của giai đoạn đó, mã 3 nếu chưa đạt (kèm danh mục thiếu), mã 2 nếu lỗi cấu trúc.

## Bước 1 — Xác định lĩnh vực (gate)

- Viết lại câu hỏi thành: lĩnh vực chính, lĩnh vực phụ liên ngành, đối tượng/phạm vi (không gian, thời gian,
  dân số), và câu hỏi nghiên cứu diễn giải được.
- Nếu có ≥2 cách hiểu hợp lý, hoặc lĩnh vực không rõ, hoặc câu mơ hồ tới mức đổi kết quả nghiên cứu:
  **hỏi người dùng xác nhận bằng công cụ question** (đưa cách hiểu khuyến nghị lên đầu), ghi quyết định vào
  `00_admin/question.md` + `STATE.json: domain_confirmed=true`, rồi mới đi tiếp. Không hỏi lại những gì
  câu hỏi đã trả lời rõ.

## Bước 2 — Kế hoạch đa khía cạnh + bảng 50 nghiên cứu

Lập `01_plan/research-plan.md` phủ ba khía cạnh, trọng tâm khoa học:

- **Đời thường:** biểu hiện trong sinh hoạt, thực tiễn, ví dụ điển hình, tác động hằng ngày.
- **Tâm linh:** quan niệm niềm tin/tôn giáo/triết lý liên quan, giá trị và ý nghĩa — trình bày trung lập,
  tôn trọng, tách khỏi khẳng định thực nghiệm.
- **Khoa học (chủ lực):** tìm **ít nhất 50 nghiên cứu nổi tiếng/tiêu biểu nhất** về chủ đề theo giao thức
  trong [literature-protocol.md](references/literature-protocol.md): nhiều cơ sở dữ liệu, log truy vấn,
  tiêu chí chọn loại, bảng chỉ điểm gồm: nghiên cứu gì (tiêu đề), tác giả, năm xuất bản, dữ liệu như thế nào
  (nguồn, mẫu, phương pháp), kết quả chính, DOI/URL kiểm chứng, mức độ liên quan.
- Mỗi nghiên cứu đưa vào bảng phải mở được trang nguồn để xác minh tồn tại; ghi `verified=true` chỉ sau khi
  đối chiếu. Sưu tầm bản toàn văn hợp pháp vào `02_literature/papers/` (chỉ nguồn truy cập hợp pháp),
  còn lại lưu metadata + ghi chú trong `02_literature/notes/`.

## Bước 3 — Triển khai đề cương/bài nghiên cứu theo format luận văn hướng ứng dụng UEH (gate review)

Viết `03_manuscript/00-paper-outline-UEH.md` tối thiểu **5000 từ** theo format luận văn hướng ứng dụng UEH
(mặc định mẫu **Master of Finance hướng Ứng dụng, UEH-8340201, 5 chương** trong
[ueh-format.md](references/ueh-format.md); bản mẫu gốc đính kèm tại
`references/ueh-applied-template-blueprint.md`; dàn ý/ngân sách từ tại
[manuscript-outline.md](references/manuscript-outline.md)). Đây là **bài nghiên cứu viết theo format luận văn
hướng ứng dụng**, không phải luận văn nộp trường: phần bìa (ngành, hướng đào tạo, mã số, tên loại bìa) điền
theo lĩnh vực/đề tài thực tế nếu người dùng cung cấp khác (vd. Triết học — Hướng Nghiên cứu); không có thông
tin riêng thì giữ mặc định Tài chính — Ứng dụng — 8340201.

- Phần mở đầu: trang bìa chính/phụ, lời cam đoan, mục lục đến cấp 3, danh mục kí hiệu/viết tắt và bảng/hình,
  **Tóm tắt & Abstract** (mỗi thứ ~250–350 từ, 4 đoạn chuẩn + từ khóa).
- Chương 1 (1.1–1.8): lý do chọn đề tài, vấn đề nghiên cứu, mục tiêu, câu hỏi đánh số, giả thuyết H1..Hn,
  đóng góp, đối tượng/phạm vi (không gian/thời gian/đơn vị phân tích), kết cấu bài nghiên cứu.
- Chương 2: khái niệm X/Y và cách lượng hóa (2.1), lý thuyết nền tảng + tiểu kết (2.2), tổng quan thực
  nghiệm quốc tế → Việt Nam từ bảng ≥50 nghiên cứu + tiểu kết 3 khoảng trống (2.3).
- Chương 3: dữ liệu & định nghĩa biến kèm Bảng 3.1 đúng 5 cột (Loại biến | Tên biến | Ký hiệu | Cách đo/Đơn vị |
  Nguồn), mô hình nghiên cứu, và từng phương pháp theo cấu trúc 3 phần (mục tiêu/ưu điểm → thiết lập/kiểm định/
  ước lượng → ý nghĩa kinh tế/thực tiễn) theo [research-design.md](references/research-design.md).
- Chương 4 (Bước 3 chỉ đặt khung `[CHỜ DỮ LIỆU — Bước 5]`): đặc tính dữ liệu (mô tả + ADF/PP/JB), kết quả
  theo từng khối mô hình thật của đề tài, kiểm định bổ trợ, độ vững ≥2 kịch bản, thảo luận. Với đề tài định
  tính/thuần lý thuyết, thay khối kiểm định định lượng bằng khung phân tích phù hợp (không bắt buộc ADF/PP/JB).
- Chương 5: dự thảo kết luận theo từng giả thuyết + khung hàm ý (5.2.1 cơ quan quản lý/chính sách → 5.2.2
  tổ chức/doanh nghiệp/định chế liên quan → 5.2.3 cá nhân/người thực hành; đề tài tài chính dùng định chế tài
  chính → nhà đầu tư) + hạn chế (chưa khẳng định kết quả chưa có).
- Văn phong ngôi thứ ba (trừ Lời cam đoan), APA 7th biến thể UEH khớp 100% giữa thân bài và danh mục;
  bảng/hình đánh số theo chương. Tài liệu tham khảo trích đúng các nghiên cứu đã kiểm chứng ở Bước 2.
- Trước khi viết: ghi mẫu áp dụng vào `00_admin/ueh-format-source.md` (mẫu applied đính kèm trong skill +
  ngày áp dụng; nếu UEH ban hành văn bản chính thức mới hơn thì văn bản chính thức thắng).
- Viết xong chạy `check --stage outline --update-state` (phải đạt ≥5000 từ, đủ bảng 50, đủ mục bắt buộc),
  báo cáo ngắn kèm đường dẫn file và **dừng chờ người dùng review**.

## Bước 4 — Thư mục chủ đề

Đã được scaffold ở Bước 0 bằng `init`; trước Bước 3 phải bảo đảm cây thư mục tồn tại trong research-root
(người dùng gọi Agent thì `<Agent>/<slug-chủ-đề>/`). Mọi tài nguyên (bài viết, PDF hợp pháp, dữ liệu, code,
hình) chỉ lưu trong thư mục này theo đúng cây thư mục; không rải file ra ngoài.

## Bước 5 — Thực thi nghiên cứu (chỉ sau approve)

Chỉ khi người dùng nói rõ approve/cho chạy (ghi `approve --gate execution` vào STATE), mới:

1. Thu thập dữ liệu đúng phương pháp ở Chương 3: nguồn công khai/API/crawl hợp lệ/khảo sát được duyệt;
   lưu raw bất biến vào `04_data/raw/`, bản đã xử lý vào `04_data/processed/`, từ điển dữ liệu và sổ nguồn
   (`04_data/sources.csv`) ghi URL, ngày lấy, điều kiện sử dụng. Code Python trong `05_code/` (crawl idempotent,
   seed cố định, `requirements.txt`), theo [execution-python.md](references/execution-python.md).
2. Chạy mô hình/kiểm định giả thuyết; lưu output máy đọc được vào `07_results/` (nếu có) hoặc `06_figures/`
   cho hình; **mọi hình kết quả xuất ra PNG (và SVG khi cần) vào `06_figures/`**, đăng ký trong
   `06_figures/figure-index.csv` (file, dữ liệu nguồn, script sinh ra, ý nghĩa).
3. Không sửa kết quả cho đẹp: kết quả âm/trái giả thuyết vẫn báo cáo trung thực kèm diễn giải.

## Bước 6 — Điền kết quả + hàm ý chính sách vào bài

- Tạo `03_manuscript/01-paper-full.md` từ đề cương Bước 3: điền Chương 4 (đặc tính dữ liệu, kết quả theo từng
  khối mô hình, độ vững, thảo luận; bảng/hình trích từ `06_figures/`), chốt Tóm tắt & Abstract bằng kết quả
  thật, đối chiếu từng giả thuyết ở Mục 5.1 (chấp nhận/bác bỏ/phần), hạn chế ở 5.3.
- Viết **hàm ý chính sách/quản trị** theo [policy-implications.md](references/policy-implications.md) đúng thứ
  tự mẫu: 5.2.1 cho **nhà nước/cơ quan quản lý**, 5.2.2 cho **tổ chức/doanh nghiệp/định chế liên quan**,
  5.2.3 cho **cá nhân/người thực hành** (đề tài tài chính: định chế tài chính → nhà đầu tư) — mỗi hàm ý gắn
  với kết quả/bảng/hình/giả thuyết cụ thể (không viết hàm ý chung chung không nguồn gốc), kèm điều kiện áp
  dụng và rủi ro.
- Chạy `check --stage full --update-state`, rà soát trích dẫn khớp bảng 50, rà soát placeholder `[CHỜ DỮ LIỆU]` phải hết,
  báo cáo cuối ngắn: đường dẫn bài hoàn chỉnh, số nghiên cứu đã kiểm chứng, số hình, gate đã đạt, hạn chế còn lại.

## Bước 7 — Xuất bản vào repo share (tuỳ chọn, chỉ khi người dùng đồng ý)

- Chỉ chạy sau khi `check --stage full` đạt và người dùng đồng ý đưa bài lên repo share.
- Repo share mặc định: `D:\git\github.com\lvhanh270597\ai-it-thesis-portfolio` (public), thư mục
  `papers/`.
- **Tên thư mục và tên file trong repo share luôn dùng tiếng Anh** (kể cả khi nội dung bài viết bằng tiếng
  Việt): chữ thường, không dấu, nối bằng `-` (kebab-case). Ví dụ: `papers/gold-9999-basis-and-short-world-gold.md`,
  `papers/image/vang-9999/fig-4-1-premium-9999.png`; không đặt `bai-nghien-cuu/`, `hinh/`, `cai-toi/`,
  `hinh-4-1-...png`. `<slug-tiếng-anh>` là tên file bài viết; `<slug-vắn>` là thư mục ảnh (vd. `vang-9999`,
  `ai-it`, `self`).
- Copy `03_manuscript/01-paper-full.md` thành `papers/<slug-tiếng-anh>.md`.
- **Copy ảnh được bài tham chiếu:** lấy toàn bộ file ảnh mà bài dùng (thường ở `06_figures/`, chỉ các file
  thực sự được chèn, không copy cả thư mục rác) sang `papers/image/<slug-vắn>/`; giữ tên file nếu đã là tiếng
  Anh kebab-case, nếu chưa (tên tiếng Việt, `hinh-...`) thì đổi sang tên tiếng Anh kebab-case (vd.
  `fig-4-1-premium-9999.png`). **Trong bản `.md` của repo share, đổi mọi đường dẫn ảnh thành đường dẫn tương đối
  `image/<slug-vắn>/<tên-file>.png`** (tính từ `papers/`), kèm alt text/caption đúng số hiệu Hình.
- **Trước khi copy, làm sạch bản xuất bản:** bỏ mọi ghi chú quy trình nội bộ (trạng thái, gate, checkpoint,
  "Bước N", "tạm thời", placeholder kiểu `[...]`), mọi đường dẫn nội bộ như `00_admin/`, `02_literature/`,
  `04_data/`, `05_code/`, `06_figures/`, `07_results/`; dùng "bài nghiên cứu" thay "luận văn" (giữ cụm
  "format luận văn hướng ứng dụng UEH" ở bìa); rà mục lục khớp heading và thứ tự mục; kiểm tra từng ảnh
  bằng đường dẫn tương đối tồn tại thật (không để `../06_figures/`, đường dẫn tuyệt đối hay tên file cũ).
- Cập nhật `README.md` ở gốc repo: thêm đúng 1 dòng vào bảng `Tệp | Đề tài` (link tới `papers/<slug-tiếng-anh>.md`
  + tiêu đề đề tài). README giữ tối giản — chỉ nói tệp gì và đề tài gì; không thêm ghi chú lịch sử, không
  giải thích quy trình.
- Commit & push lên `origin/main`, kiểm tra `git status` sạch (ảnh PNG phải được `git add`), rồi báo lại
  link/commit. Kiểm tra nhanh: số ảnh trong thư mục `papers/image/<slug-vắn>/` bằng số thẻ `![...](image/...)`
  trong bài và mọi đích ảnh tồn tại; không còn tên thư mục/file tiếng Việt trong repo share.

## Báo cáo cho người dùng

Ngắn gọn theo từng gate: đã làm gì, file ở đâu, số liệu kiểm chứng (số từ, số nghiên cứu verified, số hình),
và đúng một hành động chờ duyệt ở cuối. Không dán toàn văn trí nhớ/bài viết vào chat.

## Quy tắc giao tài liệu duyệt trong thread (BẮT BUỘC — chốt 15/12/2026)

Mỗi gate cần người dùng duyệt (domain, outline_review, execution) phải giao tài liệu **ngay trong thread
đang hỏi**, không chỉ báo đường dẫn file:

1. Mở/hiển thị file Markdown cần duyệt cho người dùng trong ứng dụng (công cụ file/trình duyệt của phiên:
   gọi `browser.tabs.open({ path })` trả `shown:"file"`; nếu không có browser thì đưa nội dung/gói duyệt đầy
   đủ hơn vào chat kèm đường dẫn file). Đồng thời đưa vào chat một
   **gói duyệt (review packet)** đủ đọc và quyết định: tiêu đề/câu hỏi, giả định diễn giải, giả thuyết hoặc
   quyết định chính, phương pháp/chi phí liên quan, phần còn placeholder/giới hạn, và số liệu kiểm chứng
   (số từ, số nghiên cứu verified, số hình). File dài thì gói duyệt trong chat + toàn văn qua file hiển thị;
   **chỉ nêu đường dẫn là chưa giao tài liệu**.
2. Ngay sau đó hỏi duyệt bằng công cụ question với các lựa chọn tường minh (tối thiểu: "Đồng ý — chạy tiếp",
   "Sửa rồi mới chạy", "Chưa duyệt"). Chỉ khi người dùng bấm/chọn đồng ý (hoặc nhắn approve tường minh) mới
   ghi gate vào `STATE.json` bằng `approve` và tiếp tục bước sau. Im lặng/không trả lời = chưa duyệt.
