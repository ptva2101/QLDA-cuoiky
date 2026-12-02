# AGNES-08 — Kết luận, thảo luận và kiến nghị quản lý dự án

**Dự án:** C2011-05 — Telecom System Agnes (IT)
**Phạm vi:** Tổng hợp kết quả AGNES-01 đến AGNES-07 từ bộ dữ liệu DSLIB v3.4 và các mô hình Microsoft Project đã kiểm chứng.

## 1. Tóm tắt điều hành

Nghiên cứu sử dụng dữ liệu lịch sử của dự án Telecom System Agnes để phân tích tiến độ bằng Critical Path Method (CPM), đánh giá kết quả thực hiện bằng Earned Value Management (EVM), kiểm toán nguồn lực và thử nghiệm một kịch bản điều phối trong Microsoft Project.

Kết quả CPM độc lập tái tạo được thời lượng baseline 43 ngày làm việc, từ 18/05/2011 08:00 đến 15/07/2011 17:00, với 21 công việc, 27 quan hệ phụ thuộc và 14 công việc găng. Phân tích EVM cho thấy dự án hoàn thành theo hồ sơ ngày 29/07/2011, muộn 10 ngày làm việc so với baseline theo lịch workbook. SPI truyền thống trở về 1 khi dự án hoàn thành, trong khi SPI(t) kết thúc ở 0,811, thể hiện rõ độ trễ thời gian.

Kiểm toán nguồn lực xác nhận 6 loại nguồn lực, 24 phân bổ và 0 giờ vượt công suất trong 344 giờ làm việc của baseline đối với các phân bổ đã ghi. Tuy nhiên, công việc 6 không có phân bổ nguồn lực, nên chưa thể xác nhận đầy đủ tính khả thi nguồn lực của toàn bộ 21 công việc.

Khi áp dụng ngày CPM tính sớm vào mô hình nguồn lực v0.2, công việc 9 và 12 cùng yêu cầu 6 kỹ thuật viên trong 40 giờ làm việc, trong khi công suất chỉ là 3 người. Kịch bản v0.3 dịch công việc 12 và công việc kế nhiệm 13 thêm 7 ngày làm việc, sử dụng 56 giờ dự trữ chung của nhánh, loại bỏ trạng thái quá tải trong mô hình và vẫn giữ ngày kết thúc dự án. Tuy nhiên, baseline lịch sử vốn đã tránh được xung đột này. Vì vậy, v0.3 là một kịch bản what-if chứng minh khả năng điều phối lịch CPM tính sớm, không phải bằng chứng cải thiện baseline lịch sử, tránh được độ trễ thực tế hoặc tiết kiệm chi phí.

## 2. Kết quả chính theo từng công cụ quản lý dự án

### 2.1. Critical Path Method — CPM

| Nội dung | Kết quả |
|---|---:|
| Số công việc | 21 |
| Số quan hệ phụ thuộc | 27 |
| Quan hệ Finish-to-Start (FS) | 25 |
| Quan hệ Start-to-Start (SS) | 2 |
| Độ trễ của hai quan hệ SS | +3 ngày làm việc |
| Lịch làm việc | Thứ Hai–Thứ Sáu, 8 giờ/ngày |
| Thời lượng CPM | 43 ngày làm việc / 344 giờ |
| Ngày kết thúc CPM | 15/07/2011 17:00 |
| Công việc găng | 14 |
| Công việc không găng | 7 |
| Tổ hợp tuyến găng hoàn chỉnh | 4 |

Các công việc găng là 1, 2, 3, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20 và 21. Mạng có các nhánh song song tại công việc 15/16 và 19/20, tạo ra bốn tổ hợp tuyến găng hoàn chỉnh.

Các công việc 6 và 7 chỉ có 3 giờ dự trữ mỗi việc; công việc 11 có 24 giờ. Đây là các công việc cần được theo dõi sát dù chưa nằm trên đường găng. Công việc 12 và 13 có 80 giờ Total Float trong lịch CPM tính sớm.

