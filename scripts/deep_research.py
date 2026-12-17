#!/usr/bin/env python3
"""deep-research helper: scaffold a research topic folder, record gates, validate deliverables.

Standard library only. Exit codes: 0 = ok/pass, 2 = structural error, 3 = incomplete (continue research).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

SUBDIRS = [
    "00_admin",
    "01_plan",
    "02_literature/papers",
    "02_literature/notes",
    "03_manuscript",
    "04_data/raw",
    "04_data/processed",
    "05_code",
    "06_figures",
    "07_results/tables",
    "07_results/logs",
]

LITERATURE_FIELDS = [
    "id", "title", "authors", "year", "venue", "doi_or_url",
    "data_summary", "method_summary", "key_finding", "relevance",
    "verified", "verified_at", "verified_via", "notes",
]

REQUIRED_OUTLINE_SECTIONS = [
    "tóm tắt",
    "câu hỏi nghiên cứu",
    "giả thuyết nghiên cứu",
    "phương pháp nghiên cứu",
    "hàm ý chính sách",
    "tài liệu tham khảo",
]

REQUIRED_FULL_SECTIONS = REQUIRED_OUTLINE_SECTIONS + [
    "kết quả nghiên cứu",
]


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def slugify(text: str, max_len: int = 60) -> str:
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    text = text.replace("đ", "d")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    text = re.sub(r"-{2,}", "-", text)
    return text[:max_len].strip("-") or "deep-research"


def word_count(path: Path) -> int:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return 0
    return len(text.split())


def load_state(project: Path) -> dict:
    state_file = project / "STATE.json"
    if not state_file.exists():
        raise SystemExit(f"Missing STATE.json in {project}")
    return json.loads(state_file.read_text(encoding="utf-8"))


def save_state(project: Path, state: dict) -> None:
    state["updated_at"] = now_iso()
    (project / "STATE.json").write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def write_if_absent(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.write_text(content, encoding="utf-8")
    return True


def literature_template() -> str:
    import io

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=LITERATURE_FIELDS)
    writer.writeheader()
    return buf.getvalue()


def outline_template(question: str, domain: str) -> str:
    return f"""# [TIÊU ĐỀ ĐỀ TÀI — điền sau khi chốt lĩnh vực]

> Trạng thái: ĐỀ CƯƠNG BƯỚC 3 (chưa có dữ liệu/kết quả thực nghiệm).
> Câu hỏi gốc: {question}
> Lĩnh vực dự kiến: {domain}
> Định dạng: bài nghiên cứu theo format luận văn hướng ứng dụng UEH (mặc định mẫu Master of Finance
> hướng Ứng dụng, UEH-8340201, 5 chương) — xem 00_admin/ueh-format-source.md.
>
> BỘ GIÁO DỤC VÀ ĐÀO TẠO — ĐẠI HỌC KINH TẾ THÀNH PHỐ HỒ CHÍ MINH
> [HỌ VÀ TÊN HỌC VIÊN] — [TÊN ĐỀ TÀI IN HOA]
> Chuyên ngành: [NGÀNH — mặc định Tài chính] — Hướng đào tạo: [Ứng dụng/Nghiên cứu — mặc định Ứng dụng] — Mã số: [mặc định 8340201]
> [LOẠI BÌA — mặc định ĐỀ ÁN TỐT NGHIỆP THẠC SĨ KINH TẾ] — Người hướng dẫn khoa học: [học hàm, học vị, họ tên]

## LỜI CAM ĐOAN

TODO (trang i: tự thực hiện dưới hướng dẫn; số liệu trung thực; trích dẫn đầy đủ; chưa nộp cho học vị khác).

## MỤC LỤC

TODO: sinh sau khi viết xong (đầy đủ đến cấp mục 3).

## DANH MỤC CÁC KÍ HIỆU, TỪ VIẾT TẮT / BẢNG / HÌNH

TODO (kí hiệu toán + viết tắt; danh mục bảng/hình theo số hiệu chương).

## TÓM TẮT

