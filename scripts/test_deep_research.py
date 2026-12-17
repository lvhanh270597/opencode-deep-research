import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "deep_research.py"

FIELDS = ["id", "title", "authors", "year", "venue", "doi_or_url", "data_summary",
          "method_summary", "key_finding", "relevance", "verified", "verified_at", "verified_via", "notes"]


def run(*args, cwd=None):
    return subprocess.run(
        [sys.executable, "-X", "utf8", "-B", str(SCRIPT), *args],
        capture_output=True, text=True, encoding="utf-8", cwd=cwd,
    )


def fill_literature(project, n=50):
    csv_path = project / "02_literature" / "literature-50.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for i in range(1, n + 1):
            w.writerow({"id": f"LIT{i:03d}", "title": f"T{i}", "authors": "A", "year": "2020",
                        "venue": "V", "doi_or_url": f"https://doi.org/10.0/{i}", "data_summary": "D",
                        "method_summary": "M", "key_finding": "K", "relevance": "R",
                        "verified": "true", "verified_at": "2026-01-01", "verified_via": "publisher", "notes": ""})


def prepare_outline_pass(project):
    outline = project / "03_manuscript" / "00-paper-outline-UEH.md"
    outline.write_text(outline.read_text(encoding="utf-8") + "\n" + " ".join(["tu"] * 5010), encoding="utf-8")
    return outline


def write_full_paper(project, outline, with_figure=True):
    if with_figure:
        (project / "06_figures" / "hinh-4-1.png").write_bytes(b"fake-png")
        with (project / "06_figures" / "figure-index.csv").open("a", encoding="utf-8") as f:
            f.write("hinh-4-1.png,figures.py,data.csv,Hinh 4.1,test\n")
    full_text = outline.read_text(encoding="utf-8").replace("[CHỜ DỮ LIỆU — Bước 5]", "Đã điền")
    full_text += "\n## Kết quả nghiên cứu\nĐã kiểm định.\n"
    (project / "03_manuscript" / "01-paper-full.md").write_text(full_text, encoding="utf-8")


class TestDeepResearch(unittest.TestCase):
    def test_slugify_vietnamese(self):
        sys.path.insert(0, str(HERE))
        from deep_research import slugify
        self.assertEqual(slugify("Ảnh hưởng chính sách tiền tệ đến tiết kiệm!"), "anh-huong-chinh-sach-tien-te-den-tiet-kiem")
        self.assertEqual(slugify("Đà Nẵng — 2026"), "da-nang-2026")

    def test_full_flow(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run("init", "--root", tmp, "--question", "Câu hỏi mẫu?", "--domain", "Kinh tế học")
            self.assertEqual(r.returncode, 0, r.stderr)
            project = Path(tmp) / "cau-hoi-mau"
            self.assertTrue((project / "03_manuscript" / "00-paper-outline-UEH.md").exists())
            outline_text = (project / "03_manuscript" / "00-paper-outline-UEH.md").read_text(encoding="utf-8")
            # Skeleton mac dinh la format luan van huong ung dung UEH (linh hoat nganh/huong/ma so)
            for marker in ["TÓM TẮT", "ABSTRACT", "8340201", "[NGÀNH", "Kết cấu của bài nghiên cứu",
                           "CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU", "Bảng 3.1", "4.5 Kiểm định tính bền vững",
                           "5.2.2 Đối với các tổ chức/doanh nghiệp/định chế liên quan"]:
                self.assertIn(marker, outline_text)

            # Outline incomplete -> exit 3
            r = run("check", "--project", str(project), "--stage", "outline", "--min-words", "10")
            self.assertEqual(r.returncode, 3)

            # Fill 50 verified rows + enough words -> outline pass, update-state writes counts/stage
            fill_literature(project)
            outline = prepare_outline_pass(project)
            r = run("check", "--project", str(project), "--stage", "outline", "--update-state")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            state = json.loads((project / "STATE.json").read_text(encoding="utf-8"))
            self.assertEqual(state["stage"], "awaiting_review")
            self.assertGreaterEqual(state["counts"]["words_outline"], 5010)

            # approve execution gate, then full needs figures + full paper without placeholder
            r = run("approve", "--project", str(project), "--gate", "execution", "--note", "test approve")
            self.assertEqual(r.returncode, 0, r.stderr)
            state = json.loads((project / "STATE.json").read_text(encoding="utf-8"))
            self.assertEqual(state["gates"]["execution"], "approved")
            self.assertEqual(state["stage"], "executing")

            write_full_paper(project, outline, with_figure=True)
            r = run("check", "--project", str(project), "--stage", "full", "--update-state")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            state = json.loads((project / "STATE.json").read_text(encoding="utf-8"))
            self.assertEqual(state["stage"], "done")
            self.assertEqual(state["counts"]["figures"], 1)

    def test_init_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            run("init", "--root", tmp, "--question", "Q?")
            r = run("init", "--root", tmp, "--question", "Q?")
            self.assertEqual(r.returncode, 2)

    def test_default_root_and_force_recreate(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run("init", "--question", "Chủ đề mặc định?", cwd=tmp)
            self.assertEqual(r.returncode, 0, r.stderr)
            project = Path(tmp) / "chu-de-mac-dinh"
            self.assertTrue((project / "STATE.json").exists())
            (project / "stale.txt").write_text("x", encoding="utf-8")
            r = run("init", "--question", "Chủ đề mặc định?", "--force", cwd=tmp)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertFalse((project / "stale.txt").exists())
            self.assertTrue((project / "STATE.json").exists())

    def test_approve_updates_stage(self):
        with tempfile.TemporaryDirectory() as tmp:
            run("init", "--root", tmp, "--question", "Q?")
            project = Path(tmp) / "q"
            run("approve", "--project", str(project), "--gate", "domain", "--note", "ok")
            state = json.loads((project / "STATE.json").read_text(encoding="utf-8"))
            self.assertTrue(state["domain_confirmed"])
            self.assertEqual(state["stage"], "planning")
            run("approve", "--project", str(project), "--gate", "outline_review", "--note", "ok")
            state = json.loads((project / "STATE.json").read_text(encoding="utf-8"))
            self.assertEqual(state["stage"], "outline_approved")

    def test_full_min_figures_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            run("init", "--root", tmp, "--question", "Đề tài định tính?")
            project = Path(tmp) / "de-tai-dinh-tinh"
            fill_literature(project)
            outline = prepare_outline_pass(project)
            run("approve", "--project", str(project), "--gate", "execution", "--note", "ok")
            write_full_paper(project, outline, with_figure=False)
            r = run("check", "--project", str(project), "--stage", "full", "--min-figures", "0")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            r = run("check", "--project", str(project), "--stage", "full")
            self.assertEqual(r.returncode, 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
