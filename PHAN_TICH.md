Phân tích và thiết kế: dọn đơn Pharmacity

1. Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy.
=>
    * Dữ liệu dùng chung:
        + Một đơn là list [mã đơn, trạng thái "MOI"/"HUY", số tiền]; orders là list các đơn, xếp theo thời gian nhận.
        + Dữ liệu mẫu make_orders() (bản sao, có sẵn), 9 đơn:
        | Vị trí | Mã | Trạng thái | Tiền |
        |---|---|---|---|
        | 0 | PC1001 | MOI | 120.000đ |
        | 1 | PC1002 | HUY | 45.000đ |
        | 2 | PC1003 | MOI | 89.000đ |
        | 3 | PC1003 | MOI | 89.000đ (trùng liền nhau) |
        | 4 | PC1004 | HUY | 230.000đ |
        | 5 | PC1005 | MOI | 56.000đ |
        | 6 | PC1005 | MOI | 56.000đ (trùng) |
        | 7 | PC1005 | MOI | 56.000đ (trùng) |
        | 8 | PC1006 | MOI | 310.000đ |
    * Hàm dọn danh sách (don_thuoc.py, tại chỗ, một lượt, không pop/remove/insert):
        + compact(orders) -> (số đơn "MOI", số lần gán). Mẫu -> (7, 12); 7 đơn đầu PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006; 2 đơn HUY ở cuối; độ dài vẫn 9. compact([]) -> (0, 0).
        + drop_cancelled(orders) -> int số đơn đã bỏ. Mẫu -> 2, còn 7 đơn; gọi lần nữa -> 0.
        + merge_duplicates(orders) -> int số đơn đã bỏ. Mẫu -> 3, còn PC1001, PC1002, PC1003, PC1004, PC1005, PC1006.
        + reverse_in_place(orders) -> None, đảo ngược chính list (phần tử cuối lên đầu, vẫn là cùng các list đơn).
    * Chức năng 1 - Xem danh sách đơn: show_orders(orders):
        + Thường: mỗi đơn một dòng "<i>. <mã> | <trạng thái> | <tiền>", ví dụ "1. PC1001 | MOI | 120.000đ", cuối cùng "Tổng: 9 đơn".
        + Bẫy 3: danh sách rỗng -> "Chưa có đơn nào."
    * Chức năng 2 - Nhận đơn: add_order(orders, mã, số tiền) -> đơn mới (nhắc "Mã đơn: ", "Số tiền: "):
        + Thường: (" pc1007", "75000") -> thêm ["PC1007", "MOI", 75000] vào CUỐI (append, không dịch phần tử nào), main in "Đã nhận đơn PC1007: 75.000đ."
        + Bẫy 5 - mã sai dạng: "PC12", "AB1234", "PC12345", "PC12a4", "" -> "Lỗi: Mã đơn phải có dạng PC và 4 chữ số"
        + Bẫy 5 - số tiền sai: "0", "-5", "1.5", "abc", "" -> "Lỗi: Số tiền phải là số nguyên dương"
        + Thứ tự kiểm tra: mã trước, số tiền sau (nhập "PC12" và "1000" báo lỗi mã). Lỗi thì danh sách giữ nguyên.
    * Chức năng 3 - Hủy đơn: cancel_order(orders, mã) -> số đơn đã hủy (nhắc "Mã đơn: "):
        + Thường: mẫu "pc1005" -> 3 đơn PC1005 chuyển "HUY" -> "Đã hủy 3 đơn."; sau khi gộp trùng chỉ còn 1 -> "Đã hủy 1 đơn."
        + Bẫy 5 - mã không có hoặc đã hủy hết: "PC1002" (đang HUY), "PC9999" -> "Lỗi: Không có đơn PC1002 đang chờ"
        + Chỉ đổi trạng thái tại chỗ, không xóa; vị trí các đơn không đổi.
    * Chức năng 4 - Dọn danh sách (menu phụ "1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự", nhắc "Chọn thao tác: "):
        + 1 - drop_cancelled: mẫu -> "Đã bỏ 2 đơn hủy. Còn 7 đơn."
            - Bẫy 1 (giữ thứ tự): còn lại đúng thứ tự nhận PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006.
            - Bẫy 3: rỗng -> "Đã bỏ 0 đơn hủy. Còn 0 đơn."; không có đơn hủy -> "Đã bỏ 0 đơn hủy. Còn <n> đơn."
            - Bẫy 4: 200.000 đơn (100.000 HUY xen kẽ) -> bỏ 100.000 trong ~12 ms.
        + 2 - merge_duplicates: mẫu -> "Đã gộp 3 đơn trùng. Còn 6 đơn."
            - Bẫy 2: A, B, A -> "Đã gộp 0 đơn trùng. Còn 3 đơn." (chỉ gộp đơn LIỀN NHAU).
            - Bẫy 3: rỗng, một đơn -> "Đã gộp 0 đơn trùng. Còn 0/1 đơn."
        + 3 - reverse_in_place: -> "Đã đảo thứ tự danh sách." (xem lại thì đơn mới nhất lên đầu).
            - Bẫy 3: rỗng hoặc một đơn -> vẫn in "Đã đảo thứ tự danh sách.", danh sách giữ nguyên.
        + Bẫy 5: chọn khác 1/2/3 -> "Lựa chọn không hợp lệ."
    * Chức năng 5 - Thoát: in "Đã chốt danh sách đơn. Tạm biệt!". Hết dữ liệu nhập (EOF) cũng thoát như vậy.
    * Bẫy 5 - menu chính: "x", "0", "9", "" -> "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