TODO: 250–350 từ, 4 đoạn (bối cảnh & mục tiêu / dữ liệu & phương pháp / kết quả cốt lõi / kết luận & hàm ý) + 4–5 từ khóa. Ở Bước 3 viết phần dự kiến, chốt lại bằng kết quả thật ở Bước 6.

## ABSTRACT

TODO: bản tiếng Anh tương ứng Tóm tắt + Keywords.

## CHƯƠNG 1: GIỚI THIỆU NGHIÊN CỨU

### 1.1 Lý do chọn đề tài

TODO (bối cảnh, kênh truyền dẫn, tính không đồng nhất, khoảng trống và nhu cầu phương pháp).

### 1.2 Vấn đề nghiên cứu

TODO (3 hạn chế chính của nghiên cứu hiện có so với khoảng trống đề tài sẽ lấp).

### 1.3 Mục tiêu nghiên cứu

Mục tiêu tổng quát: TODO
Mục tiêu cụ thể: TODO (3–4 gạch, gắn trạng thái/nhóm và độ bền)

### 1.4 Câu hỏi nghiên cứu

(1) TODO
(2) TODO
(3) TODO

### 1.5 Giả thuyết nghiên cứu

TODO (H1..Hn tương ứng 1-1 câu hỏi; mỗi giả thuyết kèm cơ sở chiều hướng từ Chương 2)

### 1.6 Đóng góp nghiên cứu

TODO (học thuật + thực tiễn)

### 1.7 Đối tượng và phạm vi nghiên cứu

TODO (đối tượng quan hệ biến; không gian; thời gian và tần suất; đơn vị phân tích; lý do giới hạn dữ liệu)

### 1.8 Kết cấu của bài nghiên cứu

TODO (tóm lược 5 chương)

## CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN

### 2.1 Các khái niệm cơ bản

#### 2.1.1 Khái niệm và cách lượng hóa biến độc lập (X)

TODO (định nghĩa, công thức đo lường chuẩn, biến thể quy mô/toàn cầu-nội địa nếu có)

#### 2.1.2 Khái niệm và cách lượng hóa biến phụ thuộc (Y)

TODO (định nghĩa, công thức tính và lý do chọn thống kê)

### 2.2 Các lý thuyết nền tảng

TODO (3 lý thuyết bổ trợ; sau mỗi lý thuyết nêu dự báo chiều tác động; tiểu kết biện minh mô hình Chương 3)

### 2.3 Tổng quan các nghiên cứu thực nghiệm

#### 2.3.1 Nghiên cứu quốc tế

TODO

#### 2.3.2 Nghiên cứu tại Việt Nam

TODO

#### Tiểu kết Chương 2: khoảng trống nghiên cứu

TODO (3 khoảng trống: bối cảnh mới nổi, cấp độ phân rã, tổ hợp phương pháp; từ tối thiểu 50 nghiên cứu đã kiểm chứng ở 02_literature/literature-50.csv)

## CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU

### 3.1 Dữ liệu và định nghĩa biến

#### 3.1.1 Nguồn dữ liệu và mẫu nghiên cứu

TODO (giai đoạn, tần suất + lý do, nguồn uy tín, tiêu chí mẫu/loại trừ, xử lý khuyết/outlier)

#### 3.1.2 Cách thức đo lường biến số

TODO kèm Bảng 3.1 đúng 5 cột: Loại biến | Tên biến | Ký hiệu | Cách đo lường/Đơn vị | Nguồn dữ liệu

### 3.2 Mô hình nghiên cứu

TODO (phương trình đặc tả tổng quát bằng kí hiệu thật của đề tài; cơ sở lựa chọn biến/kiểm soát)

### 3.3 Phương pháp nghiên cứu

TODO (mỗi phương pháp: (a) mục tiêu & ưu điểm, (b) thiết lập/công thức/kiểm định/kỹ thuật ước lượng, (c) ý nghĩa kinh tế/thực tiễn; chỉ ghi phương pháp sẽ thật sự chạy)