Ngày baseline của một số công việc muộn hơn ngày bắt đầu sớm CPM: công việc 4 là 13,25 ngày làm việc; công việc 5 là 22,25 ngày; công việc 11 là 1,5 ngày; công việc 12 và 13 là 7 ngày. Các ngày này vẫn nằm trong cửa sổ CPM cho phép. Nguồn không giải thích đầy đủ lý do các khoảng chờ, vì vậy không được tự kết luận đó là lãng phí, chậm trễ hoặc sai sót lập lịch.

**Đánh giá:** Việc tái tạo được mốc 43 ngày cho thấy mạng công việc, thời lượng, lịch làm việc và hai quan hệ SS đã được mô hình hóa nhất quán với baseline về thời lượng tổng thể. Kết quả này không chứng minh mọi quyết định xếp lịch lịch sử hoặc mọi nhu cầu nguồn lực đã được tái tạo đầy đủ.

### 2.2. Earned Value Management — EVM

| Kỳ | Ngày chốt | SPI | SV(t), ngày làm việc | SPI(t) | Diễn giải |
|---|---|---:|---:|---:|---|
| TP1 | 24/05/2011 | 1,000 | 0 | 1,000 | Đúng tiến độ tại mốc |
| TP2 | 20/06/2011 | 1,000 | 0 | 1,000 | Đúng tiến độ tại mốc |
| TP3 | 27/06/2011 | 0,902 | -3,625 | 0,875 | Bắt đầu thể hiện chậm tiến độ |
| TP4 | 12/07/2011 | 0,946 | -4 | 0,900 | SV theo giá trị thu hẹp nhưng vẫn chậm theo thời gian |
| TP5 | 29/07/2011 | 1,000 | -10 | 0,811 | Hoàn thành muộn 10 ngày làm việc |

Dự án hoàn thành theo hồ sơ theo dõi ngày 29/07/2011, trong khi baseline kết thúc ngày 15/07/2011 17:00. Chênh lệch là 14 ngày lịch và 10 ngày làm việc theo lịch trong workbook, tương đương khoảng 23,26% thời lượng baseline 43 ngày.

Tại TP3, SV cấp dự án là -14.027,28 EUR; công việc 12 đóng góp toàn bộ phần SV âm cấp dự án ở độ chính xác cent. Đến TP4, công việc 12 đã hết chênh lệch; phần SV âm còn lại là -9.449,30 EUR, tập trung ở công việc 13 (-2.560,00 EUR), 17 (-5.881,30 EUR) và 18 (-1.008,00 EUR). Hai công việc 17 và 18 nằm trên đường găng, cộng lại đóng góp -6.889,30 EUR vào SV tại TP4.

**Điểm cần giải thích khi bảo vệ:** SPI truyền thống bằng 1 tại TP5 vì EV và PV cùng đạt BAC khi toàn bộ phạm vi được ghi nhận hoàn thành. Chỉ số này không còn thể hiện số ngày hoàn thành muộn. SPI(t) = 0,811 và SV(t) = -10 ngày làm việc vẫn cho thấy độ trễ thời gian. Vì vậy, khi đánh giá tiến độ ở giai đoạn cuối, cần đọc SPI cùng với Earned Schedule (ES), SPI(t) và SV(t), không chỉ dựa vào SPI.

**Giới hạn về chi phí:** AC và EV bằng nhau đến cent ở cả năm kỳ; chênh lệch tuyệt đối lớn nhất chỉ 0,000276375 EUR. Project Card cho biết chủ dự án không cung cấp độc lập thời lượng và chi phí thực tế từng công việc; dữ liệu theo dõi được nhập thủ công. Do đó CPI gần 1 và CV gần 0 chỉ mô tả bộ dữ liệu phát hành, không đủ chứng minh dự án kiểm soát chi phí tốt hoặc thực tế hoàn thành đúng ngân sách.

Dự báo EAC theo PF = SPI đạt 186.022,15 EUR tại TP3, cao hơn BAC 5.536,88 EUR; đến TP4 còn 181.271,59 EUR, cao hơn BAC 786,32 EUR. Đây là kết quả nhạy theo giả định hiệu suất tiến độ tiếp tục, không phải chi phí thực tế đã phát sinh.

