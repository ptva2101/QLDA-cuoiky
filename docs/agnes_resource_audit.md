# AGNES-05A — Kiểm toán nguồn lực Agnes

Baseline C2011-05 có **6 loại nguồn lực tái tạo**, **24 phân bổ** và **21 công việc**. Trong 21 công việc, 16 việc có một loại nguồn lực, 4 việc có hai loại và công việc 6 chưa có phân bổ được ghi. Excel và ProTrack khớp ở cả 24 cặp công việc–nguồn lực và số người được gán. [Metadata và SHA-256](../evidence/05_improvement/agnes_resource_audit.json)

## Công suất và đơn giá kế hoạch

| ID | Nguồn lực | Công suất (người) | Đơn giá (EUR/giờ-người) | Phí (EUR/lượt dùng) | Phân bổ | Tải đỉnh (người) | Số giờ đạt công suất |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | project leader | 1 | 100 | 0 | 6 | 1 | 72 |
| 2 | procurement manager | 1 | 55 | 0 | 1 | 1 | 8 |
| 3 | technician | 3 | 46 | 0 | 7 | 3 | 208 |
| 4 | programmer | 1 | 80 | 0 | 4 | 1 | 80 |
| 5 | steeplejack | 1 | 0 | 200 | 1 | 1 | 40 |
| 6 | subcontracted technicians | 9 | 55,20 | 0 | 5 | 6 | 0 |

ID, tên, loại, công suất, đơn giá và phí đối chiếu từ `Resources!A3:F8` với `Resources/Resource` trong ProTrack. `DATEPERCSERIE` khớp công suất Excel và không có mốc thay đổi. Nguồn không xác định được `Accrue At` cho cả sáu loại, nên cột này để trống trong hai tệp danh mục. [Danh mục nguồn lực](../data/processed/agnes_resources.csv)

## Phân bổ công việc và chi phí

Đối chiếu `Resources!G3:G8`, `Baseline Schedule!I4:I24` và `ResourceAssignments/ResourceAssignment`. Trong XML, `FIELD1024` là ID công việc, `FIELD1025` là ID nguồn lực và `FIELD1026` là số người được gán. Mục Excel chỉ ghi tên khớp mức một người trong XML.

| Công việc có hai loại nguồn lực | Phân bổ |
|---|---|
| 12 · delivering and installing I55 PABX | 3 technician + 1 steeplejack |
| 17 · installing control location OSPC | 3 technician + 1 programmer |
| 18 · testing control location OSPC | 1 technician + 1 programmer |
| 20 · prepare delivery | 1 project leader + 1 technician |

Các việc **12 và 17** có số người được gán cao nhất trên một công việc, mỗi việc 4 người. Công việc **9** có khối lượng nguồn lực kế hoạch lớn nhất, **432 giờ-người** của `technician`. Công việc **6** (*key technical area*) có `Baseline Schedule!I9` trống, `F11` trống ở cả 5 sheet theo dõi và không có mục phân bổ trong ProTrack. Nhu cầu và khối lượng nguồn lực của việc 6 chưa xác định. Ô chi phí nguồn lực bằng 0 và chi phí cố định 1 EUR của việc này là các giá trị kế hoạch riêng trong workbook. [Chi tiết 24 phân bổ](../data/processed/agnes_resource_assignments.csv)

`Assignment Units` trong CSV kiểm toán là số người. `Work` được tính bằng số giờ làm việc trong khoảng baseline của việc nhân số người được gán, đơn vị giờ-người. `Planned Cost` là `Work × Standard Rate + Assignment Units × Cost Per Use`, đơn vị EUR. Tổng của 24 phân bổ là **2.008 giờ-người** và **108.006,40 EUR** chi phí nguồn lực. Kết quả khớp `Baseline Schedule!J` tới cent cho 20 việc có phân bổ và khớp `Resources!H` tới cent cho 6 loại nguồn lực. Riêng tổng nhóm `subcontracted technicians` tính được 63.590,40 EUR so với 63.590,3984375 EUR trong Excel và ProTrack, chênh 0,0015625 EUR trước khi làm tròn. `Planned Cost` chỉ tính các phân bổ nguồn lực. Chi phí cố định và thành phần chi phí khác của công việc thuộc bảng baseline. Các tệp đầu ra dùng dữ liệu kế hoạch, còn số người, giờ công và chi phí thực tế thiếu hồ sơ xác nhận. [Kiểm kê dữ liệu gốc](data_inventory.md)

## Kiểm tra tải baseline

Dùng các mốc bắt đầu/kết thúc đã lưu, áp nhu cầu phân bổ cố định cho khoảng `[start, finish)` và cộng tải theo từng loại nguồn lực trong từng giờ làm việc. Lịch nguồn gồm thứ Hai–thứ Sáu, 08:00–12:00 và 13:00–17:00, danh sách ngày nghỉ để trống. Tất cả mốc bắt đầu và kết thúc nằm trên biên giờ. Số giờ trong từng khoảng khớp thời lượng nguồn.

Trong **344 giờ làm việc** của baseline, cả sáu loại nguồn lực đều có **0 giờ vượt công suất** theo phân bổ đã ghi. Đỉnh đồng thời của `subcontracted technicians` là **6/9 người**, chẳng hạn khi việc 10 và 11 cùng chạy từ 13:00 ngày 01/06/2011 hoặc khi việc 15 và 16 cùng chạy. `DSLIB_Analysis_Sheet.xlsx` đánh dấu `DSLIB!Q8` là `Resource Feasible`. Kết quả kiểm tra tải nhất quán với nhãn này khi đánh giá phần nguồn lực được ghi trong mô hình. Nhu cầu chưa biết của việc 6 và khả năng sẵn sàng ngoài thực tế vẫn nằm ngoài kết quả này.

## Tệp chuyển sang Microsoft Project Desktop

- [Resource Sheet](../data/processed/agnes_resources_msproject.csv) có 6 dòng. `Renewable` được ánh xạ thành `Work` vì nguồn ghi đơn vị `#persons`. Một người tương đương `100%`, nên công suất 3 và 9 người tương ứng `300%` và `900%`. `Standard Rate` có hậu tố `/h` và `Cost Per Use` là số tiền theo đơn vị EUR của dự án. `Accrue At` để trống do thiếu thiết lập nguồn. Khi ánh xạ, bỏ qua cột trống này và ghi nhận thiết lập đang có trong Project. [Max Units](https://support.microsoft.com/en-us/project/max-units-resource-field) · [Accrue At](https://support.microsoft.com/en-us/project/accrue-at-resource-field)
- [Task Assignments](../data/processed/agnes_assignments_msproject.csv) có 24 dòng. Ghép Task/Resource ID của Agnes với ID tương ứng trong file đích và kiểm tra lại tên, vì Project có thể đánh lại ID theo thứ tự dòng. `Units` là tỷ lệ phần trăm và `Work` là giờ có hậu tố `h`. Kiểm tra lại `Work` và ngày baseline sau khi nạp vì Project có thể tính lại thời lượng hoặc khối lượng theo loại công việc. [Assignment Units](https://support.microsoft.com/en-us/project/assignment-units-fields) · [Import Wizard và ánh xạ trường](https://support.microsoft.com/en-gb/project/export-or-import-data-to-another-file-format)
