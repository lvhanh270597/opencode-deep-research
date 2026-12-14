# Thiết kế nghiên cứu (Chương 3) — đề xuất trước, thực thi sau duyệt

Viết ở Bước 3 thành đề xuất phương pháp đầy đủ; chi tiết hóa ở Bước 5 đúng như đã duyệt (thay đổi trọng
yếu → quay lại gate EXECUTION).

## Nội dung tối thiểu

1. **Câu hỏi và giả thuyết:** câu hỏi chính + câu hỏi phụ suy ra từ Chương 2; mỗi giả thuyết ghi: biến độc
   lập/phụ thuộc/biến kiểm soát (nếu có), chiều tác động kỳ vọng, cơ sở lý thuyết/bằng chứng từ bảng 50.
   Giả thuyết dạng định tính (định tính/tình huống) vẫn ghi rõ mệnh đề có thể bác bỏ.
2. **Thiết kế:** định lượng / định tính / hỗn hợp / mô hình dữ liệu thứ cấp / thí nghiệm — chọn theo câu hỏi,
   nêu vì sao các phương án thay thế bị loại.
3. **Dữ liệu cần:** nguồn dự kiến (API, cơ sở dữ liệu mở, crawl, khảo sát, phỏng vấn), đơn vị quan sát,
   cỡ mẫu/mục tiêu thu thập, kỳ thời gian, tần suất, giấy phép/điều kiện truy cập; tiêu chí loại dữ liệu.
4. **Biến/thang đo:** bảng biến (tên, định nghĩa, cách đo, đơn vị, nguồn) → đổ vào `04_data/data-dictionary.md`
   khi thực thi. Thang đo khảo sát: trích nguồn gốc, kiểm định độ tin cậy dự kiến (Cronbach/độ phù hợp).
5. **Mô hình/phân tích:** công thức/mô hình dự kiến, kiểm định giả thuyết, chẩn đoán (đa cộng tuyến, tự
   tương quan, độ tin cậy thang đo…), robustness dự kiến, xử lý missing/outlier.
6. **Quy trình:** thu → làm sạch → phân tích → hình, gắn thư mục `04_data`/`05_code`/`06_figures`.
7. **Đạo đức & giới hạn:** ẩn danh, đồng ý tham gia, không thu thập quá mức cần, giới hạn ngoại suy, rủi ro
   lựa chọn mẫu/phương pháp, kế hoạch báo cáo kết quả trái giả thuyết.

## Ba khía cạnh trong thiết kế

- Đời thường và tâm linh được xử lý bằng quan sát/phỏng vấn/chí chứng văn hóa có ghi nguồn bối cảnh; kết quả
  hai khía cạnh này không dùng để "chứng minh" giả thuyết khoa học và ngược lại (xem nguyên tắc 3 ở SKILL.md).
- Nếu câu hỏi có thành phần siêu hình không kiểm chứng được, đặt nó ở phần diễn giải/giá trị, tách riêng
  khỏi phần kiểm định.
