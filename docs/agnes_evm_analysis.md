# AGNES-04B — Đánh giá EVM độc lập dự án Agnes

Agnes hoàn thành theo hồ sơ theo dõi vào **29/07/2011**, muộn **14 ngày lịch và 10 ngày làm việc** so với baseline 15/07/2011. SPI trở về 1,000 khi toàn bộ giá trị kế hoạch đã đạt được, còn SPI(t) kết thúc ở 0,811. Dữ liệu đủ để định lượng chênh lệch tiến độ tại năm mốc. Mức độ kiểm soát chi phí thực tế chưa thể đánh giá vì thiếu chi phí do chủ dự án xác nhận độc lập.

## Phương pháp và đối chiếu

- Cộng PV, EV và AC của 21 công việc tại mỗi kỳ bằng Python `Decimal` với độ chính xác 40 chữ số. Kiểm tra các tổng này với dòng ID `0` của sheet kỳ và `Tracking Overview!D:F`. Các công thức cấp dự án dùng tổng cấp dự án đã đối chiếu. Cả 15 phép so sánh tổng công việc khớp đến cent, với sai lệch tuyệt đối lớn nhất `4,5 × 10⁻¹⁰ EUR`.
- BAC được xác minh từ `Baseline Schedule!N3` và ô `K5` của cả năm sheet kỳ. Giá trị lưu là **180.485,270056152 EUR**. Tổng ngân sách 21 công việc khớp BAC đến cent ở từng kỳ.
- PV là giá trị kế hoạch lũy kế, EV là giá trị ngân sách của khối lượng đã đạt và AC là chi phí lũy kế theo bản xuất. Tính `SV = EV − PV`, `SPI = EV / PV`, `CV = EV − AC`, `CPI = EV / AC`. Dự báo bằng `EAC = AC + (BAC − EV) / PF`, `ETC = EAC − AC`, `VAC = BAC − EAC`, với `PF` lần lượt là `1`, `CPI` và `SPI` đã tính. [Ngo, Lucko và Ballesteros-Pérez, phương trình 30–32](https://riunet.upv.es/server/api/core/bitstreams/e9cfbddf-5153-4161-a525-304faa8d6afd/content#page=13)
- Dùng ngày ES ở `Tracking Overview!G` và ngày chốt ở cột C để tính số ngày làm việc lũy kế từ `Baseline Schedule!F3` theo `Agenda`. `AT` là số ngày làm việc đến mốc chốt, `ES` là số ngày làm việc tới ngày ES, `SV(t) = ES − AT` và `SPI(t) = ES / AT`. ES sử dụng mốc được workbook ghi nhận. Năm mốc PV có độ phân giải hạn chế để tái tạo toàn bộ đường PV cho nội suy ES. [Lipke, Earned Schedule](https://www.earnedschedule.com/Docs/Earned%20Schedule%20-%20schedule%20performance%20analysis%20from%20EVM%20measures.pdf)
- Đọc `Tracking Overview` theo vị trí cột. SV, SPI, CV, CPI lấy mốc đối chiếu H–K, SPI(t) dùng M và SV(t) dùng AJ với đơn vị ngày làm việc. Cột L giữ biểu diễn ngày/giờ. Các cột biểu đồ lặp CPI `AG/AK` và SPI(t) `AF/AM` khớp với cột chỉ tiêu. Đối chiếu EAC theo X, Y, Z. Cặp tiêu đề dự báo thời gian trùng ở S/T nằm ngoài ba công thức EAC chi phí.

70 phép đối chiếu đều khớp ở độ chính xác hiển thị, dùng 2 chữ số thập phân cho EUR, 6 cho tỷ số và 3 cho số ngày làm việc. Phần chênh lệch giữ nguyên độ chính xác tính toán. [CSV tính lại](../data/processed/agnes_evm_recalculated.csv) · [Đối chiếu từng công thức với ô nguồn](../evidence/04_evm/agnes_evm_formula_reconciliation.csv)

## Kết quả theo kỳ

| Kỳ | Ngày chốt 2011 | PV (EUR) | EV (EUR) | AC (EUR) | SV (EUR) | SPI | CV (EUR) | CPI | AT (ngày LV) | ES (ngày LV) | SV(t) (ngày LV) | SPI(t) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TP1 | 24/05 | 13.526,64 | 13.526,64 | 13.526,64 | 0,00 | 1,000 | 0,00 | 1,000 | 5 | 5 | 0 | 1,000 |
| TP2 | 20/06 | 115.357,89 | 115.357,89 | 115.357,89 | 0,00 | 1,000 | 0,00 | 1,000 | 24 | 24 | 0 | 1,000 |
| TP3 | 27/06 | 143.433,17 | 129.405,89 | 129.405,89 | −14.027,28 | 0,902 | 0,00 | 1,000 | 29 | 25,375 | −3,625 | 0,875 |
| TP4 | 12/07 | 176.069,27 | 166.619,97 | 166.619,97 | −9.449,30 | 0,946 | 0,00 | 1,000 | 40 | 36 | −4 | 0,900 |
| TP5 | 29/07 | 180.485,27 | 180.485,27 | 180.485,27 | 0,00 | 1,000 | 0,00 | 1,000 | 53 | 43 | −10 | 0,811 |

### Tiến độ và đóng góp của công việc

- **TP1–TP2, đạt tiến độ tại các mốc quan sát.** ES bằng AT. SPI bằng 1 tại TP1 và chỉ cao hơn 1 khoảng `2,4 × 10⁻⁹` ở TP2. Sai khác này không thể hiện vượt tiến độ có ý nghĩa.
- **TP3, mốc đầu tiên cho thấy chậm đáng kể.** SPI giảm xuống 0,902. Phần công việc đạt được tương ứng với lịch đến 22/06 lúc 11:00, thấp hơn mốc chốt 3 ngày 5 giờ làm việc. Công việc 12, *delivering and installing I55 PABX*, đóng góp **−14.027,28 EUR** vào SV. Đây là khoản âm duy nhất ở mức cent trong kỳ.
- **TP4, phục hồi theo tỷ số.** Khoảng hụt SV thu hẹp **4.577,98 EUR** và SPI(t) tăng từ 0,875 lên 0,900. Độ trễ tuyệt đối tăng từ 3,625 lên 4 ngày làm việc, nên dự án vẫn chậm. Công việc 12 đã hết chênh lệch ở mốc này. Khoảng hụt chuyển sang công việc 17, *installing control location OSPC* (**−5.881,30 EUR**), công việc 13, *programming telephone exchange (PABX)* (**−2.560,00 EUR**), và công việc 18, *testing control location OSPC* (**−1.008,00 EUR**).
- **TP5, hoàn thành muộn.** Cả 21 công việc ở trạng thái `Finished`. PV đã đạt trần BAC và EV cũng đạt BAC khi hoàn thành, nên `SV = 0` và `SPI = 1` theo công thức. Tiến độ thời gian vẫn thể hiện `SV(t) = 43 − 53 = −10` ngày làm việc và `SPI(t) = 43/53 ≈ 0,811`. [Lipke, Earned Schedule](https://www.earnedschedule.com/Docs/Earned%20Schedule%20-%20schedule%20performance%20analysis%20from%20EVM%20measures.pdf)

Các đóng góp được tính bằng `EV − PV` của từng công việc tại từng kỳ. Chúng cho biết công việc nào có khoảng hụt giá trị lớn nhất tại thời điểm chốt. Dữ liệu này chưa xác định quan hệ nhân quả hoặc số ngày từng công việc làm chậm dự án.

### Kiểm tra mốc kết thúc

`Baseline Schedule!G3` ghi **15/07/2011 17:00**. Mốc kết thúc thực tế theo hồ sơ là **29/07/2011 17:00**, xác định từ `TP5!C1` (`Actual Schedule`), 21 trạng thái `Finished` ở TP5 và `TP5!M5` ghi `53d`. Bài nghiên cứu xác nhận hoàn thành sau 53 ngày làm việc. Hai mốc cách nhau 14 ngày lịch. Lịch `Agenda` tính thứ Hai đến thứ Sáu, 08:00–12:00 và 13:00–17:00, cho độ chậm 10 ngày làm việc (80 giờ), tương đương 23,26% trên baseline 43 ngày. Workbook thiếu trường Actual Finish riêng và danh sách ngày nghỉ để trống. Bài nghiên cứu có đề cập một kỳ nghỉ ba ngày trong mô hình dự báo, nên 10 ngày là chênh lệch theo lịch workbook. [Ngo và cộng sự, mục 5](https://riunet.upv.es/server/api/core/bitstreams/e9cfbddf-5153-4161-a525-304faa8d6afd/content#page=14)

## Chi phí và dự báo

**Nguồn gốc AC.** Project Card §2.3.2 ghi dữ liệu theo dõi được nhập thủ công. Chủ dự án cung cấp ngày bắt đầu thực tế của công việc, còn thời lượng và chi phí thực tế cấp công việc không được cung cấp. Cả 105 dòng trong Excel có `AC = PAC` và `PAC Dev = 0`. Cả 105 mục ProTrack có `ActualCostDev = 0`. Việc AC và EV trùng nhau đến cent trong cả 105 dòng phù hợp với khả năng hai chỉ tiêu dùng chung cơ sở chi phí trong hồ sơ theo dõi. Công thức PAC chi tiết và mức độ dùng chung đầu vào vẫn chưa được xác minh. [Kiểm kê nguồn AGNES-01](data_inventory.md) · [Từ điển dữ liệu AGNES-04A](agnes_evm_data_dictionary.md)

**Diễn giải CPI.** AC và EV bằng nhau tuyệt đối ở TP1 và TP5, bằng nhau đến cent ở cả năm kỳ. Chênh lệch EV − AC lớn nhất chỉ **0,000276375 EUR**, tại TP2. Vì vậy CPI làm tròn bằng 1,000 và CV bằng 0,00 EUR mô tả bản xuất. Thiếu sổ chi phí hoặc số chi thực tế được xác nhận để đánh giá hiệu quả kiểm soát chi phí hay xác nhận dự án hoàn thành trong ngân sách.

| Kỳ | EAC · PF=1 / CPI (EUR) | ETC · PF=1 / CPI (EUR) | VAC · PF=1 / CPI (EUR) | EAC · PF=SPI (EUR) | ETC · PF=SPI (EUR) | VAC · PF=SPI (EUR) |
|---|---:|---:|---:|---:|---:|---:|
| TP1 | 180.485,27 | 166.958,63 | 0,00 | 180.485,27 | 166.958,63 | 0,00 |
| TP2 | 180.485,27 | 65.127,38 | 0,00 | 180.485,27 | 65.127,38 | 0,00 |
| TP3 | 180.485,27 | 51.079,38 | 0,00 | 186.022,15 | 56.616,26 | −5.536,88 |
| TP4 | 180.485,27 | 13.865,30 | 0,00 | 181.271,59 | 14.651,62 | −786,32 |
| TP5 | 180.485,27 | 0,00 | 0,00 | 180.485,27 | 0,00 | 0,00 |

- **PF = 1** giả định phần việc còn lại thực hiện với hiệu suất theo kế hoạch. EAC gần BAC vì AC gần EV.
- **PF = CPI** giả định hiệu suất chi phí quan sát tiếp tục. Kết quả trùng PF = 1 đến cent vì CPI từ bản xuất gần 1. CSV giữ hai phương pháp riêng ở độ chính xác tính toán.
- **PF = SPI** giả định hiệu suất tiến độ theo giá trị đại diện cho hiệu suất của phần ngân sách còn lại. EAC đạt đỉnh ở TP3, cao hơn BAC 5.536,88 EUR, rồi giảm ở TP4 còn cao hơn BAC 786,32 EUR. Các mức này thể hiện độ nhạy của dự báo theo giả định PF. Tại TP5, `BAC − EV = 0` nên cả ba dự báo hội tụ về AC trong bản xuất. Chênh lệch lớn nhất giữa EAC tính lại và workbook khoảng `2,60 × 10⁻⁹ EUR`.

## Biểu đồ

1. [PV, EV và AC theo thời gian](../evidence/04_evm/charts/agnes_pv_ev_ac.svg)
2. [SPI và SPI(t) qua năm kỳ](../evidence/04_evm/charts/agnes_spi_spit.svg)
3. [SV và CV qua năm kỳ](../evidence/04_evm/charts/agnes_sv_cv.svg)
4. [Dự báo EAC theo ba hệ số hiệu suất](../evidence/04_evm/charts/agnes_eac_forecasts.svg)

## Kết luận quản lý dự án

Tiến độ chậm được quan sát rõ từ TP3. Các tỷ số cải thiện tại TP4, sau đó dự án kết thúc muộn 10 ngày làm việc theo lịch nguồn. SPI(t) và chênh lệch ngày kết thúc giữ được tín hiệu này khi SPI truyền thống đã về 1. Báo cáo chi phí có thể trình bày các dự báo theo giả định PF và mức độ nhạy của chúng. Đánh giá hiệu quả chi phí thực tế cần số liệu chi độc lập. Năm mốc theo dõi và hồ sơ hiện có chưa đủ để quy nguyên nhân chậm cho từng công việc.