--------------------------------------------------------------
2. Luồng chương trình (mã giả).
=>
    orders = make_orders()
    lặp mãi:
        in menu chính
        choice = nhập "Chọn chức năng (1-5): "
        nếu choice = "5": in "Đã chốt danh sách đơn. Tạm biệt!", thoát vòng lặp
        nếu choice là "1".."4": gọi chức năng tương ứng
        ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        hàm nghiệp vụ báo ValueError -> in "Lỗi: <thông báo>" rồi quay lại menu (không dừng chương trình)

    compact(orders):
        write = 0; assigns = 0
        với read = 0 .. n - 1:
            nếu orders[read] là "MOI":
                nếu read != write: đổi chỗ orders[write] và orders[read]; assigns += 2
                write += 1
        trả (write, assigns)

    drop_cancelled(orders):
        kept, _ = compact(orders)
        removed = len(orders) - kept
        del orders[kept:]                       # cắt đuôi MỘT lần
        trả removed

    merge_duplicates(orders):
        nếu n < 2: trả 0
        write = 1                               # orders[0] luôn giữ
        với read = 1 .. n - 1:
            nếu mã orders[read] khác mã orders[write - 1]:   # so với đơn GIỮ LẠI gần nhất
                orders[write] = orders[read]; write += 1
        del orders[write:]; trả n - write

    reverse_in_place(orders):
        left = 0; right = n - 1
        khi left < right: đổi chỗ orders[left], orders[right]; left += 1; right -= 1

    * Hàm nghiệp vụ trong don_thuoc.py chỉ nhận tham số, trả giá trị hoặc báo ValueError; mọi input()/print() nằm trong main.py.
    * Ý tưởng chung là hai chỉ số đọc/ghi: chỉ số đọc đi hết list một lần, chỉ số ghi chỉ tiến khi gặp phần tử được giữ. Vì write <= read luôn đúng nên ghi vào orders[write] không bao giờ đè lên phần tử chưa đọc.
