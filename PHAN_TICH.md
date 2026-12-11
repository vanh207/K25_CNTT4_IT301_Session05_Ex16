# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| rotate_v1(drivers, k) | drivers: list; k: số nguyên | List mới đã xoay sang trái k, không sửa list gốc | Rỗng: []; k=0 hoặc k bội của n: bản sao không đổi; k<0: sang phải |
| rotate_v2(drivers, k) | drivers: list; k: số nguyên | Cùng kết quả như rotate_v1, list mới | Rỗng: []; k=0 hoặc k bội của n: bản sao không đổi; k<0: sang phải |
| next_round_message(drivers, k) | drivers: list tên tài xế; k: số nguyên | Một dòng mô tả tài xế ưu tiên và tối đa hai người tiếp theo | Rỗng: "Chưa có tài xế nào trong hàng."; một người: cột tiếp theo để trống |

## 2. Giải pháp 1
Ý tưởng: Sao danh sách gốc để không làm thay đổi dữ liệu. Chuẩn hóa k bằng phép chia dư rồi thực hiện đúng mô tả, mỗi lượt dùng pop(0) lấy đầu và append đưa xuống cuối. Giải pháp dễ hiểu nhưng pop(0) dịch phần tử còn lại sang trái.

Minh họa trên ví dụ ở mục 1: An,Bình,Chi,Dũng,Em → bỏ An, thêm cuối → Bình,Chi,Dũng,Em,An → bỏ Bình, thêm cuối → Chi,Dũng,Em,An,Bình.

Mã giả:

neu n=0 tra ve []
ketqua = ban_sao(drivers)
buoc = k mod n
lap buoc lan:
    phan_tu = ketqua.pop(0)
    ketqua.append(phan_tu)
tra ve ketqua


## 3. Giải pháp 2
Ý tưởng: Chuẩn hóa k, sau đó dùng hai lát cắt: phần tử từ vị trí k tới cuối đứng trước các phần tử từ đầu tới k-1. Cách này tạo trực tiếp thứ tự mới bằng hai phép sao chép và không dịch từng lần.

Minh họa trên ví dụ ở mục 1: với k=2, phần lát thứ nhất là Chi,Dũng,Em, phần lát thứ hai là An,Bình; ghép lại thành Chi,Dũng,Em,An,Bình.

Mã giả:

neu n=0 tra ve []
buoc = k mod n
neu buoc=0 tra ve ban_sao(drivers)
tra ve drivers[buoc:n] + drivers[0:buoc]


## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 10.000 | 0.1981181 | 0.0000804 | pop(0) 9.999 lần, khoảng 49.985.000 tham chiếu dịch | khoảng 10.000 tham chiếu sao |
| 20.000 | 0.8252715 | 0.0002010 | pop(0) 19.999 lần, khoảng 199.970.000 tham chiếu dịch | khoảng 20.000 tham chiếu sao |
| 40.000 | 3.1898141 | 0.0003266 | pop(0) 39.999 lần, khoảng 799.940.000 tham chiếu dịch | khoảng 40.000 tham chiếu sao |

Phiên bản Python và máy đo: Python 3.13.14, Windows 11, máy 64-bit.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n*k), tổng quát O(n²) khi k~n | O(n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Kết quả đo | Tăng mạnh: 0.198s, 0.825s, 3.190s | Nhẹ: 0.0000804s, 0.0002010s, 0.0003266s |
| Dễ đọc, dễ bảo trì | Rất sát mô tả thủ công, dễ hiểu | Ngắn gọn, nhưng cần hiểu lát cắt |
| Phù hợp với bối cảnh | Chỉ phù hợp dữ liệu nhỏ | Rất phù hợp, kể cả 100.000 tài xế |

Giải pháp được chọn và lý do: chọn giải pháp 2 cho next_round_message. Hai lát cắt có thời gian tuyến tính, trong khi pop(0) có chi phí dịch mảng từng lượt và không đáp ứng tốt dữ liệu lớn.

## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Ban đầu | [An, Bình, Chi, Dũng, Em] | [An, Bình, Chi, Dũng, Em] |
| Sau 1 | [Bình, Chi, Dũng, Em, An] | [Bình, Chi, Dũng, Em, An] |
| Sau 2, k=7 chuẩn hóa còn 2 | [Chi, Dũng, Em, An, Bình] | [Chi, Dũng, Em, An, Bình] |

Số tham chiếu phải dịch: giải pháp 1 trong hai lượt dịch 4 tham chiếu cho mỗi pop(0), tổng 8; giải pháp 2 chép 5 tham chiếu qua hai lát cắt.
