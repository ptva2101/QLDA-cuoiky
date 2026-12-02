# AGNES-08 — Hướng dẫn thuyết trình và bảo vệ

## 1. Bài trình bày mở đầu khoảng 90 giây

Đề tài của em sử dụng dữ liệu lịch sử dự án Telecom System Agnes, mã C2011-05, thuộc bộ dữ liệu DSLIB v3.4. Mục tiêu là phân tích tiến độ, đánh giá kết quả thực hiện và kiểm tra khả năng điều phối nguồn lực bằng các công cụ quản lý dự án.

Đầu tiên, em tái dựng mạng CPM gồm 21 công việc và 27 quan hệ phụ thuộc. Kết quả cho thời lượng 43 ngày làm việc, khớp với baseline từ ngày 18/05 đến 15/07/2011, đồng thời xác định 14 công việc găng.

Tiếp theo, em phân tích EVM tại năm kỳ theo dõi. Dự án hoàn thành ngày 29/07/2011, muộn 10 ngày làm việc theo lịch trong workbook. Một điểm đáng chú ý là SPI trở về 1 khi hoàn thành, nhưng SPI(t) chỉ đạt khoảng 0,811, nên cần sử dụng Earned Schedule để nhìn đúng độ trễ thời gian. Dữ liệu chi phí có giới hạn vì AC gần như trùng EV và không có chi phí thực tế độc lập.

Sau đó, em kiểm toán sáu loại nguồn lực và 24 phân bổ. Baseline không có giờ vượt công suất trong các phân bổ được ghi, nhưng công việc 6 chưa có nhu cầu nguồn lực. Khi áp dụng ngày CPM tính sớm vào mô hình Microsoft Project, công việc 9 và 12 tạo ra nhu cầu sáu kỹ thuật viên trong khi chỉ có ba người. Em xây dựng kịch bản v0.3, sử dụng 56 giờ dự trữ để điều phối hai công việc 12 và 13 về đúng ngày baseline mà không làm thay đổi ngày kết thúc dự án.

Kết luận của em là cần quản lý tích hợp tiến độ, nguồn lực và chất lượng dữ liệu thực tế; đồng thời không diễn giải kịch bản mô phỏng thành kết quả lịch sử hoặc khoản tiết kiệm chi phí đã xảy ra.

## 2. Dàn ý slide đề xuất

| Slide | Tiêu đề | Nội dung cần thể hiện |
|---:|---|---|
| 1 | Giới thiệu dự án Agnes | Mã dự án, lĩnh vực, nguồn dữ liệu DSLIB v3.4, mục tiêu phân tích |
| 2 | Dữ liệu và phương pháp | Excel, ProTrack, Project Card; CPM, EVM, kiểm toán nguồn lực, Microsoft Project |
| 3 | Kết quả CPM | 21 công việc, 27 quan hệ, 43 ngày làm việc, 14 công việc găng |
| 4 | Kết quả EVM | Bảng TP1–TP5, SPI và SPI(t), hoàn thành muộn 10 ngày làm việc |
| 5 | Phân tích nguồn lực | 6 loại nguồn lực, 24 phân bổ, 0 giờ vượt công suất baseline, thiếu dữ liệu công việc 6 |
| 6 | Kịch bản điều phối v0.2 → v0.3 | Chồng lấn 6/3 technician, 40 giờ, dùng 56 giờ float, ngày kết thúc không đổi |
| 7 | Thảo luận và giới hạn | Baseline khác lịch CPM tính sớm; AC gần EV; không quy nguyên nhân trễ khi thiếu bằng chứng |
| 8 | Kết luận và kiến nghị | Hoàn thiện dữ liệu nguồn lực, kiểm soát đường găng, theo dõi Earned Schedule và chi phí độc lập |

## 3. Câu hỏi giảng viên có thể đặt và câu trả lời

### Câu 1. Tại sao chọn dự án Agnes?

Dữ liệu Agnes có hồ sơ dự án tương đối đầy đủ trong DSLIB v3.4, gồm workbook Excel, tệp ProTrack và Project Card. Có 21 công việc, quan hệ phụ thuộc, baseline, năm kỳ theo dõi EVM và thông tin nguồn lực. Vì vậy có thể kiểm tra chéo CPM, EVM và Resource Management trên cùng một dự án. Tuy nhiên, dữ liệu vẫn có giới hạn về chi phí thực tế và phân bổ nguồn lực công việc 6.

