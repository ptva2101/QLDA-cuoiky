# AGNES-07 — Đánh giá định lượng hiệu quả cải tiến nguồn lực

**Trạng thái:** Đã đối chiếu lại trên Microsoft Project Professional 16.0 và dữ liệu baseline/EVM của dự án C2011-05.

## 1. Kết luận điều hành

Phương án v0.3 loại bỏ tình trạng quá tải kỹ thuật viên xuất hiện trong mô hình CPM tính sớm v0.2, đồng thời giữ nguyên ngày kết thúc kế hoạch 15/07/2011. Công việc 12 và 13 được dịch 7 ngày làm việc, sử dụng 56 giờ làm việc của Total Slack trên cùng một nhánh. Không bổ sung nhân lực, không thay đổi khối lượng phân công và không làm giảm chi phí nguồn lực kế hoạch.

Tuy nhiên, phải giới hạn đúng phạm vi kết luận: **lịch baseline lịch sử vốn đã Resource Feasible đối với 24 phân bổ được ghi nhận**. Lịch v0.3 khôi phục đúng ngày baseline của công việc 12 và 13; do đó đây là phương án chứng minh khả năng loại bỏ xung đột của lịch CPM tính sớm, không phải bằng chứng rằng baseline lịch sử từng bị quá tải hoặc dự án thực tế đã tiết kiệm chi phí.

## 2. Phạm vi và các mô hình được so sánh

| Mô hình | Ý nghĩa |
|---|---|
| v0.2 — Resource Model | Nạp 24 phân bổ nguồn lực vào lịch CPM tính sớm; giữ nguyên ngày CPM và phát hiện technician quá tải |
| v0.3 — Resource Leveled | Kịch bản điều chỉnh thủ công bằng Leveling Delay ở công việc 12; công việc 13 dịch theo quan hệ phụ thuộc |
| Published baseline | Lịch baseline gốc dùng để kiểm tra xem v0.3 có tái lập được lịch công bố hay không |

Cả ba trường hợp có mốc dự án 18/05/2011 08:00 đến 15/07/2011 17:00, tương ứng 344 giờ làm việc (43 ngày làm việc theo lịch 8 giờ/ngày). v0.2 và v0.3 đều có 21 công việc, 27 quan hệ phụ thuộc, 6 loại nguồn lực và 24 phân bổ.

## 3. Kết quả định lượng chính

| Chỉ tiêu | v0.2 | v0.3 | Chênh lệch |
|---|---:|---:|---:|
| Nguồn lực bị đánh dấu quá tải | 1/6 | 0/6 | Giảm 1 nguồn lực |
| Nhu cầu đỉnh technician trong cửa sổ xung đột | 6 người | 3 người | Giảm 3 người |
| Tỷ lệ nhu cầu/công suất technician | 200% | 100% | Giảm 100 điểm % |
| Thời gian có nhu cầu vượt công suất trong lịch CPM tính sớm | 40 giờ làm việc | 0 giờ | Giảm 40 giờ |
| Nhu cầu công suất vượt mức quy đổi | 120 giờ-người | 0 giờ-người | Giảm 120 giờ-người |
| Ngày kết thúc dự án | 15/07/2011 17:00 | 15/07/2011 17:00 | Không đổi |
| Số công việc găng | 14 | 14 | Không đổi |
| Tổng công nguồn lực kế hoạch | 2.008 giờ-người | 2.008 giờ-người | 0 |
| Tổng chi phí nguồn lực kế hoạch | 108.006,40 EUR | 108.006,40 EUR | 0 EUR |

**Cách hiểu chỉ tiêu quá tải:** từ 10/06 đến 16/06/2011 có 5 ngày làm việc, tương đương 40 giờ. Hai công việc 9 và 12 cùng cần 3 technician, trong khi Max Units của technician là 3. Phần nhu cầu vượt công suất là (6 − 3) × 40 = 120 giờ-người. Đây là mức nhu cầu vượt năng lực theo lịch, không phải số giờ làm thêm hoặc chi phí phát sinh đã xảy ra trong thực tế.

![So sánh nhu cầu technician với công suất](../evidence/07_improvement/charts/agnes07_technician_capacity.svg)

## 4. Điều chỉnh lịch và sử dụng Total Slack

| Công việc | v0.2 — CPM tính sớm | Published baseline | v0.3 — sau điều chỉnh |
|---|---|---|---|
| 12 — Giao và lắp I55 PABX | 10–16/06/2011 | 21–27/06/2011 | 21–27/06/2011 |
| 13 — Lập trình tổng đài PABX | 17–23/06/2011 | 28/06–04/07/2011 | 28/06–04/07/2011 |

- Công việc 12 được nhập Leveling Delay 15.840 phút **thời gian lịch** (11 ngày lịch).
- Do lịch làm việc chỉ có thứ Hai–thứ Sáu, 8 giờ/ngày, ngày bắt đầu thực hiện dịch 7 ngày làm việc, tương đương 56 giờ làm việc.
- Total Slack của công việc 12 và 13 giảm từ 4.800 phút (80 giờ) xuống 1.440 phút (24 giờ).
- 56 giờ slack đã dùng là phần giảm trên cùng nhánh 12 → 13; **không cộng hai lần** vì hai công việc dùng chung khoảng dự trữ của nhánh.
- Ngày kết thúc dự án, đường găng và các quan hệ phụ thuộc được giữ nguyên. Chỉ ngày của công việc 12 và công việc 13 thay đổi.

