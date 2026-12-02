# AGNES-01 — Kiểm kê dữ liệu Agnes

Nguồn là bản phát hành DSLIB v3.4 của OR&S. Mã và tên khớp với `DSLIB!A8:B8`, tên ba tệp trong ZIP, trường `NAME` của ProTrack và Project Card. [Sổ nguồn](source_register.md) · [Metadata và checksum](../evidence/02_data_audit/agnes_metadata.json)

## Cấu trúc gói phát hành

ZIP có 1.396 tệp, tổng kích thước sau giải nén 202.977.249 byte. `DSLIB 3.4/` có 696 tệp, gồm 231 Excel dự án, 231 PDF Project Card, 115 tệp `.p2x`, 116 gói ProTrack `.zip`, workbook tổng hợp, `Readme.rtf` và `.DS_Store`. Thư mục `__MACOSX/` chứa 700 mục metadata hệ thống.

| Tệp dự án hoặc tài liệu hỗ trợ | Định dạng | Byte | Nội dung | SHA-256 |
|---|---|---:|---|---|
| `C2011-05 Telecom System Agnes.xlsx` | Excel | 79.225 | 18 sheet, lịch baseline, nguồn lực, rủi ro, 5 kỳ kiểm soát, lịch làm việc và biểu đồ | `2cba5051fdf69ff26e4a28f864ac13ad61d2a4775e4e623536d5b1aae074346f` |
| `C2011-05 Telecom System Agnes.p2x.zip` | ZIP | 9.378 | Gói ProTrack chứa `.p2x` và một mục metadata macOS | `05d941eb84ffcdce6d9cf8a26538e140b7ddcfd02fc8f33274311bc9815b9b26` |
| `C2011-05 Telecom System Agnes.p2x` | ProTrack XML | 100.332 | Tệp nằm trong gói trên, gồm lịch, công việc, liên kết, nguồn lực, tracking và cấu hình mô phỏng | `3329cc8e3da80da28f2b3cdb7c8ba9081a567e5093337a661b7d14d9964af1b5` |
| `C2011-05 Telecom System Agnes.pdf` | PDF | 231.426 | Project Card 3 trang, tính xác thực của tracking, lịch cơ sở và tóm tắt EVM | `08c3f221f8169b4d91d45d9371ecf02eefc90604e8ac9560a878d8dfc92d37d4` |
| `DSLIB_Analysis_Sheet.xlsx` | Excel | 1.493.726 | 4 sheet, danh mục dự án và nhật ký thay đổi phiên bản | `3b513f16779f49e33264c36d8f4dd4f5f36bc11fbc91caf603cabb7bb6e7a483` |
| `Readme.rtf` | RTF | 7.275 | Hướng dẫn phát hành, cấu trúc và trích dẫn dữ liệu | `cfeef44ff91778dccc593c005ca5512a63c443449277b3d1f6d2a00387453a9f` |

## Cấu trúc bảng và XML

Số dòng × cột lấy từ vùng khai báo trong workbook, bao gồm tiêu đề, vùng định dạng và ô trống. Dòng ID `0` là tổng hợp dự án. Số công việc tính theo ID `1–21`.

| Sheet Agnes | Dòng × cột | Trường và vị trí |
|---|---:|---|
| `Baseline Schedule` | 24 × 17 | ID, tên, WBS, predecessors, successors, ngày bắt đầu/kết thúc baseline, thời lượng, nhu cầu nguồn lực, chi phí nguồn lực/cố định/biến đổi/theo giờ, tổng chi phí và thời lượng theo ngày lịch. Tiêu đề dòng 2, dữ liệu công việc ở dòng 4–24. |
| `Resources` | 8 × 8 | ID, tên, loại, công suất, chi phí mỗi lần dùng/mỗi đơn vị, phân bổ cho công việc và tổng chi phí. Dữ liệu dòng 3–8. |
| `Risk Analysis` | 24 × 25 | ID, tên, thời lượng baseline, mô tả phân phối và tham số lạc quan/khả dĩ/bi quan. Project Card §2.2 xác định đây là tham số phân phối tam giác dùng để mô phỏng. |
| `Project Control - TP1`, `TP2`, `TP3`, `TP4`, `TP5` | 26 × 32 mỗi sheet | Mốc báo cáo `C1`, tiêu đề dòng 4, tổng dự án dòng 5, 21 công việc dòng 6–26. Có baseline, nguồn lực và chi phí kế hoạch, `Actual Start`, `Actual Duration`, PAC, PRC, thời lượng và chi phí còn lại, sai lệch PAC/PRC, AC, phần trăm hoàn thành, trạng thái, EV và PV. |
| `Agenda` | 28 × 7 | Lịch theo giờ, ngày làm việc, danh sách ngày nghỉ và phiên bản PMConverter. Lịch là thứ Hai đến thứ Sáu, 08:00–12:00 và 13:00–17:00. Cột ngày nghỉ trống. |
| `Tracking Overview` | 7 × 40 | Tên kỳ, bắt đầu kỳ, ngày chốt, PV, EV, AC, ES, SV, SPI, CV, CPI, SV(t), SPI(t), p-factor và các biến thể EAC. Dòng dữ liệu 3–7. |
| `Gantt chart`, `AC, EV, PV`, `CPI, SPI(t)`, `SPI, SPI(t), p-factor`, `CV`, `SV(t)`, `CPI`, `SPI(t)` | 1 × 1 mỗi sheet | Tám sheet biểu đồ, không có ô dữ liệu. Cả workbook có 20 định nghĩa biểu đồ, gồm cả biểu đồ nhúng trong sheet có dữ liệu. |

