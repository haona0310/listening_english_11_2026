# Luyện nghe YouTube: danh sách tính năng

App: https://luyen-nghe-youtube.netlify.app
Mã nguồn: https://github.com/haona0310/listening_english_11_2026 (Netlify tự deploy mỗi lần push lên nhánh `main`)

## 1. Thư viện video (trang đầu)

| Tính năng | Mô tả |
|---|---|
| Ô tìm kiếm | Tìm theo tên video, chủ đề, câu tóm tắt và từ khóa. Gõ không dấu vẫn ra kết quả ("doi song" ra "Đời sống"). Nhiều từ thì video phải khớp tất cả. Phần khớp được tô vàng, có dòng "Tìm thấy N video", có nút ✕ để xóa. Từ khóa được giữ khi bạn mở video rồi quay lại. |
| Lọc trình độ | Tất cả / A · Cơ bản / B · Trung cấp / C · Nâng cao, kèm số video mỗi mức. Kết hợp được với ô tìm kiếm. App nhớ mức đã chọn. |
| Nhóm theo chủ đề | Video xếp theo chủ đề: Học tập & Tập trung, Tâm lý & Thói quen, Giao tiếp & Kỹ năng, Công nghệ & AI, Đời sống hằng ngày (A2). |
| Thẻ video | Ảnh bìa, nhãn trình độ (màu), thời lượng, số đoạn, tốc độ nói (từ/phút), tiến độ "Đã làm x/y đoạn · đúng a/b câu" và thanh tiến độ. |

## 2. Trang học một video

### Trình phát
| Tính năng | Mô tả |
|---|---|
| Video YouTube nhúng | Phát bằng trình phát chính thức của YouTube. App không tải video về. |
| Chế độ **Theo đoạn** | "Nghe đoạn này" phát từ đầu đoạn và tự dừng ở cuối đoạn. Bấm play ngay trên khung YouTube cũng tự dừng ở cuối đoạn. |
| Chế độ **Cả video** | Phát liền mạch đến hết video, không dừng giữa các đoạn. Phần đoạn đang hiển thị (câu hỏi, transcript) tự chuyển theo video nếu bạn chưa chọn đáp án nào. Bấm tab một đoạn khác trong lúc đang phát thì nhảy tới đầu đoạn đó. App nhớ chế độ đã chọn. |
| Dừng / Tiếp tục | Nút Dừng chỉ tạm dừng. Bấm lại thì phát tiếp từ đúng chỗ đó. Ở chế độ Theo đoạn, video vẫn tự dừng ở cuối đoạn sau khi phát tiếp. |
| Lùi 5 giây | Lùi 5 giây và phát tiếp (chế độ Theo đoạn thì không lùi quá đầu đoạn). |
| Tốc độ | Đổi vòng 1x → 0.75x → 0.9x. |
| Ẩn hình | Che hình để chỉ luyện nghe. Trên điện thoại, khung video thu thành thanh mỏng. App nhớ lựa chọn. |

### Nội dung học
| Tính năng | Mô tả |
|---|---|
| Tóm tắt video | Tổng quan, các ý chính (mỗi ý có nút nhảy tới đoạn tương ứng), 8 từ khóa cần biết trước khi nghe. Thu gọn được, app nhớ trạng thái (trên điện thoại mặc định thu gọn). |
| Chia đoạn | Mỗi video chia thành các đoạn 1–2 phút theo ý. Tab "Đoạn 1, 2, 3…" có dấu ✓ khi đã làm. |
| Transcript song ngữ | Anh – Việt, nằm trên phần câu hỏi, tự cuộn và tô viền câu đang phát. Bấm vào câu nào thì nghe lại câu đó. Có nút "Ẩn nghĩa" (giấu tiếng Việt) và "Ẩn" (giấu cả transcript để luyện nghe), app nhớ lựa chọn. |
| Câu hỏi A–D | 3–5 câu mỗi đoạn, gồm các dạng Ý chính / Chi tiết / Suy luận / Từ trong ngữ cảnh. Vị trí đáp án đúng được xáo đều A–D. |
| Gợi ý | Nút "Xem ý chính đoạn (gợi ý)" trước khi nộp bài. |
| Nộp bài & chấm điểm | Hiện đúng/sai, giải thích bằng tiếng Việt (chỉ ra đáp án bẫy), mốc "Manh mối" bấm vào để nghe lại đúng câu chứa đáp án, và câu manh mối được tô vàng trong transcript. Có nút Làm lại và Đoạn tiếp. |
| Lưu tiến độ | Lưu điểm cao nhất mỗi đoạn trong trình duyệt (mỗi máy, mỗi trình duyệt lưu riêng). |

### Trên điện thoại
| Tính năng | Mô tả |
|---|---|
| Thanh điều khiển dưới cùng | ‹ Đoạn trước · ⟲ 5 giây · ▶ Nghe / ❚❚ Dừng / ▶ Tiếp tục · Tốc độ · Ẩn hình · Đoạn sau ›. |
| Video dính đầu màn hình | Khi cuộn xuống câu hỏi, video vẫn nằm ở đầu màn hình. |
| Nút to, dễ bấm | Mọi nút cao từ 44px trở lên. Tự cuộn đúng chỗ khi đổi đoạn và khi nộp bài. |

Giao diện tự đổi theo chế độ sáng/tối của máy.

## 3. Dữ liệu và cách thêm video mới

```
index.html                 ← toàn bộ app (chỉ sửa khi thêm tính năng)
data/index.json            ← danh sách video (nhẹ, tải ở trang đầu)
data/videos/<id>.json      ← nội dung từng video, chỉ tải khi mở video đó
tools/level.py             ← chấm trình độ A/B/C (tốc độ nói, % từ ít gặp, độ dài câu)
tools/finalize.py          ← kiểm tra dữ liệu, xáo đáp án, chấm trình độ, cập nhật index.json, tạo từ khóa tìm kiếm
tools/build_a2.py          ← dựng các video A2 từ transcript đã làm sạch
```

Quy trình thêm video:
1. Gửi link YouTube, kèm file SRT nếu có. Nếu không có SRT, Claude lấy phụ đề theo thứ tự:
   - **Ưu tiên:** https://tubetranscript.com/vi (dán link video, lấy transcript kèm mốc thời gian).
   - **Thử tối đa 3 lần.** Nếu không được, quay lại cách cũ: mở video trên YouTube, bấm "Show transcript" và đọc bảng Transcript.
2. Claude làm sạch transcript, chia đoạn, soạn câu hỏi, tóm tắt, ý chính, từ khóa và dịch song ngữ.
3. Chạy `python3 tools/finalize.py data/videos/<id>.json` (thêm `--topic-name "..."` nếu là chủ đề mới).
4. Commit và push lên GitHub, Netlify tự deploy.

### Ghi chú về trình độ
- A/B/C là thang **tương đối** của app: mỗi tiêu chí 0–2 điểm, tổng 0–1 là A, 2–4 là B, 5–6 là C.
- Có thể ghi đè bằng trường `levelOverride` trong file video. Ví dụ, các video của kênh Listening Time được gán A theo nhãn A2 của kênh, dù công cụ chấm là B vì người nói khá nhanh (~160 từ/phút).
- Một số video trong playlist A2 (Nature, Cars and Driving, Elementary School, Reading and Books, 4th of July) có phụ đề tự động bị YouTube nhận nhầm ngôn ngữ (Hà Lan/Việt), còn Museums không có phụ đề, nên không lấy được transcript tiếng Anh và chưa thêm vào app.