### 2.3. Kiểm toán nguồn lực

| Nội dung | Kết quả |
|---|---:|
| Loại nguồn lực | 6 |
| Phân bổ công việc–nguồn lực | 24 |
| Công việc có phân bổ | 20/21 |
| Công việc không có phân bổ | Công việc 6 |
| Tổng khối lượng nguồn lực kế hoạch | 2.008 giờ-người |
| Tổng chi phí nguồn lực kế hoạch | 108.006,40 EUR |
| Giờ vượt công suất trong baseline đã ghi | 0/344 giờ |

Sáu loại nguồn lực gồm project leader, procurement manager, technician, programmer, steeplejack và subcontracted technicians. Baseline được DSLIB phân loại Resource Feasible; kiểm toán tải theo giờ cũng tìm thấy 0 giờ vượt công suất đối với 24 phân bổ được ghi.

Tuy nhiên, công việc 6 (key technical area) không có nhu cầu hoặc phân bổ nguồn lực trong workbook, năm sheet theo dõi và ProTrack. Trong khoảng một giờ công việc này diễn ra, procurement manager đã được phân bổ ở mức 1/1 cho công việc 3. Nếu công việc 6 cần đúng loại nguồn lực này thì sẽ phát sinh quá tải; nhưng nguồn không cho biết công việc 6 thực sự cần loại nguồn lực nào. Do đó kết luận Resource Feasible chỉ áp dụng cho các phân bổ đã được ghi nhận, chưa xác minh đầy đủ cả 21 công việc.

### 2.4. Kịch bản Resource Leveling trên Microsoft Project

Trong mô hình CPM tính sớm v0.2:

- Công việc 9 sử dụng 3 technician từ 26/05 đến 20/06/2011.
- Công việc 12 cũng cần 3 technician và được CPM tính bắt đầu từ 10/06/2011.
- Hai công việc trùng nhau 5 ngày làm việc, tương đương 40 giờ.
- Nhu cầu trong khoảng trùng là 6 người so với công suất tối đa 3 người, tương đương 200%.
- Nhu cầu vượt công suất quy đổi là (6 - 3) × 40 = 120 giờ-người.

Trong kịch bản v0.3, công việc 12 được dịch đến 21–27/06/2011; công việc 13 dịch theo quan hệ phụ thuộc đến 28/06–04/07/2011. Cả hai ngày đều trùng với baseline lịch sử. Việc dịch lịch sử dụng 56 giờ dự trữ chung của nhánh 12 → 13; Total Slack còn 24 giờ. Không cộng hai lần mức dự trữ của hai công việc vì chúng nằm trên cùng nhánh phụ thuộc.

Kết quả đọc lại trực tiếp từ Microsoft Project Professional 16.0:

- Số nguồn lực bị đánh dấu quá tải giảm từ 1 xuống 0.
- Nhu cầu đỉnh technician trong cửa sổ xung đột giảm từ 6 xuống 3 người.
- Ngày kết thúc dự án vẫn là 15/07/2011 17:00.
- 14 công việc găng và 27 quan hệ phụ thuộc không thay đổi.
- Tổng 2.008 giờ-người và 108.006,40 EUR chi phí nguồn lực kế hoạch không thay đổi.
- Các công việc khác ngoài 12 và 13 giữ nguyên ngày và thời lượng.

Đây là kịch bản điều chỉnh thủ công bằng Leveling Delay, không phải kết quả được khẳng định là do chức năng tự động Level Now lựa chọn.

## 3. Thảo luận tổng hợp

### 3.1. Tiến độ tổng thể và tiến độ của từng công việc là hai góc nhìn khác nhau

CPM cho biết thời lượng và cửa sổ thời gian mà mạng phụ thuộc cho phép. EVM cho biết giá trị công việc đạt được tại từng mốc theo dõi. Hai công cụ bổ sung cho nhau: CPM nhận diện công việc găng và khoảng dự trữ; EVM chỉ ra thời điểm và giá trị phần công việc chưa đạt theo kế hoạch.