## CHƯƠNG 4: KẾT QUẢ NGHIÊN CỨU VÀ THẢO LUẬN

### 4.1 Kiểm định đặc tính dữ liệu

#### 4.1.1 Thống kê mô tả

[CHỜ DỮ LIỆU — Bước 5] TODO (Mean/Std/Min/Max/Skewness/Kurtosis — Bảng 4.1)

#### 4.1.2 Kiểm định tính dừng và đặc tính phân phối

[CHỜ DỮ LIỆU — Bước 5] TODO (ADF/PP, Jarque–Bera — Bảng 4.2; đề tài định tính thay bằng khung phân tích phù hợp)

### 4.2 Kết quả mô hình định lượng 1

[CHỜ DỮ LIỆU — Bước 5] TODO (toàn mẫu → theo nhóm/trạng thái → tổng hợp; bảng/hình theo chương)

### 4.3 Kết quả mô hình định lượng 2 / phân tích mở rộng

[CHỜ DỮ LIỆU — Bước 5] TODO (phi tuyến/bất đối xứng nếu có; so sánh nhóm; đối chiếu hai mô hình nếu có)

### 4.4 Kết quả mô hình kiểm định bổ trợ

[CHỜ DỮ LIỆU — Bước 5] TODO (nếu thiết kế có)

### 4.5 Kiểm định tính bền vững (Robustness Check)

[CHỜ DỮ LIỆU — Bước 5] TODO (tối thiểu 2 kịch bản độc lập: thay biến/thang đo; thay khung thời gian/mẫu con/loại cú sốc)

### 4.6 Thảo luận kết quả nghiên cứu

[CHỜ DỮ LIỆU — Bước 5] TODO (đối chiếu lý thuyết 2.2 và thực nghiệm 2.3)

## CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH

### 5.1 Kết luận nghiên cứu và trả lời các giả thuyết

TODO (khung ở Bước 3; đối chiếu H1..Hn ở Bước 6)

### 5.2 Hàm ý chính sách và quản trị

#### 5.2.1 Đối với cơ quan quản lý và hoạch định chính sách

TODO (khung; điền căn cứ kết quả ở Bước 6)

#### 5.2.2 Đối với các tổ chức/doanh nghiệp/định chế liên quan (đề tài tài chính: định chế tài chính)

TODO (khung; điền căn cứ kết quả ở Bước 6)

#### 5.2.3 Đối với cá nhân/người thực hành (đề tài tài chính: nhà đầu tư)

TODO (khung; điền căn cứ kết quả ở Bước 6)

### 5.3 Hạn chế của nghiên cứu và hướng phát triển

TODO

## TÀI LIỆU THAM KHẢO

TODO: APA 7th biến thể UEH, A–Z, khớp 100% trích dẫn; chỉ gồm nghiên cứu đã kiểm chứng trong 02_literature/literature-50.csv.

## PHỤ LỤC

TODO: bảng 50 nghiên cứu đầy đủ, công cụ thu thập, từ điển biến.
"""


def cmd_init(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    slug = args.slug or slugify(args.topic or args.question)
    project = root / slug
    if project.exists() and any(project.iterdir()):
        if not args.force:
            print(f"EXISTS {project} — khong ghi de. Dung 'status' de xem tien do, hoac --force neu nguoi dung yeu cau tao lai.")
            return 2
        shutil.rmtree(project)
    root.mkdir(parents=True, exist_ok=True)
    for sub in SUBDIRS:
        (project / sub).mkdir(parents=True, exist_ok=True)

    state = {
        "question": args.question,
        "topic": args.topic or args.question,
        "domain": args.domain or "",
        "slug": slug,
        "stage": "planning" if args.domain_confirmed else "intake",
        "domain_confirmed": bool(args.domain_confirmed),
        "gates": {"domain": "confirmed" if args.domain_confirmed else "pending",
                  "outline_review": "pending", "execution": "pending"},
        "counts": {"literature_verified": 0, "words_outline": 0, "words_full": 0, "figures": 0},
        "created_at": now_iso(),
        "updated_at": now_iso(),
    }
    (project / "STATE.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    write_if_absent(project / "00_admin" / "question.md", f"""# Câu hỏi và lĩnh vực