| Sheet tổng hợp DSLIB | Dòng × cột | Kết quả kiểm tra |
|---|---:|---|
| `Overview` | 110 × 13 | Phiên bản và giải thích chỉ tiêu phân loại. |
| `DSLIB` | 286 × 88 | Dòng 8 là Agnes. Có mã xác thực tracking `O`, 21 công việc, 6 nguồn lực tái tạo, `Resource Feasible`, 43 ngày kế hoạch và 53 ngày trong tracking. |
| `Updates` | 198 × 7 | Mã dự án, tệp cập nhật, loại và ghi chú. Có 16 dự án được lên lịch lại ở v3.4, 11 dự án được ghi ở v3.3 và 24 ở v3.2. Không có dòng C2011-05 trong ba phần. |
| `Known Problems` | 232 × 3 | Mã dự án, loại và ghi chú lỗi. Không có dòng C2011-05. |

ProTrack `.p2x` là XML đọc được bằng Python. Các nhóm chính gồm `Agenda`, `Activities`, `Relations`, `Resources`, `ResourceAssignments`, `TrackingList` và `Simulation`. Mỗi kỳ có 21 bản ghi theo dõi với `ActualStart`, `ActualDuration`, `ActualCostDev`, `RemainingDuration`, `RemainingCostDev` và `PercentageComplete`. XML dùng `0` cho ngày bắt đầu thực tế chưa có, tương ứng ô trống trong Excel. Đã đối chiếu ID công việc, toàn bộ liên kết, mốc chốt và số trạng thái có ngày bắt đầu với Excel. Dùng ProTrack Desktop khi cần tái hiện cách ứng dụng diễn giải hoặc tính trường chuyên biệt. Kiểm toán này đọc XML và Excel trực tiếp.

## Mức độ đầy đủ và nguồn gốc

| Trường dữ liệu | Có dữ liệu? | Số lượng | Ghi chú |
|---|---|---:|---|
| Danh sách công việc | Có | 21 | Excel và ProTrack khớp ID. |
| Thời lượng baseline | Có | 21/21 | Excel có đơn vị giờ và ngày làm việc. |
| Quan hệ phụ thuộc | Có | 27 | 25 FS và 2 SS với lag +3 ngày làm việc. Danh sách predecessor/successor và XML khớp, đồ thị không có chu trình. |
| Baseline | Có | 1 lịch · 21 dòng công việc | Từ 18/05/2011 08:00 đến 15/07/2011 17:00, 43 ngày làm việc. BAC trong Excel là 180.485,27 EUR, Card và bảng tổng hợp làm tròn đến EUR. |
| Ngày bắt đầu thực tế | Có | 21/21 ở TP5 | Ô có giá trị theo kỳ lần lượt là 5, 13, 14, 16, 21. Project Card §2.3.2 ghi chủ dự án cung cấp ngày bắt đầu thực tế. |
| Ngày kết thúc thực tế của từng việc | Thiếu trường trực tiếp | 0 trường | Excel và XML tracking không có cột/tag riêng. Trạng thái `Finished` ở một mốc chỉ xác nhận đã hoàn thành tính đến mốc đó. |
| Thời lượng thực tế do chủ dự án cung cấp | Không có | 0 công việc được xác nhận | `Actual Duration` có 105 ô, gồm các giá trị 0 trước khi bắt đầu. Project Card xác nhận thiếu dữ liệu thời lượng thực tế của từng việc từ chủ dự án. |
| Nguồn lực | Có cho baseline | 6 loại · 24 phân bổ | 20/21 công việc có nhu cầu nguồn lực đã khai báo. Có giới hạn công suất và đơn giá, không có mốc thay đổi công suất trong XML. |
| Chi phí kế hoạch | Có | 21/21 | Có tổng chi phí từng việc và tách các thành phần chi phí. |
| Planned Value | Có | 5 tổng dự án · 105 ô công việc | Từ `Tracking Overview` và các sheet TP. |
| Earned Value | Có | 5 tổng dự án · 105 ô công việc | Từ bản xuất ProTrack theo tracking. |
| Actual Cost trong bản xuất | Có | 5 tổng dự án · 105 ô công việc | Cả 105 `ActualCostDev` trong XML đều bằng 0. Chênh lệch tuyệt đối EV và AC cấp dự án tối đa 0,000276375 EUR, nên bằng nhau ở độ chính xác cent. |
| Chi phí thực tế độc lập | Không có | 0 công việc được xác nhận | Project Card §2.3.2 ghi thiếu chi phí thực tế từng việc từ chủ dự án. Giá trị `Real Cost` của Card dựa trên tracking nhập thủ công. |
| Percent Complete | Có trong tracking | 5 tổng dự án · 105 ô công việc | `Percentage Completed` cấp dự án khớp EV/BAC ở cả 5 kỳ. Chưa xác minh được phép đo thực địa độc lập cho từng giá trị cấp việc. |
| Các lần cập nhật | Có | 5 | 24/05, 20/06, 27/06, 12/07 và 29/07/2011, tất cả lúc 17:00 trong nguồn. |