### Câu 2. Dự án này là Waterfall hay Agile?

Bộ dữ liệu không ghi rõ nhãn phương pháp quản lý chính thức. Tuy nhiên, hồ sơ có baseline cố định, mạng quan hệ phụ thuộc, thời lượng công việc và các kỳ kiểm soát; vì vậy nghiên cứu sử dụng cách tiếp cận lập kế hoạch dự báo/truyền thống (predictive), gần với Waterfall để phân tích. Không nên khẳng định tài liệu nguồn đã xác nhận dự án chính thức áp dụng Waterfall.

### Câu 3. Vì sao CPM tính ra 43 ngày?

Vì mô hình sử dụng 21 công việc, 27 quan hệ phụ thuộc gồm 25 FS và hai SS có lag ba ngày làm việc, theo lịch thứ Hai đến thứ Sáu, mỗi ngày tám giờ. Sau lượt tính tiến và tính lùi, đường găng cho thời lượng 43 ngày làm việc, trùng thời lượng baseline trong nguồn.

### Câu 4. Đường găng gồm những công việc nào?

Các ID là 1, 2, 3, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20 và 21. Có bốn tổ hợp tuyến găng hoàn chỉnh do hai cặp công việc song song 15/16 và 19/20.

### Câu 5. Vì sao dự án đã hoàn thành mà SPI vẫn bằng 1, nhưng thực tế lại chậm?

Khi hoàn thành, EV và PV cùng đạt BAC nên SV bằng 0 và SPI bằng 1 theo công thức. SPI truyền thống ở thời điểm này không còn thể hiện số ngày hoàn thành muộn. Earned Schedule cho SPI(t) khoảng 0,811 và SV(t) âm 10 ngày làm việc, phản ánh thời gian thực hiện dài hơn kế hoạch.

### Câu 6. Có thể kết luận dự án kiểm soát chi phí tốt vì CPI bằng 1 không?

Không. AC và EV gần như trùng nhau trong bản xuất; sai lệch lớn nhất chỉ 0,000276375 EUR. Project Card cũng ghi thiếu chi phí thực tế độc lập do chủ dự án cung cấp. Vì vậy CPI gần 1 chỉ mô tả dữ liệu phát hành, chưa chứng minh hiệu quả kiểm soát chi phí thực tế.

### Câu 7. Nếu baseline đã Resource Feasible, tại sao v0.2 lại có quá tải?

Vì đây là hai lịch khác nhau. Baseline đặt công việc 12 sau khi công việc 9 kết thúc. Mô hình v0.2 dùng ngày bắt đầu sớm CPM nên đưa công việc 12 lên sớm bảy ngày làm việc, làm hai công việc trùng nhau và cùng cần ba technician. Do đó quá tải xuất hiện trong lịch CPM tính sớm, không phải trong baseline lịch sử.

### Câu 8. Con số 120 giờ-người có nghĩa là gì?

Đây là nhu cầu nguồn lực vượt công suất theo mô hình: trong 40 giờ làm việc, nhu cầu sáu người vượt công suất ba người, nên (6 - 3) × 40 = 120 giờ-người. Nó không phải 120 giờ làm thêm đã được thực hiện, cũng không phải chi phí phát sinh thực tế.

### Câu 9. V0.3 đã cải thiện những gì?

V0.3 dịch công việc 12 và 13 bảy ngày làm việc, dùng 56 giờ dự trữ chung của nhánh. Nhu cầu technician trong cửa sổ xung đột giảm từ 200% xuống 100% công suất. Dự án vẫn kết thúc ngày 15/07/2011, đường găng và quan hệ phụ thuộc không đổi. V0.3 tái lập ngày baseline của hai công việc.

### Câu 10. Vì sao không nói v0.3 tiết kiệm chi phí?

Vì tổng giờ công nguồn lực kế hoạch vẫn là 2.008 giờ-người và chi phí nguồn lực vẫn là 108.006,40 EUR. Phương án chỉ thay đổi thời điểm thực hiện. Không có dữ liệu thực tế độc lập để tính khoản tiết kiệm hoặc chi phí tránh được.

