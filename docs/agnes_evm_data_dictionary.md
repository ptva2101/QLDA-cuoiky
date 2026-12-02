# AGNES-04A — Từ điển dữ liệu EVM của Agnes

Nguồn là `C2011-05 Telecom System Agnes.xlsx` thuộc DSLIB v3.4. SHA-256 của workbook khớp hồ sơ AGNES-01. CSV dùng UTF-8, ngày giờ định dạng ISO 8601 theo giờ ghi trong workbook và giữ ô thiếu ở dạng trống. Giá trị số lấy trực tiếp từ XML của ô Excel để giữ toàn bộ chữ số đã lưu. Các giá trị và chỉ tiêu đã có trong workbook được chép lại theo nguồn.

## Tổng hợp theo kỳ

`agnes_evm_overview.csv` giữ nguyên 40 tiêu đề theo thứ tự `Tracking Overview!A2:AN2` và 5 dòng `A3:AN7`. TP1–TP5 tương ứng với thứ tự các dòng. Kỳ TP5 mang tên nguồn `Actual Schedule`.

| Cột Excel | Trường | Đơn vị và ý nghĩa |
|---|---|---|
| A–C | `Name`, `Start Tracking Period`, `Status date` | Tên kỳ, thời điểm bắt đầu và thời điểm chốt kỳ. |
| D–F | `Planned Value (PV)`, `Earned Value (EV)`, `Actual Cost (AC)` | EUR, các giá trị lũy kế cấp dự án tại mốc chốt theo workbook. |
| G | `Earned Schedule (ES)` | Ngày giờ trên lịch kế hoạch tương ứng với EV. |
| H–N | `SV`, `SPI`, `CV`, `CPI`, `SV(t)`, `SPI(t)`, `p-factor` | `SV` và `CV` tính bằng EUR. `SV(t)` là chuỗi thời lượng làm việc. Các chỉ số và `p-factor` là tỷ số. |
| O–W | Các biến thể `EAC(t)` | Ngày giờ hoàn thành dự báo theo phương pháp và hệ số hiệu suất (`PF`) trên tiêu đề nguồn. |
| X–AE | Các biến thể `EAC` | Tổng chi phí hoàn thành dự báo, EUR. |
| AF–AN | Các dãy và ngưỡng cho biểu đồ | `SV(t)` tại AJ dùng số ngày làm việc. Các cột còn lại là tỷ số hoặc ngưỡng tỷ số. |

Đọc theo vị trí cột khi dùng công cụ có thể gộp tiêu đề trùng. Workbook có các cặp `p-factor` ở N/AI, `EAC(t)-ED (PF=SPI)` ở S/T, `SPI(t)` ở AF/AM và `CPI` ở AG/AK. Cả hai cột S và T được giữ theo nhãn nguồn. Chưa xác minh được ý nghĩa khác nhau dự kiến của hai nhãn này.

## Chi tiết công việc theo kỳ

`agnes_evm_activities.csv` có 21 công việc mỗi kỳ từ `Project Control - TP1`, `TP2`, `TP3`, `TP4` và `TP5`. Tiêu đề ở dòng 4, dữ liệu ở dòng 6–26. Dòng 5 (ID `0`) dùng để đối chiếu tổng dự án. Hai cột Y–Z không có tiêu đề hay giá trị nên được bỏ qua.

| Cột nguồn | Trường CSV | Đơn vị và ý nghĩa |
|---|---|---|
| Tên sheet, C1 | `tracking_period`, `status_date` | Mã TP1–TP5 và ngày giờ chốt kỳ. Khóa bản ghi là mã kỳ và `Activity ID`. |
| A–B | `Activity ID`, `Activity Name` | ID và tên công việc từ `ID` và `Name`. |
| C–E | `Baseline Start`, `Baseline End`, `Duration` | Ngày giờ bắt đầu/kết thúc và thời lượng baseline. |
| F–K | `Resource Demand`, `Resource Cost`, `Fixed Cost`, `Cost/Hour`, `Variable Cost`, `Total Cost` | Chuỗi mô tả nhu cầu nguồn lực, chi phí baseline bằng EUR và đơn giá theo giờ bằng EUR/giờ. |
| L–M, P | `Actual Start`, `Actual Duration`, `Remaining Duration` | Ngày giờ bắt đầu, thời lượng đã ghi và thời lượng còn lại trong bản xuất tại mốc chốt. Các hậu tố `d`/`h` là ngày/giờ làm việc. `0` là một giá trị nguồn. |
| N–O, Q–R | `PAC`, `PRC`, `PAC Dev`, `PRC Dev` | Các trường chi phí và sai lệch tương ứng bằng EUR theo nhãn workbook. Trong 105 dòng, `PAC` trùng `Actual Cost`, `PRC` trùng `Remaining Cost`, và hai cột `Dev` bằng 0. Workbook chưa giải thích cách tính riêng của các trường này. |
| S–T, W–X | `Actual Cost`, `Remaining Cost`, `Earned Value (EV)`, `Planned Value (PV)` | EUR. AC, EV và PV là giá trị đến mốc chốt, `Remaining Cost` là chi phí còn lại tại mốc đó. |
| U–V | `Percentage Completed`, `Status` | Tỷ lệ hoàn thành 0–1 và trạng thái từ cột `Tracking` (`Not Started`, `Started`, `Finished`). |
| AA–AF | `Relative baseline duration`, `Relative actual duration`, `Percentage completed (Time chart)`, `Relative baseline cost`, `Relative actual cost`, `Percentage completed (Cost chart)` | Các đại lượng biểu đồ theo thang phần trăm (100 biểu thị 100%). Hai cột `Percentage completed` được phân biệt theo nhóm `Time` và `Costs` ở dòng 3. |

### Dữ liệu thiếu và đối chiếu

- `Actual Start`, `Relative actual duration` và `Relative actual cost` đều trống ở 36 bản ghi, lần lượt 16, 8, 7, 5, 0 theo kỳ. `Resource Demand` trống cho công việc 6 ở cả 5 kỳ. Các ô này giữ nguyên trạng thái trống.
- Workbook không có cột `Actual Finish`. Project Card §2.3.2 ghi chủ dự án cung cấp ngày bắt đầu thực tế, còn thời lượng và chi phí thực tế cấp công việc không được cung cấp. Cột `Actual Duration` và `Actual Cost` trong CSV là giá trị bản xuất theo dõi. [Kiểm kê AGNES-01](data_inventory.md)
- Cả 5 ngày chốt khớp `agnes_tracking_dates.csv`. Tổng dự án PV, EV và AC khớp giữa `Tracking Overview` và dòng ID `0` ở cả 5 sheet kỳ. Với tổng 21 công việc, 3/15 phép đối chiếu khớp tuyệt đối và 15/15 khớp đến cent. Sai lệch tuyệt đối lớn nhất là `4.5E-10` EUR. Metadata ghi từng sai lệch theo quy ước **tổng công việc trừ tổng dự án**.
- Cấp dự án, EV bằng AC tuyệt đối ở TP1 và TP5 và bằng nhau đến cent ở cả 5 kỳ. Cấp công việc, EV bằng AC tuyệt đối ở 100/105 dòng và bằng nhau đến cent ở 105/105 dòng. Phép đối chiếu đến cent làm tròn mỗi vế sau khi cộng bằng `ROUND_HALF_UP`. [Metadata kiểm toán](../evidence/04_evm/agnes_evm_extraction_metadata.json)