--------------------------------------------------------------
3. Chạy tay compact trên 9 đơn mẫu.
=>
    * Ký hiệu: 1001M = PC1001 "MOI", 1002H = PC1002 "HUY". r = chỉ số đọc, w = chỉ số ghi (giá trị TRƯỚC bước đó).
    | r | w | Đơn đọc | Việc làm | Danh sách mã sau bước | Số lần gán (cộng dồn) |
    |---|---|---|---|---|---|
    | 0 | 0 | 1001M | r == w, giữ tại chỗ, w = 1 | 1001M 1002H 1003M 1003M 1004H 1005M 1005M 1005M 1006M | 0 |
    | 1 | 1 | 1002H | HUY, bỏ qua | 1001M 1002H 1003M 1003M 1004H 1005M 1005M 1005M 1006M | 0 |
    | 2 | 1 | 1003M | đổi [1] <-> [2], w = 2 | 1001M 1003M 1002H 1003M 1004H 1005M 1005M 1005M 1006M | 2 |
    | 3 | 2 | 1003M | đổi [2] <-> [3], w = 3 | 1001M 1003M 1003M 1002H 1004H 1005M 1005M 1005M 1006M | 4 |
    | 4 | 3 | 1004H | HUY, bỏ qua | 1001M 1003M 1003M 1002H 1004H 1005M 1005M 1005M 1006M | 4 |
    | 5 | 3 | 1005M | đổi [3] <-> [5], w = 4 | 1001M 1003M 1003M 1005M 1004H 1002H 1005M 1005M 1006M | 6 |
    | 6 | 4 | 1005M | đổi [4] <-> [6], w = 5 | 1001M 1003M 1003M 1005M 1005M 1002H 1004H 1005M 1006M | 8 |
    | 7 | 5 | 1005M | đổi [5] <-> [7], w = 6 | 1001M 1003M 1003M 1005M 1005M 1005M 1004H 1002H 1006M | 10 |
    | 8 | 6 | 1006M | đổi [6] <-> [8], w = 7 | 1001M 1003M 1003M 1005M 1005M 1005M 1006M 1002H 1004H | 12 |
    * Kết quả compact(mẫu) = (7, 12): 7 đơn MOI ở đầu đúng thứ tự nhận (Bẫy 1), 2 đơn HUY ở cuối (thứ tự 1002, 1004 tùy lần đổi, đề cho phép).
    * Mỗi lần đổi chỗ là 2 lần gán (orders[w] và orders[r]); bước r == w không gán gì. Tối đa 2n lần gán, không phải O(n²).
    * drop_cancelled lấy kept = 7 rồi del orders[7:] -> bỏ 2 đơn, còn 7 đơn.
--------------------------------------------------------------
4. So sánh bỏ đơn hủy bằng remove trong vòng lặp và bằng cách dồn tại chỗ.
=>
    * Cách cũ:
```python
i = 0
while i < len(orders):
    if orders[i][1] == "HUY":
        orders.remove(orders[i])   # xóa ở giữa: mọi phần tử phía sau dịch lên 1 ô
    else:
        i += 1
```
    * Mỗi lần xóa ở vị trí i trong list dài m, Python phải dịch m - i - 1 phần tử phía sau lên một ô (remove còn phải tìm từ đầu list, thêm O(i) phép so sánh).
    * Trên 9 đơn mẫu: xóa PC1002 (vị trí 1, dài 9) dịch 7; xóa PC1004 (lúc đó vị trí 3, dài 8) dịch 4 -> tổng 11 phần tử bị dịch. Dồn tại chỗ: 0 phần tử bị dịch, 12 lần gán, cắt đuôi 2 phần tử.
    * Trường hợp xấu (Bẫy 4): n = 200.000 đơn, HUY xen kẽ (100.000 đơn hủy). Lần xóa thứ k (k = 0..99.999) dịch 199.998 - 2k phần tử -> tổng = Σ(199.998 - 2k) = 9.999.900.000 ≈ 10^10 lần dịch.
    | Cách | Số phần tử bị dịch (n đơn, h đơn hủy) | Big-O |
    |---|---|---|
    | remove trong vòng lặp | Σ (số phần tử sau mỗi đơn hủy), xấu nhất ≈ h·n; n = 200.000, h = 100.000 -> ≈ 10^10 | O(n·h) = O(n²) thời gian, O(1) bộ nhớ phụ |
    | Dồn tại chỗ (compact + del orders[k:]) | 0 phần tử bị dịch; ≤ 2n lần gán (đo được 199.998 với n = 200.000) + cắt h phần tử ở đuôi | O(n) thời gian, O(1) bộ nhớ phụ |
    * Đo thật trên máy em (Python 3.14.7, Windows 11), dữ liệu HUY xen kẽ như kiem_tra.py:
    | n | remove trong vòng lặp | Dồn tại chỗ |
    |---|---|---|
    | 20.000 | 0,52 s (99.990.000 lần dịch) | 1,1 ms |
    | 50.000 | 3,22 s (624.975.000 lần dịch) | 2,7 ms |
    | 100.000 | 14,13 s (2.499.950.000 lần dịch) | 5,7 ms |
    | 200.000 | không đo (n tăng 2 lần thì thời gian tăng ~4 lần -> ước ~1 phút) | 11,8 ms |
        + Thời gian của remove tăng ~4 lần khi n tăng 2 lần (bậc hai); dồn tại chỗ tăng ~2 lần (tuyến tính). Đúng như hiện tượng "ngày khuyến mãi thì treo" của đề.
    * Vì sao del orders[k:] ở cuối chỉ chạy một lần là chấp nhận được?
        + Phần bị xóa là ĐUÔI list: không còn phần tử nào phía sau để dịch, Python chỉ giảm độ dài và trả h phần tử -> O(n - k) = O(h).
        + Nó chạy MỘT lần sau vòng lặp, nên tổng chi phí là O(n) (vòng dồn) + O(h) (cắt đuôi) = O(n). Cái làm chậm cách cũ là xóa Ở GIỮA và LẶP LẠI h lần, mỗi lần O(n); còn ở đây xóa ở cuối và chỉ một lần.
        + Cùng ý với bài LeetCode 27 Remove Element (ex_02.py): dồn phần tử giữ lại lên đầu, trả về k; ở đây thêm bước cắt đuôi để list có đúng độ dài k.