## 5. Chi phí và khối lượng nguồn lực

Đối chiếu Resource Sheet và Project COM cho thấy từng nguồn lực giữ nguyên Work và Cost giữa v0.2 và v0.3:

| Nguồn lực | Work kế hoạch | Chi phí kế hoạch |
|---|---:|---:|
| project leader | 72 giờ-người | 7.200,00 EUR |
| procurement manager | 8 giờ-người | 440,00 EUR |
| technician | 656 giờ-người | 30.176,00 EUR |
| programmer | 80 giờ-người | 6.400,00 EUR |
| steeplejack | 40 giờ-người | 200,00 EUR |
| subcontracted technicians | 1.152 giờ-người | 63.590,40 EUR |
| **Tổng** | **2.008 giờ-người** | **108.006,40 EUR** |

Mức giảm chi phí nguồn lực kế hoạch: **0 EUR (0%)**. Kết quả này hợp lý vì v0.3 chỉ thay đổi thời điểm thực hiện, không thay đổi số người, khối lượng công việc, đơn giá hoặc phí sử dụng nguồn lực. Không có căn cứ để tuyên bố phương án tạo ra tiết kiệm chi phí thực tế.

## 6. Đối chiếu với baseline và kết quả thực tế

Đây là điểm cần trình bày rõ trong báo cáo:

1. Kiểm toán baseline AGNES-05A cho thấy 24 phân bổ nguồn lực đã ghi nhận có **0 giờ vượt công suất** trong 344 giờ làm việc. Baseline được phân loại Resource Feasible.
2. Baseline đặt công việc 12 vào 21–27/06 và công việc 13 vào 28/06–04/07. Đây cũng chính là ngày của hai công việc trong v0.3.
3. Vì vậy, v0.3 không cải thiện một baseline đang quá tải; nó loại bỏ xung đột chỉ xuất hiện khi mô hình CPM v0.2 cho công việc 12 bắt đầu sớm hơn baseline.
4. Hồ sơ EVM cho biết dự án hoàn thành theo ghi nhận ngày 29/07/2011, muộn 14 ngày lịch và 10 ngày làm việc so với baseline 15/07. v0.3 là kịch bản kế hoạch, không mô phỏng lại tiến độ thực tế và không chứng minh rằng điều chỉnh này sẽ loại bỏ độ trễ thực tế.

## 7. Giới hạn dữ liệu

- Công việc 6 (*key technical area*) không có phân bổ nguồn lực trong workbook, năm sheet theo dõi hoặc ProTrack. Nhu cầu của công việc này chưa biết; do đó kết luận Resource Feasible chỉ áp dụng cho 24 phân bổ đã ghi.
- Các assignment là nguồn lực kế hoạch, không phải số người hoặc giờ công thực tế được xác nhận.
- Không có chứng từ chi phí thực tế độc lập để kết luận tiết kiệm chi phí.
- Leveling Delay của công việc 12 được nhập thủ công để kiểm tra một phương án khả thi; không được mô tả là kết quả tự động của nút Level Now.
- Chỉ có thể kết luận về hai mô hình và các dữ liệu nguồn hiện có; không suy diễn nguyên nhân khiến dự án thực tế hoàn thành muộn.

## 8. Kết luận có thể sử dụng trong bài tập

> Khi nạp nguồn lực vào lịch CPM tính sớm, công việc 9 và 12 tạo ra nhu cầu 6 kỹ thuật viên trong 40 giờ làm việc, gấp 2 lần công suất tối đa 3 người. Kịch bản v0.3 dịch công việc 12 và công việc kế nhiệm 13 tổng cộng 7 ngày làm việc, sử dụng 56 giờ Total Slack của nhánh, đưa nhu cầu technician về đúng 100% công suất và loại bỏ trạng thái quá tải trong Microsoft Project. Ngày kết thúc dự án vẫn là 15/07/2011; đường găng, quan hệ phụ thuộc, tổng 2.008 giờ-người và chi phí nguồn lực kế hoạch 108.006,40 EUR không thay đổi. Do baseline gốc vốn đã không có giờ vượt công suất trong 24 phân bổ đã ghi, kết quả nên được diễn giải là kiểm chứng một phương án khôi phục lịch CPM tính sớm về baseline khả thi, không phải bằng chứng cải thiện hiệu suất thực tế hoặc tiết kiệm chi phí của dự án lịch sử.

## 9. Nguồn dữ liệu

- `docs/agnes_msproject_resource_model.md`
- `docs/agnes_resource_leveling_scenario.md`
- `docs/agnes_cross_analysis.md`
- `docs/agnes_resource_audit.md`
- `docs/agnes_evm_analysis.md`
- `evidence/06_msproject/agnes_resource_model_verification.csv`
- `evidence/06_msproject/agnes_resource_leveled_v0.3_verification.csv`
- `evidence/06_msproject/agnes_resource_leveled_v0.3_resource_summary.csv`
- `evidence/05_improvement/agnes_resource_audit.json`
