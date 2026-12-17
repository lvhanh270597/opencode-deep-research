# Thiết kế nghiên cứu (Chương 3 theo mẫu UEH hướng Ứng dụng) — đề xuất trước, thực thi sau duyệt

Viết ở Bước 3 thành đề xuất phương pháp đầy đủ theo cấu trúc Chương 3 của mẫu applied; chi tiết hóa ở
Bước 5 đúng như đã duyệt (thay đổi trọng yếu → quay lại gate EXECUTION).

## Cấu trúc bắt buộc

- **3.1. Dữ liệu và định nghĩa biến:** 3.1.1 nguồn dữ liệu và mẫu (giai đoạn, tần suất + lý do chọn,
  nguồn uy tín, tiêu chí đưa vào/loại trừ quan sát, xử lý khuyết/outlier); 3.1.2 cách đo lường từng biến
  kèm **Bảng 3.1** đúng 5 cột: Loại biến | Tên biến | Ký hiệu | Cách đo lường/Đơn vị | Nguồn dữ liệu.
- **3.2. Mô hình nghiên cứu:** phương trình đặc tả tổng quát thay cho tên biến mẫu bằng kí hiệu thật của
  đề tài (vd. `Y_t = f(X_t)`), giải thích cơ sở kinh tế lượng của lựa chọn biến/kiểm soát, và giả thuyết
  tương ứng từng quan hệ.
- **3.3. Phương pháp nghiên cứu:** mỗi phương pháp trình bày 3 phần — (a) mục tiêu và ưu điểm,
  (b) thiết lập mô hình/hàm mục tiêu/công thức toán, kiểm định liên quan (vd. Wald nếu là hồi quy) và kỹ
  thuật ước lượng (Bootstrap/Kernel/Bandwidth nếu dùng), (c) ý nghĩa kinh tế/thực tiễn. Sắp xếp: phương pháp chính,
  phương pháp mở rộng/phân tích theo nhóm-trạng thái, kiểm định bổ trợ. **Chỉ ghi phương pháp sẽ thật sự
  chạy**: không chép ví dụ QR/QQR/CIQ của mẫu nếu thiết kế không dùng; thay bằng phương pháp thật
  (ADF, phân phối cửa sổ, phân vị, mô phỏng...) và ghi rõ tiêu chí chấp nhận/bác bỏ mỗi giả thuyết.
- **Độ vững (Chương 4.5 khi viết kết quả):** tối thiểu 2 kịch bản độc lập — thay biến/thang đo đại diện,
  thay khung thời gian/mẫu con/loại trừ giai đoạn cú sốc — ghi trước ở Chương 3 để Bước 5 chạy đúng.
- **Đạo đức & giới hạn:** ẩn danh, đồng ý tham gia, không thu thập quá mức cần, giới hạn ngoại suy, rủi ro
  lựa chọn mẫu/phương pháp, kế hoạch báo cáo kết quả trái giả thuyết.

## Ba khía cạnh trong thiết kế

- Đời thường và tâm linh được xử lý bằng quan sát/phỏng vấn/chí chứng văn hóa có ghi nguồn bối cảnh; kết quả
  hai khía cạnh này không dùng để "chứng minh" giả thuyết khoa học và ngược lại (xem nguyên tắc 3 ở SKILL.md).
- Nếu câu hỏi có thành phần siêu hình không kiểm chứng được, đặt nó ở phần diễn giải/giá trị, tách riêng
  khỏi phần kiểm định.