--------------------------------------------------------------
5. Bộ dữ liệu thử: kết quả mong đợi (tính tay trước) và kết quả chạy thật.
=>
    | # | Bẫy | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
    |---|---|---|---|---|
    | 1 | Thường | compact(mẫu) | (7, 12), 7 MOI đầu đúng thứ tự | (7, 12) |
    | 2 | Bẫy 1 | drop_cancelled(mẫu) | 2; còn 1001, 1003, 1003, 1005, 1005, 1005, 1006 | giống mong đợi |
    | 3 | Thường | merge_duplicates(mẫu) | 3; còn 1001 .. 1006 | giống mong đợi |
    | 4 | Bẫy 2 | merge_duplicates([A, B, A]) | 0; giữ A, B, A | 0; A, B, A |
    | 5 | Bẫy 3 | drop_cancelled([]) / merge_duplicates([]) / reverse_in_place([]) | 0 / 0 / [] không lỗi | 0 / 0 / [] |
    | 6 | Bẫy 3 | reverse_in_place([A]) | [A] | [A] |
    | 7 | Thường | reverse_in_place(mẫu) | 1006 đứng đầu, 1001 đứng cuối | giống mong đợi |
    | 8 | Bẫy 4 | 200.000 đơn, 100.000 HUY | bỏ 100.000, còn 100.000, < 2 giây | 100.000 / 100.000, ~12 ms |
    | 9 | Bẫy 4 | merge 30.000 đơn, mỗi mã lặp 3 lần liền | bỏ 20.000 | 20.000 |
    | 10 | Thường | add_order(mẫu, " pc1007", "75000") | ["PC1007", "MOI", 75000] | giống mong đợi |
    | 11 | Bẫy 5 | add_order(mẫu, "PC12", "1000") | "Mã đơn phải có dạng PC và 4 chữ số" | giống mong đợi |
    | 12 | Bẫy 5 | add_order(mẫu, "PC1008", "0") | "Số tiền phải là số nguyên dương" | giống mong đợi |
    | 13 | Thường | cancel_order(mẫu, "pc1005") | 3 | 3 |
    | 14 | Bẫy 5 | cancel_order(mẫu, "PC1002") (đã HUY) | "Không có đơn PC1002 đang chờ" | giống mong đợi |
    | 15 | Bẫy 5 | menu phụ "9" / menu chính "x" | "Lựa chọn không hợp lệ." / "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." | giống mong đợi |
--------------------------------------------------------------
6. Độ phức tạp (n = số đơn, h = số đơn bị bỏ).
=>
    | Hàm | Thời gian | Bộ nhớ phụ |
    |---|---|---|
    | `compact` | O(n), ≤ 2n lần gán | O(1) |
    | `drop_cancelled` | O(n) + O(h) cắt đuôi = O(n) | O(1) |
    | `merge_duplicates` | O(n), ≤ n lần gán | O(1) |
    | `reverse_in_place` | O(n), n/2 lần đổi chỗ | O(1) |
    | `add_order` | O(1) (append ở cuối) | O(1) |
    | `cancel_order` | O(n) | O(1) |
--------------------------------------------------------------
7. Kết quả chạy.
=>
    * `python kiem_tra.py`:
```
ĐẠT      | dồn đơn hủy về cuối, giữ thứ tự đơn còn hiệu lực
ĐẠT      | bỏ đơn hủy tại chỗ
ĐẠT      | gộp đơn trùng liền nhau
ĐẠT      | đảo ngược bằng hai chỉ số
ĐẠT      | nhận, hủy đơn và dữ liệu sai
ĐẠT      | 200.000 đơn
ĐẠT      | chạy thử main.py với các thao tác mẫu
Kết quả: 7/7 mục đạt
```
