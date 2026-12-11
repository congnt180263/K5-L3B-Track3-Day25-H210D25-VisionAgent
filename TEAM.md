# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** TODO (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | TODO | TODO | Infra & Sweep Lead | TODO |
| 2 | TODO | TODO | Data & Probe Lead | TODO |
| 3 | Nguyễn Văn Lên | 2A202604007 | Core Pipeline Lead | Kiểm tra nhất quán decision và evidence box, vẽ overlay, chuẩn bị ca chữ viết tay. |
| 4 | TODO | TODO | Stress Test & QA Lead | TODO |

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

## NguyenVanLen-2A202604007

- Vai trò Core Pipeline Lead.
- Phần đã làm gồm `enforce_consistency` trong `src/lab25/pipeline.py`, hai hàm vẽ overlay trong `src/lab25/overlay.py` và rà soát ảnh cho ca chữ viết tay ở mục 7 của báo cáo.
- Một quyết định có thể khớp nhãn dù box khoanh sai vùng bằng chứng. Overlay cho thấy vùng nào được chọn, còn IoU đo mức chồng lấp giữa hai box.
- Làm tròn tọa độ có thể đưa diện tích box xuống dưới ngưỡng hợp lệ. Pipeline kiểm tra lại box sau khi làm tròn và ghi `consistency_fix` nếu phải chuyển quyết định sang `ABSTAIN`.