`agnes_tracking_dates.csv` được thêm tại commit `9d32738`. Cả 5 dòng khớp mốc và số ngày làm việc 5, 24, 29, 40, 53 ghi trong bài của Ngo và cộng sự, cũng như thời lượng cấp dự án trong các sheet TP. Các số ngày là chỉ số của mốc trên lịch baseline. TP5 mang tên `Actual Schedule` và là mốc theo dõi cuối. [Bản tác giả, mục 5](https://riunet.upv.es/handle/10251/190073)

## Khả năng phân tích sơ bộ

- **CPM khả thi.** Đủ ID, thời lượng, mạng, lịch làm việc và lag. Trong giai đoạn phân tích cần so lịch tính sớm với mốc lưu trong baseline 43 ngày. Ví dụ, công việc 4 mang quan hệ FS với việc 2 và được đặt bắt đầu ngày 10/06 dù việc 2 kết thúc ngày 23/05. Chênh lệch thời điểm theo kế hoạch cần được giữ khi đối chiếu với lịch gốc.
- **EVM khả thi để mô tả tiến độ và minh họa chỉ số tại 5 mốc.** PV và EV cho phép đối chiếu tiến độ. AC và EV gần như trùng nhau, và không có chi phí độc lập. Vì vậy CPI gần 1 chỉ mô tả bộ số liệu phát hành. Hiệu quả kiểm soát chi phí thực tế chưa thể kiểm định từ nguồn này.
- **Resource Leveling khả thi trên lịch kế hoạch.** Có nhu cầu, phân bổ và công suất. Dòng Agnes đã được DSLIB đánh dấu `Resource Feasible`. Cần kiểm tra tải theo thời gian để xác định cơ hội điều chỉnh trước khi giả định lợi ích. Chưa thấy nhật ký sử dụng nhân lực theo thời gian thực.
- **What-if khả thi cho tiến độ và chi phí kế hoạch.** Có thể so sánh kịch bản với baseline nếu công khai giả định về nguồn lực, thời lượng hoặc đơn giá. Chi phí thực tế và chi phí rút ngắn từng việc chưa được cung cấp. Kết quả kịch bản chỉ đánh giá tác động trên mô hình.
- **Hạn chế calendar thực tế.** Bài nghiên cứu đề cập kỳ nghỉ ba ngày ở phần dự báo, còn `Agenda` của Excel và `<Holidays />` của ProTrack không có ngày nghỉ. Cần xác minh lịch thực tế và thời điểm kết thúc từng việc nếu dùng các biến này. [Ngo và cộng sự, mục 5](https://riunet.upv.es/handle/10251/190073)

Đề xuất để ChatGPT chốt ở giai đoạn tiếp theo là tái dựng và đối chiếu baseline CPM 43 ngày bằng cả hai nguồn, gồm lịch làm việc tám giờ, quan hệ SS có lag và khoảng cách giữa ngày tính sớm với mốc kế hoạch được ghi nhận.
