#!/usr/bin/env python3
"""deep-research helper: scaffold a research topic folder, record gates, validate deliverables.

Standard library only. Exit codes: 0 = ok/pass, 2 = structural error, 3 = incomplete (continue research).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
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
    "câu hỏi nghiên cứu",
    "giả thuyết",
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
> Định dạng: luận văn thạc sĩ UEH — đối chiếu văn bản UEH hiện hành tại 00_admin/ueh-format-source.md
> (nếu chưa đối chiếu được, giữ nhãn TẠM THỜI và nêu rõ ở gate review).

## TRÍCH YẾU

TODO: vấn đề, câu hỏi nghiên cứu, phương pháp đề xuất, đóng góp kỳ vọng, từ khóa.

Từ khóa: TODO

## MỤC LỤC

TODO: sinh sau khi viết xong.

## DANH MỤC VIẾT TẮT / BẢNG / HÌNH

TODO

## CHƯƠNG 1: TỔNG QUAN

### 1.1 Lý do chọn đề tài

TODO

### 1.2 Mục tiêu nghiên cứu

TODO

### 1.3 Câu hỏi nghiên cứu

Câu hỏi chính: TODO (diễn giải từ câu hỏi gốc)
Câu hỏi phụ: TODO

### 1.4 Đối tượng và phạm vi nghiên cứu

TODO (đối tượng, không gian, thời gian, dân số/đơn vị quan sát)

### 1.5 Giả thuyết nghiên cứu

TODO (mỗi giả thuyết: biến, chiều kỳ vọng, cơ sở từ Chương 2)

### 1.6 Đóng góp kỳ vọng và kết cấu luận văn

TODO

## CHƯƠNG 2: TỔNG QUAN NGHIÊN CỨU

TODO: phân nhóm tối thiểu 50 nghiên cứu đã kiểm chứng ở 02_literature/literature-50.csv theo
tranh luận/trường phái, nêu kết quả trái chiều và khoảng trống nghiên cứu dẫn tới đề tài này.

## CHƯƠNG 3: CƠ SỞ LÝ THUYẾT, MÔ HÌNH VÀ PHƯƠNG PHÁP NGHIÊN CỨU

### 3.1 Cơ sở lý thuyết

TODO

### 3.2 Mô hình nghiên cứu và giả thuyết chi tiết

TODO

### 3.3 Phương pháp nghiên cứu

TODO: thiết kế, dữ liệu cần thu, biến và thang đo, mô hình phân tích, kiểm định,
quy trình thu thập - xử lý - phân tích, đạo đức nghiên cứu và giới hạn dự kiến.

## CHƯƠNG 4: DỮ LIỆU VÀ KẾT QUẢ NGHIÊN CỨU

[CHỜ DỮ LIỆU — Bước 5] Quy trình xử lý dữ liệu dự kiến: TODO (nguồn, cỡ mẫu, làm sạch).
[CHỜ DỮ LIỆU — Bước 5] Kết quả kiểm định giả thuyết: TODO.
[CHỜ DỮ LIỆU — Bước 5] Hình kết quả: TODO (trích từ 06_figures/ sau Bước 5).

## CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH

### 5.1 Kết luận theo câu hỏi nghiên cứu

TODO

### 5.2 Hạn chế và hướng nghiên cứu tiếp theo

TODO

### 5.3 Hàm ý chính sách

#### Đối với nhà đầu tư

TODO (khung; điền căn cứ kết quả ở Bước 6)

#### Đối với nhà nước / cơ quan quản lý

TODO (khung; điền căn cứ kết quả ở Bước 6)

## TÀI LIỆU THAM KHẢO

TODO: chỉ gồm nghiên cứu đã kiểm chứng trong 02_literature/literature-50.csv, định dạng thống nhất
(mặc định APA nếu văn bản UEH không quy định khác).

## PHỤ LỤC

TODO: bảng 50 nghiên cứu đầy đủ, công cụ thu thập, từ điển biến.
"""


def cmd_init(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    slug = args.slug or slugify(args.topic or args.question)
    project = root / slug
    if project.exists() and any(project.iterdir()) and not args.force:
        print(f"EXISTS {project} — khong ghi de. Dung 'status' de xem tien do, hoac --force neu nguoi dung yeu cau tao lai.")
        return 2
    root.mkdir(parents=True, exist_ok=True)
    for sub in SUBDIRS:
        (project / sub).mkdir(parents=True, exist_ok=True)

    state = {
        "question": args.question,
        "topic": args.topic or args.question,
        "domain": args.domain or "",
        "slug": slug,
        "stage": "intake",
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
                    "# Nguồn chuẩn UEH đã tra cứu\n\nTODO: tên văn bản, cơ quan ban hành, URL, ngày truy cập.\n"
                    "Chưa đối chiếu được thì giữ nhãn TẠM THỜI trong bài (xem references/ueh-format.md của skill).\n")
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

    manuscript = project / "03_manuscript" / ("00-paper-outline-UEH.md" if args.stage == "outline" else "01-paper-full.md")
    words = word_count(manuscript) if manuscript.exists() else 0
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
            figures, fig_problems = count_figures(project)
            problems += fig_problems
            if figures < 1:
                problems.append("chưa có hình kết quả nào được đăng ký trong 06_figures/figure-index.csv")
            if (state.get("gates") or {}).get("execution") != "approved":
                problems.append("gate execution chưa approved (Bước 5 không được chạy trước duyệt)")
        else:
            figures = 0

    report = {
        "stage": args.stage,
        "project": str(project),
        "literature_verified": verified,
        "min_studies": args.min_studies,
        "words": words,
        "min_words": args.min_words,
        "figures": figures if args.stage == "full" else None,
        "problems": problems,
        "pass": not problems,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not problems else 3


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="deep-research helper (scaffold / gates / validate)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init")
    p_init.add_argument("--root", required=True, help="Thu muc goc chua cac de tai (mac dinh: thu muc lam viec hien tai)")
    p_init.add_argument("--question", required=True)
    p_init.add_argument("--topic", default="", help="Chu de de dat ten thu muc; mac dinh suy tu cau hoi")
    p_init.add_argument("--slug", default="", help="Ten thu muc tuy chinh (mac dinh: slug tu topic/cau hoi)")
    p_init.add_argument("--domain", default="")
    p_init.add_argument("--domain-confirmed", action="store_true")
    p_init.add_argument("--force", action="store_true")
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
    p_check.set_defaults(func=cmd_check)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
