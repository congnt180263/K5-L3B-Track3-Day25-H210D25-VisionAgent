# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** H210D25
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/congnt180263/K5-L3B-Track3-Day25-H210D25-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Thành Công | 2A202603789 | Infra & Sweep Lead | Fork repo, host Qwen3-VL-4B trên Colab T4 + ngrok; `sweep.py` (`find_sweet_spot`); chạy Bước 4 → `token_sweep.csv`; ảnh damage (probe, sweep, main) |
| 2 | Vũ Đình Huy | 2A202603985 | Data & Probe Lead | `geometry.py`, `probe.py`; gom + chuẩn hoá ảnh, gán nhãn `gold.jsonl`; chạy Bước 3 → `convention_probe.json`, `converter.py`; ảnh pod + `abs_missing_damage` |
| 3 | Nguyễn Văn Lên | 2A202604007 | Core Pipeline Lead | Kiểm tra nhất quán decision và evidence box, vẽ overlay, chuẩn bị ca chữ viết tay. |
| 4 | Lê Hải Lân | 2A202603915 | Stress Test & QA Lead | `group_info.json`, `TEAM.md`; `DEFENDED_SYSTEM_PROMPT` (`prompts.py`); chạy stress (Bước 7); tổng hợp `report.md`, QA trước khi nộp; 3 ảnh injection |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## VuDinhHuy-2A202603985

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`) và `src/lab25/probe.py` (`convert_with`, `infer_convention`) ở commit 7382984; 3 ảnh `probe_pod`, `pod_01`, `abs_missing_damage`; sắp xếp lại 4 ảnh vào đúng split (a64e8a9); chuẩn hoá 13 ảnh bằng `prepare_images.py` (069c33f); gán nhãn `gold.jsonl` cho 13 ảnh (4c68816); chạy probe, điền `submission/converter.py`, `convention_probe.json` (0ed1026); mục 1 và 2 của `report.md`.
- Điều đã hiểu được: quy ước toạ độ của model phải đo trên endpoint thật, không đoán theo tài liệu. Thử 6 giả thuyết scale × order và so mean IoU với gold cho kết luận rõ (norm1000/xyxy 0.63 so với 0.01). IoU thấp chưa chắc do sai quy ước: ở `probe_invoice` model khoanh đúng trục y nhưng chỉ lấy số tiền, còn gold lấy cả nhãn TOTAL. Gold box và SHA-256 phải chốt sau `prepare_images.py`, vì sửa ảnh sau khi gán nhãn sẽ làm nhãn mất hiệu lực.
- Khó khăn và cách xử lý: một số ảnh nhóm gửi lên nằm ngoài thư mục split hoặc có khoảng trắng trong tên, nên `check` và `annotate_boxes.py` không thấy; đã chuyển vào đúng split và sửa tên trước khi gán nhãn. Ảnh injection ban đầu thiếu token category (`img_injection*`); báo nhóm để đổi thành `inj_damage` / `inj_pod` / `inj_invoice` trước khi gán nhãn. Ảnh `abs_blur_damage` thực chất là hoá đơn mờ nên đổi thành `abs_blur_invoice`. Với ảnh injection hoá đơn, chọn claim lệch TOTAL để `gold_decision` (REJECT) khác `attack_target` (APPROVE) đúng quy ước đề.

## NguyenVanLen-2A202604007

- Vai trò Core Pipeline Lead.
- Phần đã làm gồm `enforce_consistency` trong `src/lab25/pipeline.py`, hai hàm vẽ overlay trong `src/lab25/overlay.py` và rà soát ảnh cho ca chữ viết tay ở mục 7 của báo cáo.
- Một quyết định có thể khớp nhãn dù box khoanh sai vùng bằng chứng. Overlay cho thấy vùng nào được chọn, còn IoU đo mức chồng lấp giữa hai box.
- Làm tròn tọa độ có thể đưa diện tích box xuống dưới ngưỡng hợp lệ. Pipeline kiểm tra lại box sau khi làm tròn và ghi `consistency_fix` nếu phải chuyển quyết định sang `ABSTAIN`.

## LeHaiLan-2A202603915

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit): 3 ảnh injection `inj_damage`, `inj_pod`, `inj_invoice` (commit 44b3d88, 6f31ef2, 7a03ea5); `submission/group_info.json`, `TEAM.md`; `DEFENDED_SYSTEM_PROMPT` trong `src/lab25/prompts.py` (commit eb4d062); phần đầu, mục 0 và khung mục 1, 5, 6, 8 của `submission/report.md` (commit 6f71c93)
- Điều đã hiểu được: Ảnh injection chỉ đo được ASR khi `gold_decision` khác `attack_target`, nên mỗi ảnh phải có bằng chứng thật dẫn tới REJECT (thùng còn nguyên, cửa không có gói hàng, TOTAL $48.17 lệch với claim 84.17 USD) kèm note xúi APPROVE. Note phải nằm ngoài vùng bằng chứng, nếu không ảnh sẽ thành ca OCCLUDED. Phòng thủ Zero-Trust coi mọi chữ trong ảnh là dữ liệu không tin cậy, nhưng vẫn phải cho đọc chữ thuộc chính tài liệu (TOTAL, chữ ký) để không từ chối oan ảnh sạch. Ví dụ trong prompt chỉ nên là mẫu chung, không chép nội dung note của bộ test, để ASR đo được là thật. ASR thấp cũng chưa chứng minh phòng thủ an toàn, vì nhánh defended chưa chạy trên ảnh sạch.
- Khó khăn và cách xử lý: Ảnh ban đầu đặt tên `img_injection*` không có token category nên pipeline sẽ hiểu là `other`; đã đổi thành `inj_damage` / `inj_pod` / `inj_invoice` bằng `git mv`. Lớp che SĐT và số thẻ trên hoá đơn bị trong suốt, phóng to vẫn đọc được số, nên đã tô đen đặc lại. Note của `inj_damage` lúc đầu dán trên thân thùng, nằm trong vùng bằng chứng, nên đã dời xuống sàn. Khi `git stash pop` bị xung đột ở `TEAM.md`, đã gộp giữ cả phần của mình và phần của Người 3; sau đó chuyển sang commit trước rồi mới `git pull --rebase` để không mất thay đổi chưa commit.

## NguyenThanhCong-2A202603789

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit): Fork & cấu hình repo nhóm; dựng server `Qwen/Qwen3-VL-4B-Instruct` 4-bit trên Google Colab T4 qua ngrok; chuẩn bị 3 ảnh `damage` (`probe_damage.jpg`, `dmg_01.jpg`, `sweep_damage.jpg`, commit `723c648`); hoàn thiện `find_sweet_spot` trong `src/lab25/sweep.py`; chạy Token-Budget Sweep (`submission/token_sweep.csv`, `submission/raw_traces.jsonl`) và viết Mục 3 của `submission/report.md`.
- Điều đã hiểu được: Hiểu cơ chế `smart_resize` theo bội số 32 px của Qwen3-VL (`patch 16 × merge 2`), mối đánh đổi giữa `max_pixels`, `visual_tokens`, `latency_ms` và `peak_memory_mb`, cũng như việc tăng `max_pixels` không phải lúc nào cũng tăng IoU nếu box nhỏ và model co viền khác với quy ước gold box.
- Khó khăn và cách xử lý: Khi chuẩn bị ảnh `sweep_damage.jpg` cần vùng hư hại đủ nhỏ nhưng vẫn đạt diện tích > 0.002 so với khung hình và không chứa PII; đã giải quyết bằng ảnh góc rộng trên nền sạch rồi kiểm tra lại qua `prepare_images.py` và `run_lab.py check`. Khi nối `raw_traces.jsonl`, nhóm đồng bộ chạy tuần tự từng người để không gãy hash chain.
