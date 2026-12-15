---
name: deep-research
description: Nghiên cứu chuyên sâu từ một câu hỏi đầu vào — xác định lĩnh vực, lập kế hoạch đa khía cạnh (đời thường, tâm linh, khoa học với bảng ≥50 nghiên cứu đã kiểm chứng), viết bài nghiên cứu ≥5000 từ theo mẫu UEH Master of Finance hướng Ứng dụng 5 chương (UEH-8340201), lưu vào thư mục theo chủ đề, và chỉ khi người dùng duyệt mới thu thập dữ liệu bằng Python, trích xuất hình ảnh kết quả và điền kết quả + hàm ý chính sách vào bài.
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

## Sáu bước — tổng quan

| Bước | Việc | Sản phẩm bắt buộc | Dừng ở gate? |
|---|---|---|---|
| 1 | Xác định lĩnh vực + diễn giải câu hỏi | `00_admin/question.md` | **Có** — không chắc thì hỏi lại và dừng |
| 2 | Kế hoạch đa khía cạnh + bảng ≥50 nghiên cứu | `01_plan/research-plan.md`, `02_literature/literature-50.csv` | Không (nhưng báo cáo trước Bước 3) |
| 3 | Đề cương/bài nghiên cứu UEH ≥5000 từ (chưa có dữ liệu/kết quả) | `03_manuscript/00-paper-outline-UEH.md` | **Có** — chờ người dùng review |
| 4 | Tạo thư mục con theo chủ đề trong thư mục gốc nghiên cứu | cây thư mục chuẩn (gọi script `init`) | Không |
| 5 | Thực thi: thu dữ liệu, code Python, hình kết quả | `04_data/`, `05_code/`, `06_figures/` | **Có** — chỉ chạy sau khi người dùng approve |
| 6 | Điền dữ liệu + kết quả + hàm ý chính sách vào bài | `03_manuscript/01-paper-full.md` | Báo cáo cuối + validate |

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

## Bước 3 — Đề cương/bài nghiên cứu theo chuẩn UEH (gate review)

Viết `03_manuscript/00-paper-outline-UEH.md` tối thiểu **5000 từ** theo mẫu UEH **Master of Finance
hướng Ứng dụng (UEH-8340201, 5 chương)** trong [ueh-format.md](references/ueh-format.md) (bản mẫu gốc
đính kèm tại `references/ueh-applied-template-blueprint.md`) và dàn ý/word-budget trong
[manuscript-outline.md](references/manuscript-outline.md):

- Phần mở đầu: trang bìa chính/phụ, lời cam đoan, mục lục đến cấp 3, danh mục kí hiệu/viết tắt và bảng/hình,
  **Tóm tắt & Abstract** (mỗi thứ ~250–350 từ, 4 đoạn chuẩn + từ khóa).
- Chương 1 (1.1–1.8): lý do chọn đề tài, vấn đề nghiên cứu, mục tiêu, câu hỏi đánh số, giả thuyết H1..Hn,
  đóng góp, đối tượng/phạm vi (không gian/thời gian/đơn vị phân tích), kết cấu.
- Chương 2: khái niệm X/Y và cách lượng hóa (2.1), lý thuyết nền tảng + tiểu kết (2.2), tổng quan thực
  nghiệm quốc tế → Việt Nam từ bảng ≥50 nghiên cứu + tiểu kết 3 khoảng trống (2.3).
- Chương 3: dữ liệu & định nghĩa biến kèm Bảng 3.1 đúng 5 cột (Loại biến | Tên biến | Ký hiệu | Cách đo/Đơn vị |
  Nguồn), mô hình nghiên cứu, và từng phương pháp theo cấu trúc 3 phần (mục tiêu/ưu điểm → thiết lập/kiểm định/
  ước lượng → ý nghĩa kinh tế) theo [research-design.md](references/research-design.md).