Trường hợp Agnes cho thấy dự án có thể đạt đủ EV và PV ở kỳ cuối, làm SPI trở về 1, nhưng vẫn hoàn thành muộn 10 ngày làm việc. Vì vậy, kết luận về tiến độ không nên chỉ dựa vào trạng thái hoàn thành hoặc SPI tại kỳ cuối.

### 3.2. Xung đột nguồn lực phụ thuộc vào lịch được đưa vào mô hình

Không có mâu thuẫn giữa kết quả baseline Resource Feasible và trạng thái technician quá tải trong v0.2. Hai kết quả đang đánh giá hai lịch khác nhau:

- Baseline lịch sử đặt công việc 12 sau khi công việc 9 giải phóng 3 technician, nên không có giờ vượt công suất trong 24 phân bổ đã ghi.
- Lịch CPM tính sớm đưa công việc 12 lên sớm 7 ngày làm việc, tạo chồng lấn với công việc 9.
- V0.3 dịch công việc 12 và 13 trở lại ngày baseline, loại bỏ chồng lấn đó.

Do đó, không được viết rằng baseline lịch sử bị quá tải rồi được v0.3 khắc phục. Cách diễn đạt chính xác là: v0.3 xử lý xung đột xuất hiện trong mô hình CPM tính sớm và tái lập ngày baseline của hai công việc.

### 3.3. Kết quả điều phối lịch không đồng nghĩa với tiết kiệm chi phí

V0.3 không bổ sung người, không giảm khối lượng phân công, không thay đổi đơn giá và không giảm chi phí nguồn lực kế hoạch. Hiệu quả được chứng minh là giảm nhu cầu đỉnh về đúng công suất và giữ nguyên ngày kết thúc dự án trong mô hình.

Không có dữ liệu chi phí thực tế độc lập để quy đổi 120 giờ-người nhu cầu vượt công suất thành chi phí làm thêm, thuê ngoài hoặc tổn thất tiền tệ. Vì vậy không tính khoản tiết kiệm giả định vào kết quả chính.

### 3.4. Không thể quy toàn bộ độ trễ lịch sử cho một xung đột nguồn lực

Công việc 12 có SV âm tại TP3 rồi hết SV âm tại TP4; công việc 13, 17 và 18 có SV âm tại TP4. Hai công việc 17 và 18 là công việc găng, nên cần được quản lý sát. Tuy nhiên, năm mốc EVM và dữ liệu bắt đầu thực tế không cung cấp đầy đủ ngày kết thúc thực tế từng công việc, thời lượng thực tế được chủ dự án xác nhận hoặc nhật ký nguyên nhân. Do đó chưa đủ căn cứ để kết luận xung đột technician trong lịch CPM tính sớm là nguyên nhân khiến dự án hoàn thành muộn.

### 3.5. Sàng lọc phương án và ý nghĩa của kịch bản v0.3

Phân tích AGNES-05B ban đầu không giữ lại phương án nào trong 5 nhóm cải tiến vì chưa có đủ bằng chứng về mục tiêu, năng lực và điều kiện thực hiện trên baseline lịch sử. Kịch bản v0.3 được xây dựng sau đó như một thử nghiệm what-if có kiểm soát đối với lịch CPM tính sớm. Hai bước này không mâu thuẫn: một bước sàng lọc phương án triển khai thực tế, bước còn lại kiểm tra định lượng một tình huống giả định trong Microsoft Project.

## 4. Kiến nghị quản lý dự án

Các kiến nghị dưới đây là đề xuất quản lý rút ra từ dữ liệu Agnes, không phải những hành động được xác nhận đã thực hiện trong dự án lịch sử.