### Câu 11. V0.3 có chứng minh dự án sẽ không bị trễ 10 ngày không?

Không. Đây là kịch bản mô phỏng trên lịch CPM tính sớm, không phải tái dựng toàn bộ điều kiện thực tế. Dữ liệu không đủ để xác định nguyên nhân của độ trễ lịch sử hoặc chứng minh việc điều phối này sẽ ngăn được độ trễ đó.

### Câu 12. Tại sao công việc 6 quan trọng?

Công việc 6 có thời lượng một giờ và chỉ có ba giờ Total Float, nhưng không có loại nguồn lực hay số người được ghi trong workbook, các sheet theo dõi hoặc ProTrack. Do đó chưa thể xác nhận đầy đủ tính khả thi nguồn lực. Trong thời gian đó procurement manager đã được phân bổ 1/1 cho công việc 3; nếu công việc 6 cũng cần nguồn lực này thì có thể phát sinh xung đột.

### Câu 13. Vì sao không chọn Crashing hoặc Fast Tracking?

Nguồn không cung cấp năng suất rút ngắn, nguồn lực bổ sung đã xác nhận, chi phí biên hoặc điều kiện bàn giao từng phần. Theo phân bổ hiện tại, chạy chồng công việc 17 và 18 cần bốn technician so với công suất ba và hai programmer so với công suất một. Vì vậy chưa đủ căn cứ để đề xuất hai phương án này.

### Câu 14. Hạn chế lớn nhất của nghiên cứu là gì?

Ba hạn chế chính là: công việc 6 thiếu phân bổ nguồn lực; thiếu Actual Finish, thời lượng thực tế và chi phí thực tế độc lập theo từng công việc; và lịch nguồn không ghi ngày nghỉ dù tài liệu nghiên cứu liên quan có đề cập kỳ nghỉ ba ngày. Các hạn chế này khiến nghiên cứu có thể đánh giá mô hình và dữ liệu phát hành, nhưng không thể khẳng định toàn bộ nguyên nhân thực tế gây trễ.

## 4. Các câu cần tránh trả lời quá mức bằng chứng

| Không nên nói | Nên nói |
|---|---|
| Baseline lịch sử bị quá tải nguồn lực | Baseline không có giờ vượt công suất trong 24 phân bổ đã ghi |
| V0.3 đã sửa lỗi của dự án lịch sử | V0.3 xử lý xung đột trong lịch CPM tính sớm |
| Dự án tiết kiệm 120 giờ công | Mô hình có 120 giờ-người nhu cầu vượt công suất trong cửa sổ xung đột |
| CPI = 1 chứng minh quản lý chi phí tốt | AC gần như trùng EV; thiếu chi phí thực tế độc lập |
| V0.3 giúp dự án chắc chắn không trễ | V0.3 giữ ngày kết thúc trong mô hình, không chứng minh tránh được độ trễ thực tế |
| Công việc 6 không cần nhân lực | Nhu cầu nguồn lực công việc 6 chưa được ghi nhận |

## 5. Checklist trước khi bảo vệ

- [ ] Có thể giải thích 25 FS và 2 SS, trong đó SS có lag ba ngày làm việc.
- [ ] Phân biệt ES/EF/LS/LF, Total Float và Free Float.
- [ ] Giải thích vì sao 14 công việc găng và bốn tổ hợp tuyến găng.
- [ ] Giải thích vì sao SPI bằng 1 nhưng SPI(t) chỉ khoảng 0,811 ở TP5.
- [ ] Nêu được hạn chế AC gần như trùng EV.
- [ ] Phân biệt baseline Resource Feasible với mô hình CPM tính sớm bị quá tải.
- [ ] Giải thích phép tính 120 giờ-người và 56 giờ float.
- [ ] Nêu được công việc 6 thiếu dữ liệu nguồn lực.
- [ ] Không tuyên bố có tiết kiệm chi phí hoặc tránh được độ trễ thực tế.
- [ ] Có thể mở các file Microsoft Project v0.2 và v0.3 nếu giảng viên yêu cầu đối chiếu.