- Câu hỏi gốc của người dùng: {args.question}
- Lĩnh vực dự kiến: {args.domain or 'CHƯA CHỐT — cần xác nhận ở Bước 1 nếu mơ hồ'}
- Diễn giải đã confirm: TODO (điền sau khi người dùng xác nhận nếu phải hỏi lại)
- Đối tượng/phạm vi (không gian, thời gian, dân số): TODO
""")
    write_if_absent(project / "00_admin" / "approvals.md", "# Nhật ký duyệt (gate)\n\nGhi mỗi lần người dùng duyệt: ngày, gate, nội dung.\n")
    write_if_absent(project / "00_admin" / "ueh-format-source.md",
                    "# Nguồn chuẩn UEH đã tra cứu\n\n"
                    "Format mặc định của skill: bài nghiên cứu theo format luận văn hướng ứng dụng UEH — mẫu Master of Finance\n"
                    "hướng Ứng dụng (UEH-8340201, 5 chương), bản đính kèm trong skill tại references/ueh-applied-template-blueprint.md.\n"
                    "Ngành/hướng/mã số/loại bìa điền theo đề tài thực tế nếu khác mặc định.\n"
                    "Ghi thêm nếu có văn bản UEH chính thức mới hơn được đối chiếu: tên văn bản, cơ quan ban hành, URL, ngày truy cập.\n")
    write_if_absent(project / "01_plan" / "research-plan.md", """# Kế hoạch nghiên cứu đa khía cạnh

## 1. Khía cạnh đời thường
TODO: biểu hiện hằng ngày, thực tiễn, ví dụ, tác động.

## 2. Khía cạnh tâm linh
TODO: niềm tin/giá trị/truyền thống liên quan — trình bày trung lập, tách khỏi kiểm chứng thực nghiệm.

## 3. Khía cạnh khoa học (chủ lực)
TODO: chiến lược tìm tối thiểu 50 nghiên cứu, cơ sở dữ liệu, từ khóa, tiêu chí chọn/loại.
Bảng chỉ điểm: ../02_literature/literature-50.csv (xem literature-protocol.md của skill).

## Câu hỏi phụ / giả thuyết khởi bộ
TODO