| Ưu tiên | Kiến nghị | Căn cứ từ Agnes | Cách kiểm soát đề xuất |
|---|---|---|---|
| 1 | Hoàn thiện nhu cầu nguồn lực công việc 6 trước khi xác nhận baseline khả thi | Công việc 6 chưa có phân bổ; procurement manager đang ở mức 1/1 trong thời gian đó | Ghi loại nguồn lực, số người, giờ công và người chịu trách nhiệm; kiểm tra lại tải theo giờ |
| 1 | Kết hợp kiểm tra CPM và tải nguồn lực trước khi phê duyệt lịch | Lịch CPM tính sớm tạo ra nhu cầu 6/3 technician trong 40 giờ | Chạy kiểm tra tải theo từng giờ và theo từng loại nguồn lực sau mỗi lần thay đổi ngày |
| 1 | Chuẩn hóa dữ liệu tiến độ và chi phí thực tế | Thiếu Actual Finish từng việc và chi phí thực tế độc lập; AC gần như trùng EV | Ghi ngày bắt đầu/kết thúc thực tế, thời lượng, khối lượng hoàn thành và chi phí có chứng từ tại mỗi kỳ |
| 2 | Theo dõi công việc găng và gần găng với chu kỳ ngắn | Công việc 17, 18 găng; công việc 6, 7 chỉ có 3 giờ dự trữ; công việc 11 có 24 giờ | Cập nhật trạng thái, điều kiện bàn giao, người phụ trách và dự báo hoàn thành |
| 2 | Theo dõi Earned Schedule cùng SPI | TP5 có SPI = 1 nhưng SPI(t) = 0,811 và SV(t) = -10 ngày | Báo cáo đồng thời SV, SPI, SV(t), SPI(t); không kết luận đúng tiến độ chỉ từ SPI cuối kỳ |
| 2 | Xác minh lịch làm việc và ngày nghỉ thực tế | Workbook để trống danh sách ngày nghỉ; nghiên cứu nguồn có đề cập kỳ nghỉ ba ngày | Xác nhận lịch làm việc, ngày nghỉ và lịch riêng của nhà thầu trước khi tính lại ngày hoàn thành |
| 2 | Bảo vệ phần dự trữ còn lại sau điều phối | V0.3 sử dụng 56 giờ trong 80 giờ dự trữ chung, còn 24 giờ | Yêu cầu phê duyệt thay đổi khi sử dụng tiếp phần dự trữ còn lại |
| 3 | Chỉ áp dụng Crashing/Fast Tracking khi có dữ liệu năng lực và chi phí biên | Nguồn chưa xác nhận năng suất tăng, nguồn lực bổ sung hoặc khả năng bàn giao từng phần; chạy chồng 17–18 vượt công suất theo phân bổ hiện tại | Có xác nhận kỹ thuật, phân tích chi phí–thời gian và kiểm tra công suất trước khi phê duyệt |

### 4.1. Đề xuất quy trình kiểm soát tiến độ cho dự án tương tự

1. Lập WBS, danh sách công việc và quan hệ phụ thuộc; xác định rõ FS, SS và lag.
2. Xác nhận lịch làm việc, ngày nghỉ và thời lượng của từng công việc.
3. Tính CPM để xác định đường găng, Total Float và Free Float.
4. Gán nguồn lực, công suất và đơn giá; kiểm tra tải theo từng giờ.
5. Hoàn thiện các phân bổ còn thiếu trước khi phê duyệt baseline.
6. Chốt baseline tích hợp tiến độ–nguồn lực và kiểm soát mọi thay đổi bằng phiên bản.
7. Cập nhật PV, EV và AC theo kỳ; đối chiếu AC với dữ liệu kế toán độc lập.
8. Theo dõi SPI(t), SV(t), công việc găng và gần găng; kích hoạt hành động khắc phục khi có sai lệch.
9. Khi điều phối, so sánh ngày hoàn thành, công suất, float còn lại, khối lượng công việc và chi phí; không chỉ nhìn trạng thái Overallocated.
10. Ghi nhận nguyên nhân sai lệch và bài học sau khi kết thúc dự án.

## 5. Giới hạn nghiên cứu