- Chương 4 (Bước 3 chỉ đặt khung `[CHỜ DỮ LIỆU — Bước 5]`): đặc tính dữ liệu (mô tả + ADF/PP/JB), kết quả
  theo từng khối mô hình thật của đề tài, kiểm định bổ trợ, độ vững ≥2 kịch bản, thảo luận.
- Chương 5: dự thảo kết luận theo từng giả thuyết + khung hàm ý (5.2.1 quản lý nhà nước → 5.2.2 định chế
  tài chính → 5.2.3 nhà đầu tư) + hạn chế (chưa khẳng định kết quả chưa có).
- Văn phong ngôi thứ ba (trừ Lời cam đoan), APA 7th biến thể UEH khớp 100% giữa thân bài và danh mục;
  bảng/hình đánh số theo chương. Tài liệu tham khảo trích đúng các nghiên cứu đã kiểm chứng ở Bước 2.
- Trước khi viết: ghi mẫu áp dụng vào `00_admin/ueh-format-source.md` (mẫu applied đính kèm trong skill +
  ngày áp dụng; nếu UEH ban hành văn bản chính thức mới hơn thì văn bản chính thức thắng).
- Viết xong chạy `check --stage outline` (phải đạt ≥5000 từ, đủ bảng 50, đủ mục bắt buộc), báo cáo ngắn
  kèm đường dẫn file và **dừng chờ người dùng review**. Ghi `STATE.json: outline_review=pending`.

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
- Viết **hàm ý chính sách** theo [policy-implications.md](references/policy-implications.md) đúng thứ tự mẫu:
  5.2.1 cho **nhà nước/cơ quan quản lý**, 5.2.2 cho **định chế tài chính/doanh nghiệp liên quan**, 5.2.3 cho
  **nhà đầu tư** — mỗi hàm ý gắn với kết quả/bảng/hình/giả thuyết cụ thể (không viết hàm ý chung chung không
  nguồn gốc), kèm điều kiện áp dụng và rủi ro.
- Chạy `check --stage full`, rà soát trích dẫn khớp bảng 50, rà soát placeholder `[CHỜ DỮ LIỆU]` phải hết,
  báo cáo cuối ngắn: đường dẫn bài hoàn chỉnh, số nghiên cứu đã kiểm chứng, số hình, gate đã đạt, hạn chế còn lại.

## Báo cáo cho người dùng

Ngắn gọn theo từng gate: đã làm gì, file ở đâu, số liệu kiểm chứng (số từ, số nghiên cứu verified, số hình),
và đúng một hành động chờ duyệt ở cuối. Không dán toàn văn trí nhớ/bài viết vào chat.

## Quy tắc giao tài liệu duyệt trong thread (BẮT BUỘC — chốt 15/12/2026)

Mỗi gate cần người dùng duyệt (domain, outline_review, execution) phải giao tài liệu **ngay trong thread
đang hỏi**, không chỉ báo đường dẫn file:

1. Mở/hiển thị file Markdown cần duyệt cho người dùng trong ứng dụng (công cụ file/trình duyệt của phiên:
   hiện file bằng đường dẫn, vd. browser `tabs.open({path})` trả `shown:"file"`), đồng thời đưa vào chat một
   **gói duyệt (review packet)** đủ đọc và quyết định: tiêu đề/câu hỏi, giả định diễn giải, giả thuyết hoặc
   quyết định chính, phương pháp/chi phí liên quan, phần còn placeholder/giới hạn, và số liệu kiểm chứng
   (số từ, số nghiên cứu verified, số hình). File dài thì gói duyệt trong chat + toàn văn qua file hiển thị;
   **chỉ nêu đường dẫn là chưa giao tài liệu**.
2. Ngay sau đó hỏi duyệt bằng công cụ question với các lựa chọn tường minh (tối thiểu: "Đồng ý — chạy tiếp",
   "Sửa rồi mới chạy", "Chưa duyệt"). Chỉ khi người dùng bấm/chọn đồng ý (hoặc nhắn approve tường minh) mới
   ghi gate vào `STATE.json` bằng `approve` và tiếp tục bước sau. Im lặng/không trả lời = chưa duyệt.
