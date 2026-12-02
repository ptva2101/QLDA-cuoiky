# AGNES-02A — Lịch và ràng buộc đầu vào CPM

## Baseline và lịch làm việc

| Thông tin | Giá trị | Tham chiếu |
|---|---|---|
| Bắt đầu baseline | 18/05/2011 08:00 | Excel `Baseline Schedule!F3`. ProTrack `Agenda/StartDate` lưu cùng ngày lúc 00:00, còn thời điểm bắt đầu công việc đầu tiên là 08:00. |
| Kết thúc baseline | 15/07/2011 17:00 | Excel `Baseline Schedule!G3`. |
| Thời lượng baseline | 43 ngày làm việc | Excel `Baseline Schedule!H3`. Khoảng từ 18/05 đến 15/07 có 43 ngày thứ Hai–thứ Sáu khi tính cả hai đầu mút theo lịch nguồn. |
| Lịch làm việc | Thứ Hai đến thứ Sáu. 08:00–12:00 và 13:00–17:00, tổng 8 giờ/ngày. | Excel `Agenda` cột A–B và D–E, đối chiếu với ProTrack `Agenda/NonWorkingHours` và `Agenda/NonWorkingDays`. |
| Ngày nghỉ lễ | Danh sách trong hai tệp nguồn để trống. | Excel `Agenda` cột G và ProTrack `Agenda/Holidays`. |

`Calendar = Agenda` trong CSV chỉ lịch chung của dự án. Hai nguồn không thể hiện lịch riêng cấp công việc. `Duration` giữ nguyên hậu tố `d` cho ngày làm việc và `h` cho giờ làm việc từ Excel. Ngày giờ xuất theo ISO 8601 tới giây, giữ giờ trong tệp nguồn. ID `0` là dòng tổng hợp và được loại khỏi danh sách công việc. ID, tên, thời lượng và thời điểm bắt đầu của 21 công việc khớp qua Excel và ProTrack. Mốc kết thúc từng công việc lấy từ Excel `Baseline End`.

## Quan hệ và lag

Mạng gồm 25 quan hệ FS với lag 0 và hai quan hệ SS **9 → 10** và **9 → 11**, mỗi quan hệ có lag **+3 ngày làm việc**. Dùng lịch `Agenda` để tính lag. Với SS, cộng 24 giờ làm việc từ thời điểm bắt đầu của công việc tiền nhiệm để xác định thời điểm sớm nhất theo quan hệ cho công việc kế nhiệm. Với FS, mốc tham chiếu là thời điểm kết thúc của công việc tiền nhiệm.

Excel ghi `SS10+3d;SS11+3d` tại `Baseline Schedule!E12` và `9SS+3d` tại `D13` và `D14`. ProTrack ghi `Lag=24` tại các quan hệ `UniqueID=11` và `UniqueID=12`. Tất cả 27 quan hệ khớp giữa Excel và ProTrack, tham chiếu đến ID hợp lệ và tạo thành mạng không có chu trình.

## Ràng buộc và điểm chưa xác minh

- Cột `Constraints` để trống cho cả 21 công việc. Excel không có cột ràng buộc. Trong ProTrack, cả 21 khối `Constraints` có `UniqueID=-1`, `Direction=0` và các trường ngày `DueDate`, `ReadyTime`, `LockedTime` đều chứa giá trị đánh dấu `010101000000`. Không có ngày ràng buộc cụ thể được ghi.
- Giữ nguyên ngày baseline trong CSV. Ví dụ, công việc 4 bắt đầu 10/06 trong khi tiền nhiệm trực tiếp 2 kết thúc 23/05 và quan hệ FS có lag 0. Nguyên nhân khoảng chờ chưa được xác minh. Ngày baseline dùng để đối chiếu với kết quả CPM tính sớm.
- Chưa xác minh nguyên nhân của các khoảng chờ hoặc tác động của cách xếp nguồn lực lên lịch đã lưu. Mốc 43 ngày là số liệu đối chiếu từ nguồn. Kết quả tính CPM từ mạng cần được xác định độc lập.