## Timeline và gate
TODO: Bước 1 domain -> Bước 2 bảng 50 -> Bước 3 >=5000 từ -> gate REVIEW -> (duyệt) Bước 5 -> Bước 6 điền kết quả + hàm ý chính sách.
""")
    write_if_absent(project / "02_literature" / "literature-50.csv", literature_template())
    write_if_absent(project / "02_literature" / "search-log.csv", "ngay,co_so_du_lieu,truy_van,so_ket_qua,ghi_chu\n")
    write_if_absent(project / "03_manuscript" / "00-paper-outline-UEH.md", outline_template(args.question, args.domain or "TODO"))
    write_if_absent(project / "04_data" / "data-dictionary.md", "# Từ điển dữ liệu\n\nTODO: biến, định nghĩa, đơn vị, kỳ, nguồn.\n")
    write_if_absent(project / "04_data" / "sources.csv",
                    "nguon,url,ngay_lay,dinh_nghia_ky_don_vi,giay_phep_dieu_kien,file_luu,fallback_reason\n")
    write_if_absent(project / "05_code" / "requirements.txt", "# Ghi thu vien dung that khi chay Buoc 5.\n")
    write_if_absent(project / "05_code" / "README.md", "# Chạy lại pipeline (Bước 5)\n\nTODO: thứ tự script, lệnh chạy, dữ liệu đầu vào/đầu ra.\n")
    write_if_absent(project / "06_figures" / "figure-index.csv",
                    "figure_file,script,data_source,title_in_paper,meaning_one_line\n")
    print(f"INIT {project}")
    return 0


def count_verified(project: Path) -> tuple[int, list[str]]:
    csv_path = project / "02_literature" / "literature-50.csv"
    problems: list[str] = []
    if not csv_path.exists():
        return 0, [f"thiếu {csv_path}"]
    verified = 0
    seen: set[str] = set()
    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {"title", "authors", "year", "doi_or_url", "data_summary", "key_finding", "verified"}
        if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
            problems.append(f"literature-50.csv thiếu cột bắt buộc: {sorted(required - set(reader.fieldnames or []))}")
            return 0, problems
        for i, row in enumerate(reader, start=2):
            if not (row.get("verified") or "").strip().lower().startswith(("true", "1", "yes")):
                continue
            missing = [c for c in ("title", "authors", "year", "doi_or_url", "data_summary", "key_finding")
                       if not (row.get(c) or "").strip()]
            if missing:
                problems.append(f"dòng {i}: verified nhưng thiếu {missing}")
                continue
            key = (row.get("doi_or_url") or "").strip().lower()
            if key in seen:
                problems.append(f"dòng {i}: DOI/URL trùng {key}")
                continue
            seen.add(key)
            verified += 1
    return verified, problems


def count_figures(project: Path) -> tuple[int, list[str]]:
    idx = project / "06_figures" / "figure-index.csv"
    problems: list[str] = []
    if not idx.exists():
        return 0, [f"thiếu {idx}"]
    n = 0
    with idx.open(encoding="utf-8-sig", newline="") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            fname = (row.get("figure_file") or "").strip()
            if not fname:
                continue
            if not (project / "06_figures" / fname).exists():
                problems.append(f"figure-index dòng {i}: file không tồn tại {fname}")
                continue
            n += 1
    return n, problems


def cmd_status(args: argparse.Namespace) -> int:
    project = Path(args.project).expanduser().resolve()
    state = load_state(project)
    verified, _ = count_verified(project)
    outline = project / "03_manuscript" / "00-paper-outline-UEH.md"
    full = project / "03_manuscript" / "01-paper-full.md"
    figures, _ = count_figures(project)
    print(json.dumps({
        "project": str(project),
        "stage": state.get("stage"),
        "domain": state.get("domain"),
        "domain_confirmed": state.get("domain_confirmed"),
        "gates": state.get("gates"),
        "literature_verified": verified,
        "words_outline": word_count(outline) if outline.exists() else 0,
        "words_full": word_count(full) if full.exists() else 0,
        "figures": figures,
        "updated_at": state.get("updated_at"),
    }, ensure_ascii=False, indent=2))
    return 0


def cmd_approve(args: argparse.Namespace) -> int:
    project = Path(args.project).expanduser().resolve()
    state = load_state(project)
    gates = state.setdefault("gates", {})
    if args.gate not in gates:
        print(f"Gate không hợp lệ: {args.gate} (chấp nhận: domain, outline_review, execution)", file=sys.stderr)
        return 2
    gates[args.gate] = "approved"
    if args.gate == "domain":
        state["domain_confirmed"] = True
        if state.get("stage") in (None, "intake"):
            state["stage"] = "planning"
    if args.gate == "outline_review":
        state["stage"] = "outline_approved"
    if args.gate == "execution":
        state["stage"] = "executing"
    save_state(project, state)
    log = project / "00_admin" / "approvals.md"
    with log.open("a", encoding="utf-8") as f:
        f.write(f"\n- {now_iso()} | gate={args.gate} | {args.note or 'approved'}\n")
    print(f"APPROVED gate={args.gate} project={project}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    project = Path(args.project).expanduser().resolve()
    if not (project / "STATE.json").exists():
        print(f"STRUCTURE_ERROR missing STATE.json in {project}", file=sys.stderr)
        return 2
    state = load_state(project)
    problems: list[str] = []
    verified, lit_problems = count_verified(project)
    problems += lit_problems
    if verified < args.min_studies:
        problems.append(f"literature verified {verified} < {args.min_studies}")

    outline = project / "03_manuscript" / "00-paper-outline-UEH.md"
    full = project / "03_manuscript" / "01-paper-full.md"
    manuscript = outline if args.stage == "outline" else full
    words = word_count(manuscript) if manuscript.exists() else 0
    figures, fig_problems = count_figures(project)
    if not manuscript.exists():
        problems.append(f"thiếu bài viết: {manuscript}")
    else:
        if words < args.min_words:
            problems.append(f"số từ {words} < {args.min_words} ({manuscript.name})")
        text = manuscript.read_text(encoding="utf-8").lower()
        needed = REQUIRED_OUTLINE_SECTIONS if args.stage == "outline" else REQUIRED_FULL_SECTIONS
        for section in needed:
            if section not in text:
                problems.append(f"thiếu mục bắt buộc: '{section}'")
        if args.stage == "full":
            if "[chờ dữ liệu" in text:
                problems.append("bài full vẫn còn placeholder [CHỜ DỮ LIỆU …]")
            if args.min_figures > 0:
                problems += fig_problems
                if figures < args.min_figures:
                    problems.append(
                        f"chưa đủ hình kết quả đăng ký trong 06_figures/figure-index.csv ({figures} < {args.min_figures})"
                    )
            if (state.get("gates") or {}).get("execution") != "approved":
                problems.append("gate execution chưa approved (Bước 5 không được chạy trước duyệt)")

    state_updated = False
    if args.update_state:
        state["counts"] = {
            "literature_verified": verified,
            "words_outline": word_count(outline) if outline.exists() else 0,
            "words_full": word_count(full) if full.exists() else 0,
            "figures": figures,
        }
        if not problems:
            if args.stage == "outline":
                state["stage"] = "awaiting_review"
            elif (state.get("gates") or {}).get("execution") == "approved":
                state["stage"] = "done"
        save_state(project, state)
        state_updated = True

    report = {
        "stage": args.stage,
        "project": str(project),
        "literature_verified": verified,
        "min_studies": args.min_studies,
        "words": words,
        "min_words": args.min_words,
        "figures": figures if args.stage == "full" else None,
        "min_figures": args.min_figures if args.stage == "full" else None,
        "state_updated": state_updated,
        "problems": problems,
        "pass": not problems,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not problems else 3


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="deep-research helper (scaffold / gates / validate)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init")
    p_init.add_argument("--root", default=".", help="Thu muc goc chua cac de tai (mac dinh: thu muc lam viec hien tai)")
    p_init.add_argument("--question", required=True)
    p_init.add_argument("--topic", default="", help="Chu de de dat ten thu muc; mac dinh suy tu cau hoi")
    p_init.add_argument("--slug", default="", help="Ten thu muc tuy chinh (mac dinh: slug tu topic/cau hoi)")
    p_init.add_argument("--domain", default="")
    p_init.add_argument("--domain-confirmed", action="store_true")
    p_init.add_argument("--force", action="store_true", help="Xoa thu muc cu va tao lai tu dau")
    p_init.set_defaults(func=cmd_init)

    p_status = sub.add_parser("status")
    p_status.add_argument("--project", required=True)
    p_status.set_defaults(func=cmd_status)

    p_approve = sub.add_parser("approve")
    p_approve.add_argument("--project", required=True)
    p_approve.add_argument("--gate", required=True, choices=["domain", "outline_review", "execution"])
    p_approve.add_argument("--note", default="")
    p_approve.set_defaults(func=cmd_approve)

    p_check = sub.add_parser("check")
    p_check.add_argument("--project", required=True)
    p_check.add_argument("--stage", required=True, choices=["outline", "full"])
    p_check.add_argument("--min-words", type=int, default=5000)
    p_check.add_argument("--min-studies", type=int, default=50)
    p_check.add_argument("--min-figures", type=int, default=1, help="So hinh toi thieu o stage full (dat 0 neu bai khong can hinh)")
    p_check.add_argument("--update-state", action="store_true", help="Ghi counts (va stage khi dat) vao STATE.json")
    p_check.set_defaults(func=cmd_check)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
