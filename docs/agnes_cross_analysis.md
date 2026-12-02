# AGNES-05B — Đối chiếu CPM, EVM và nguồn lực

**Chưa có phương án đủ căn cứ để dựng lịch cải tiến.** Phát hiện chính là chênh lệch 7 ngày làm việc giữa lịch tính sớm và baseline của công việc 12. Mạng CPM cho phép việc 12 bắt đầu sớm hơn, nhưng tải kỹ thuật viên khi đó vượt công suất. Tại TP4, các việc 17 và 18 vừa có chênh lệch EVM âm vừa nằm trên đường găng, nên cần theo dõi sát các mốc bàn giao của hai việc này. [Bằng chứng kiểm tra](../evidence/05_improvement/agnes_cross_analysis.json)

## Phương pháp

- Ghép sáu CSV CPM, EVM và nguồn lực theo ID công việc, ID nguồn lực và kỳ theo dõi. Kiểm tra tên, ngày baseline, số lượng bản ghi và tổng PV/EV/AC tới cent. Có 21 công việc, 27 quan hệ, 105 dòng EVM và 24 phân bổ của 6 loại nguồn lực. Tên tệp và SHA-256 được lưu trong JSON.
- Tính lượt tiến/lùi trên lịch nguồn 8 giờ/ngày, thứ Hai–thứ Sáu, nghỉ trưa 12:00–13:00. Với FS, mốc sớm nhất của việc sau lấy từ EF của việc trước cộng lag. Với SS, dùng ES của việc trước cộng lag. `Total Float = LS − ES`. Kết quả khớp đủ 21 dòng với AGNES-02B. [Kết quả CPM trước đó](../data/derived/agnes_cpm_results.csv) · [Phương pháp CPM của PMI](https://www.pmi.org/learning/library/critical-path-method-calculations-scheduling-8040)
- Tính `SV = EV − PV` ở cấp công việc từ bản xuất lịch sử. Tải nguồn lực dùng số người phân bổ mỗi giờ theo lịch, công suất kế hoạch và khoảng thực hiện `[Start, Finish)`. Hai phép tính trả lời hai câu hỏi khác nhau về giá trị công việc đạt được và khả năng bố trí nguồn lực theo kế hoạch.

## Công việc 12, 13, 17 và 18

Ngày giờ trong bảng đều thuộc năm 2011. Ngưỡng gần găng dùng để sàng lọc trong phân tích này là **Total Float dương và không quá 24 giờ làm việc** (3 ngày).

| ID · Công việc | ES | EF | LS | LF | Total Float | Đánh giá |
|---|---|---|---|---|---:|---|
| 12 · Giao và lắp I55 PABX | 10/06 08:00 | 16/06 17:00 | 24/06 08:00 | 30/06 17:00 | 80 giờ | Baseline dùng 56 giờ của khoảng dự trữ, còn 24 giờ tới LS |
| 13 · Lập trình tổng đài PABX | 17/06 08:00 | 23/06 17:00 | 01/07 08:00 | 07/07 17:00 | 80 giờ | Baseline dùng 56 giờ của khoảng dự trữ, còn 24 giờ tới LS |
| 17 · Lắp vị trí điều khiển OSPC | 08/07 08:00 | 11/07 17:00 | 08/07 08:00 | 11/07 17:00 | 0 giờ | Găng |
| 18 · Kiểm thử vị trí điều khiển OSPC | 12/07 08:00 | 12/07 17:00 | 12/07 08:00 | 12/07 17:00 | 0 giờ | Găng |

Theo Total Float, các việc gần găng của toàn mạng là **6, 7** (3 giờ mỗi việc) và **11** (24 giờ). Xét riêng `LS − Baseline Start`, việc 12 và 13 còn 24 giờ trên cùng nhánh `12 → 13 → 17`. Hai khoảng dự trữ này dùng chung, vì 13 bắt đầu ngay sau khi 12 kết thúc trên baseline. Các mốc `Actual Start` của 12 và 13 ghi trong TP4 muộn hơn baseline 80 giờ làm việc ở mỗi việc và muộn hơn LS của CPM baseline 56 giờ. Đây là phép so mốc lịch sử với cửa sổ kế hoạch, chưa xác định nguyên nhân hoặc số ngày đóng góp vào độ trễ cuối dự án.

| ID | SV tại TP3 (EUR) | SV tại TP4 (EUR) | Trạng thái và ngày bắt đầu ghi nhận ở TP4 | Nguồn lực kế hoạch (số người / công suất) |
|---|---:|---:|---|---|
| 12 | −14.027,28 | 0,00 | `Finished`, 05/07 08:00 | technician 3/3, steeplejack 1/1 |
| 13 | 0,00 | −2.560,00 | `Started`, 12/07 08:00 | programmer 1/1 |
| 17 | 0,00 | −5.881,30 | `Not Started`, chưa ghi ngày | technician 3/3, programmer 1/1 |
| 18 | 0,00 | −1.008,00 | `Not Started`, chưa ghi ngày | technician 1/3, programmer 1/1 |

Tại TP3, việc 12 có PV 14.027,28 EUR và EV bằng 0, tương ứng toàn bộ SV âm của dự án khi làm tròn tới cent. Tại TP4, việc 12 đạt đủ PV, còn ba việc 13, 17 và 18 cộng lại thành **−9.449,30 EUR**, khớp SV cấp dự án. Trong đó hai việc găng 17 và 18 đóng góp **−6.889,30 EUR**. Tỷ trọng SV đo khoảng hụt theo giá trị ngân sách. Nguồn chỉ có các mốc theo dõi và phân bổ kế hoạch, nên việc khoảng hụt chuyển sang công việc kế nhiệm chưa chứng minh chuỗi nguyên nhân thực tế. [Phân tích EVM](agnes_evm_analysis.md) · [Kiểm toán nguồn lực](agnes_resource_audit.md)

## Baseline 43 ngày và các khoảng chờ

Lượt tính CPM và baseline đã lưu cùng bắt đầu **18/05/2011 08:00**, kết thúc **15/07/2011 17:00**, tổng **344 giờ làm việc**. Cả 25 quan hệ FS lag 0 và hai quan hệ SS `9 → 10`, `9 → 11` lag +24 giờ làm việc đều được thỏa mãn trong baseline. `Baseline Start − ES` có thể gồm cả thời gian chờ kế thừa. Để tìm khoảng chờ tại chính công việc, lấy giờ bắt đầu baseline trừ mốc muộn nhất mà các tiền nhiệm cho phép theo baseline.

| ID | Chờ riêng sau mốc tiền nhiệm (giờ LV) | Bắt đầu baseline sau ES (giờ LV) | Bằng chứng |
|---:|---:|---:|---|
| 4 | 106 | 106 | Quan hệ `2 → 4` là FS lag 0. Nguồn chưa ghi lý do chờ. |
| 5 | 72 | 178 | Quan hệ `4 → 5` là FS lag 0. 106 giờ còn lại kế thừa từ việc 4. Nguồn chưa ghi lý do chờ thêm. |
| 6 | 1 | 1 | Quan hệ `2 → 6` là FS lag 0. Việc 7 bắt đầu ngay sau việc 6 và kế thừa 1 giờ này. |
| 11 | 12 | 12 | Bắt đầu muộn hơn yêu cầu SS +24 giờ. Tải kỹ thuật viên thuê ngoài khi ghép với việc 10 vẫn nằm trong công suất. Lý do chờ chưa được xác minh. |
| 12 | 56 | 56 | Các tiền nhiệm FS cho phép bắt đầu 10/06 08:00. Việc 9 dùng hết 3 kỹ thuật viên đến 20/06 17:00. Baseline đặt việc 12 vào 21/06 08:00. Việc 13 kế thừa 56 giờ và bắt đầu ngay sau khi việc 12 kết thúc. |

Kiểm tra tải tại **các mốc ES/EF của CPM** cho thấy việc 9 và 12 cùng cần **6 kỹ thuật viên** trong **40 giờ làm việc** từ 10/06 08:00 đến 16/06 17:00, vượt công suất 3. Trong lịch baseline đã lưu, việc 12 bắt đầu ngay sau khi nguồn lực này được giải phóng. Mốc chờ 56 giờ phù hợp với ràng buộc công suất khi giữ số người được gán. Hồ sơ chưa xác nhận đây là lý do người lập lịch chọn ngày 21/06, cũng chưa cho biết tại sao việc 12 thực tế bắt đầu 05/07.

## Công việc 6 và phạm vi `Resource Feasible`

`Baseline Schedule!I9` và `F11` ở cả năm sheet theo dõi đều trống. ProTrack có Activity 6 nhưng không có dòng phân bổ cho ID này. Vì vậy chưa biết **nguồn lực nào, số người, giờ công kế hoạch và phân bố tải** cho việc 6. Kế hoạch ghi thời lượng 1 giờ (24/05, 09:00–10:00), chi phí nguồn lực 0 EUR và chi phí cố định 1 EUR. Các mức chi phí đó không xác định nhu cầu nguồn lực.

Kiểm tra các phân bổ đã ghi cho thấy **0 giờ vượt công suất** trong baseline, nhất quán với `Resource Feasible`. Trong giờ việc 6 diễn ra, nhóm `procurement manager` đã ở mức **1/1** vì việc 3. Mọi nhu cầu bổ sung của việc 6 với đúng nhóm đó sẽ vượt công suất trong mô hình. Các nhóm khác có phần công suất chưa sử dụng, nhưng chưa biết nhóm nào phù hợp với việc 6. Kết luận khả thi chỉ áp dụng cho 24 phân bổ có dữ liệu, còn tính khả thi khi tính cả việc 6 chưa được xác minh. [Metadata kiểm toán nguồn lực](../evidence/05_improvement/agnes_resource_audit.json)

## Sàng lọc phương án

Tiêu chí giữ lại là có mục tiêu cải thiện đo được và đủ bằng chứng rằng mô hình, công suất và điều kiện thực hiện cho phép thay đổi. Resource Leveling xử lý xung đột công suất và có thể đổi đường găng. Resource Smoothing dùng float để điều chỉnh tải trong khi bảo toàn đường găng. [PMI Lexicon, nhóm kỹ thuật tối ưu nguồn lực](https://www.pmi.org/-/media/pmi/documents/registered/pdf/pmbok-standards/pmi-lexicon-pm-terms.pdf?rev=447328d841c249af985d14177ddd5f95#page=27)

| Phương án | Bằng chứng định lượng | Kết quả sàng lọc |
|---|---|---|
| Resource Leveling | Baseline có 0 giờ quá tải đã ghi. Mốc tính sớm CPM quá tải technician trong 40 giờ, còn baseline đã tránh điểm chồng này. | Chưa có quá tải baseline quan sát được để xử lý. Kiểm tra lại sau khi xác minh nhu cầu việc 6 hoặc khi có thay đổi công suất đã được xác nhận. |
| Resource Smoothing | Tải đỉnh đang bằng mức thấp nhất suy ra từ tải của từng phân bổ hoặc các việc găng bắt buộc chạy đồng thời khi giữ thời lượng, số người và đích 43 ngày. Hai việc 15/16 có float 0, cùng cần 6 kỹ thuật viên thuê ngoài tại cùng thời điểm. | Dịch chuyển trong float không thể hạ các đỉnh đã kiểm tra. Chưa có mục tiêu san đều khác hoặc điều kiện phân giờ đã được xác minh. |
| Crashing | Việc 17 và 18 có float 0, thời lượng 16 và 8 giờ. Cả hai cần programmer 1/1, việc 17 còn dùng technician 3/3. | Chưa có thời lượng rút ngắn khả thi, mức tăng năng suất, nguồn bổ sung đã xác nhận và chi phí biên. [PMI, phân tích đánh đổi thời gian và chi phí](https://www.pmi.org/learning/library/performing-crash-analysis-alternative-cost-schedule-6750) |
| Fast Tracking | Việc 17 → 18 là FS. Chạy chồng ở mức phân bổ đã ghi cần technician 4/3 và programmer 2/1. Hai quan hệ SS hiện có đều quy định lag +3 ngày. | Chưa có xác nhận cho bàn giao từng phần hoặc phân bổ theo giai đoạn để chạy chồng trong giới hạn. [PMI, phân tích Fast Tracking và Crashing](https://www.pmi.org/learning/library/2019/04/07/15/35/managing-crashed-fastracked-shorten-interval-project-7603) |
| Resequencing | Rút 56 giờ chờ của việc 12 bằng cách bắt đầu sớm vướng công suất 3 kỹ thuật viên. Các khoảng chờ 106 giờ của việc 4 và 72 giờ của việc 5 nằm trên nhánh chưa chi phối ngày kết thúc. | Chưa có thứ tự thay thế được xác nhận và mang lại lợi ích tiến độ toàn dự án hoặc chi phí. |

CSV phương án giữ lại chỉ có tiêu đề vì **0/5 phương án** đạt đồng thời hai tiêu chí. JSON lưu quyết định và dữ liệu cần xác minh cho từng phương án. [CSV phương án đủ điều kiện](../data/processed/agnes_improvement_candidates.csv) · [Kết quả sàng lọc chi tiết](../evidence/05_improvement/agnes_cross_analysis.json)
