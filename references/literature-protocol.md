# Giao thức xây dựng bảng ≥50 nghiên cứu (khía cạnh khoa học)

Mục tiêu: ít nhất 50 nghiên cứu nổi tiếng/tiêu biểu nhất về chủ đề, mỗi dòng kiểm chứng được. "Nổi tiếng"
được thao tác hóa bằng bằng chứng có thể ghi lại, không phải cảm tính.

## Nguồn tìm kiếm (dùng nhiều nguồn, ghi log)

Ưu tiên: Google Scholar, Semantic Scholar, Crossref/OpenAlex, PubMed (y sinh), Scopus/Web of Science nếu
có truy cập, thư viện/tạp chí của nhà xuất bản, trang tác giả. Với chủ đề Việt Nam/bản địa: thêm
Google Scholar tiếng Việt, thư viện số đại học, tạp chí trong nước có phản biện. Mọi truy vấn ghi vào
`02_literature/search-log.csv`: `ngay, co_so_du_lieu, truy_van, so_ket_qua, ghi_chu`.

## Tiêu chí chọn (ghi rõ trong research-plan trước khi lọc)

- Liên quan trực tiếp tới câu hỏi/giả thuyết (không lấy bài chỉ vì nổi tiếng ở lĩnh vực khác).
- Tín hiệu "nổi tiếng/tiêu biểu": trích dẫn cao trong lĩnh vực (ghi nguồn số trích dẫn + ngày xem),
  đăng trên tạp chí uy tín/phản biện, vào danh sách kinh điển/metas-review, hoặc được nhiều nghiên cứu
  sau dùng làm khung. Kết hợp cả bài kinh điển cũ và bài mới (khuyến nghị có mặt nghiên cứu trong ~10 năm gần nhất, trừ lĩnh vực chậm).
- Đa dạng: nhiều tác giả/nhóm, nhiều quốc gia/bối cảnh, có cả kết quả trái chiều — tránh 50 bài cùng một
  nhóm tác giả/kết quả một chiều.
- Loại trừ: không có thông tin định danh (tác giả/năm/tạp chí hoặc nhà xuất bản), bài withdraw/retracted,
  trùng lặp (bản conference và bản journal của cùng nghiên cứu chỉ tính một, ghi quan hệ).

## Bảng chỉ điểm — schema `literature-50.csv`

```text
id,title,authors,year,venue,doi_or_url,data_summary,method_summary,key_finding,relevance,verified,verified_at,verified_via,notes
```

- `id`: LIT001… theo thứ tự ưu tiên liên quan.
- `title/authors/year/venue`: đúng như trang nguồn; tác giả liệt kê đủ hoặc "et al." theo chuẩn nguồn.
- `data_summary`: dữ liệu như thế nào — nguồn dữ liệu, cỡ mẫu/đơn vị quan sát, thời gian, quốc gia/bối cảnh.
- `method_summary`: phương pháp chính (thí nghiệm, hồi quy, meta-analysis, định tính…).
- `key_finding`: kết quả nghiên cứu chính, kèm hướng/độ lớn nếu bài báo cáo (không phóng đại).
- `relevance`: vì sao chọn (nền tảng lý thuyết / bằng chứng theo chiều X / đối chứng / phương pháp mẫu).
- `verified`: `true` chỉ sau khi mở DOI/URL/trang nhà xuất bản và đối chiếu tối thiểu tiêu đề + tác giả +
  năm; `verified_via` ghi trang đã đối chiếu; `verified_at` ngày.
- `doi_or_url`: DOI ưu tiên; không có DOI thì URL ổn định tới trang bài.
- Script `check` chỉ đếm dòng `verified=true` và không trùng DOI/URL.

## Khi không tìm đủ 50

Mở rộng lần lượt: từ khóa đồng nghĩa → lĩnh vực kề cận có liên hệ lý thuyết rõ → bài kinh điển được trích
nhiều. Vẫn thiếu thì: (1) ghi trong `search-log.csv` các nguồn đã thử, (2) báo cáo đúng số verified và lý do
(thị trường ngách mới, ít nghiên cứu), (3) hỏi người dùng ở gate REVIEW có chấp nhận số đó hay nới phạm vi.
**Không bao giờ bịa/hợp nhất/sửa năm-tác giả để đủ 50.**

## Toàn văn và ghi chú

Chỉ lưu trong `papers/` toàn văn truy cập hợp pháp (open access, bản tác giả đăng, thư viện được phép).
Bài paywall chỉ lưu metadata + abstract hợp lệ + ghi chú. Mỗi bài chọn vào Chương 2 nên có note trong
`notes/` (1 đoạn: đóng góp, hạn chế, vị trí trong tranh luận).