1. Dữ liệu là hồ sơ dự án lịch sử được phát hành trong DSLIB v3.4; không phải nhật ký vận hành trực tiếp được thu thập bởi nhóm nghiên cứu.
2. Công việc 6 thiếu phân bổ nguồn lực nên tính khả thi toàn bộ 21 công việc chưa được xác minh.
3. Workbook không có Actual Finish riêng cho từng công việc; trạng thái Finished tại kỳ chỉ xác nhận công việc đã hoàn thành tính đến ngày chốt.
4. Thời lượng thực tế và chi phí thực tế độc lập của từng công việc không được chủ dự án cung cấp.
5. AC và EV gần như trùng nhau trong dữ liệu phát hành; CPI không thể dùng để khẳng định hiệu quả chi phí thực tế.
6. Danh sách ngày nghỉ trong lịch nguồn để trống, trong khi bài nghiên cứu liên quan có đề cập kỳ nghỉ ba ngày; số ngày làm việc chậm được tính theo lịch workbook.
7. Kịch bản v0.3 là điều chỉnh thủ công trong Microsoft Project; không phải lịch sử thực tế và không chứng minh độ trễ 10 ngày đã được ngăn chặn.
8. Chưa có dữ liệu để xác định quan hệ nhân quả giữa từng công việc, xung đột nguồn lực và ngày hoàn thành thực tế.

## 6. Kết luận

Nghiên cứu cho thấy CPM có thể tái tạo thời lượng baseline 43 ngày của dự án Agnes và xác định 14 công việc găng. EVM cho thấy dự án hoàn thành muộn 10 ngày làm việc theo lịch workbook; SPI truyền thống ở kỳ cuối không phản ánh độ trễ này, trong khi SPI(t) và SV(t) vẫn cho thấy chênh lệch thời gian. Kiểm toán nguồn lực xác nhận baseline không quá tải trong 24 phân bổ đã ghi, nhưng còn thiếu nhu cầu nguồn lực của công việc 6.

Kịch bản v0.3 chứng minh rằng khi lịch CPM tính sớm gây chồng lấn công việc 9 và 12, có thể sử dụng 56 giờ dự trữ chung để điều phối hai công việc 12 và 13 về ngày baseline, đưa nhu cầu technician từ 200% về 100% công suất mà không thay đổi ngày kết thúc dự án. Kết quả này chứng minh tính khả thi của phương án trên mô hình, không chứng minh tiết kiệm chi phí hoặc cải thiện kết quả lịch sử.

Bài học quản lý quan trọng nhất là phải tích hợp tiến độ, nguồn lực và dữ liệu thực tế trong cùng quy trình kiểm soát. Một lịch có thể thỏa mãn CPM nhưng chưa chắc khả thi về nguồn lực; một báo cáo EVM có thể cho SPI bằng 1 khi hoàn thành nhưng vẫn che khuất độ trễ thời gian; và một mô hình được đánh dấu Resource Feasible vẫn cần được kiểm tra các phân bổ còn thiếu. Nhà quản lý cần kiểm soát đồng thời mạng phụ thuộc, công suất, float, chất lượng dữ liệu và thay đổi baseline.

## 7. Nguồn và hồ sơ đối chiếu

- AGNES-01: docs/data_inventory.md và docs/source_register.md.
- AGNES-02B: analysis/cpm/cpm_calculation.md, data/derived/agnes_cpm_results.csv và outputs/tables/cpm_summary.csv.
- AGNES-04A/04B: docs/agnes_evm_data_dictionary.md, docs/agnes_evm_analysis.md và data/processed/agnes_evm_recalculated.csv.
- AGNES-05A/05B: docs/agnes_resource_audit.md, docs/agnes_cross_analysis.md và evidence/05_improvement/.
- AGNES-06A/06B: docs/agnes_msproject_resource_model.md và docs/agnes_resource_leveling_scenario.md.
- AGNES-07: docs/agnes_quantitative_improvement.md và evidence/07_improvement/.
- Batselier & Vanhoucke (2015), DOI: https://doi.org/10.1016/j.ijproman.2014.09.004.
- Ngo, Lucko & Ballesteros-Pérez (2022), DOI: https://doi.org/10.1016/j.autcon.2022.104583.
