# Ly cà phê của bạn ở lại trong người bao lâu?

**Project 2 — How does a computer learn? Gradient descent · MATH101 Team 8**

## Câu chuyện

Sinh viên hay uống cà phê buổi chiều để học, rồi tối trằn trọc không ngủ được. Nhóm muốn trả lời hai câu hỏi:

1. Một ly cà phê **to hơn** chứa **nhiều hơn bao nhiêu** caffeine?
2. Caffeine **ở lại trong cơ thể bao lâu**, và **muộn nhất mấy giờ** thì nên ngừng uống để tối còn ngủ được?

Cả hai câu hỏi đều được trả lời bằng cách để máy tính **"học" một tham số $a$ từ dữ liệu** bằng gradient descent.

```
dữ liệu cỡ ly  ──GD──► a₁ (mg/ml)  ──► lượng caffeine của ly bạn uống = D
dữ liệu trong máu ──GD──► a₂ (1/giờ) ──► half-life = ln2 / |a₂|
                                         │
                       D·e^(a₂·t) < ngưỡng ?  ──►  "uống trước mấy giờ thì tối ngủ được"
```

---

## 1. Mô hình tuyến tính: caffeine tỉ lệ với thể tích ly

**Mô hình:** $C(x) = a x$

- $x$: thể tích đồ uống (ml).
- $C(x)$: lượng caffeine (mg).
- $a$: nồng độ caffeine của đồ uống (mg/ml).

**Vì sao đi qua gốc tọa độ:** ly 0 ml thì chứa 0 mg caffeine. Với cùng một loại đồ uống pha theo cùng công thức, gấp đôi thể tích thì gấp đôi lượng caffeine.

**Loss và đạo hàm:**
$$L(a) = \frac{1}{m}\sum_{i=1}^{m}(a x_i - y_i)^2, \qquad L'(a) = \frac{2}{m}\sum_{i=1}^{m} x_i(a x_i - y_i).$$

$L$ là một parabol $c(a-a_*)^2 + d$ với $c = \frac1m\sum x_i^2$ và $a_* = \dfrac{\sum x_i y_i}{\sum x_i^2}$. Vì vậy:
- Mô hình này **giải trực tiếp được**. Gradient descent dùng để **kiểm chứng** kết quả đó.
- Từ mục 1.2 của phần toán, **dự đoán trước ngưỡng learning rate** $\eta < 1/c$, rồi chạy code để xác nhận các vùng hội tụ, dao động và phân kỳ.

**Giả thiết:** cùng loại đồ uống (cà phê pha máy) và cùng công thức pha; hàm lượng công bố là đúng.

**Hạn chế:** hàm lượng caffeine thực tế dao động theo hạt cà phê, độ rang và cách pha. Các ly cỡ lớn đôi khi thêm shot espresso nên không hoàn toàn tỉ lệ. Các chuỗi cà phê Việt Nam thường không công bố hàm lượng caffeine.

---

## 2. Mô hình mũ: caffeine bị đào thải khỏi cơ thể

**Mô hình:** $y(t) = A e^{a t}$, với $a < 0$

- $t$: thời gian kể từ lúc nồng độ trong máu đạt đỉnh (giờ).
- $y(t)$: nồng độ trong máu (mg/L).
- $A$: nồng độ tại đỉnh, **lấy trực tiếp từ dữ liệu** và cố định.
- $a$: tốc độ đào thải (1/giờ).

**Vì sao là hàm mũ:** gan đào thải caffeine theo **tỉ lệ** với lượng đang có (động học bậc 1). Còn càng nhiều thì đào thải càng nhanh, tức là $y' = a y$, nghiệm là $y = Ae^{at}$.

**Loss và đạo hàm:**
$$L(a) = \frac{1}{m}\sum_{i=1}^{m}\left(A e^{a t_i} - y_i\right)^2, \qquad L'(a) = \frac{2}{m}\sum_{i=1}^{m}\left(A e^{a t_i} - y_i\right) A\, t_i\, e^{a t_i}.$$

Phương trình $L'(a) = 0$ **không giải được thành công thức**, nên gradient descent là **công cụ cần thiết** để tìm $a$. Loss được tính trên **nồng độ gốc**, không lấy log rồi fit đường thẳng, vì như vậy là tối thiểu một loss khác (theo đúng lưu ý của đề).

**Half-life:**
$$A e^{a t_{1/2}} = \tfrac12 A \;\Longrightarrow\; t_{1/2} = \frac{\ln 2}{|a|}.$$

**Áp dụng vào câu hỏi giờ đi ngủ:** lượng caffeine còn lại trong cơ thể là $D e^{a t}$. Nồng độ và lượng caffeine giảm theo cùng hệ số $a$, nên làm việc với lượng (mg) để khớp đơn vị với mô hình tuyến tính. $D$ là lượng caffeine trong ly, lấy từ mô hình tuyến tính. Caffeine gần như được hấp thụ hoàn toàn qua đường uống. Với một ngưỡng $N$ (mg) do nhóm đặt ra:
$$D e^{a t} < N \;\Longleftrightarrow\; t > \frac{\ln(N/D)}{a}.$$

**Giả thiết:**
- Chỉ xét pha đào thải, từ lúc nồng độ đạt đỉnh trở đi.
- Tốc độ đào thải không đổi theo thời gian.
- Chỉ uống một ly (không cộng dồn nhiều ly).

**Hạn chế:**
- **Pha hấp thụ:** 30–60 phút đầu nồng độ tăng, không theo hàm mũ giảm. Phần này bị loại khỏi dữ liệu fit.
- **Hai pha giảm:** ngay sau đỉnh, nồng độ có thể tụt nhanh hơn vì thuốc đang lan từ máu sang mô. Nhóm sẽ vẽ phần dư để kiểm tra và so sánh với kết quả fit chỉ trên pha cuối.
- **Khác biệt giữa các cá nhân:** half-life caffeine thường được trích khoảng 3–7 giờ. Nó ngắn hơn ở người hút thuốc và dài hơn ở phụ nữ mang thai hoặc người dùng thuốc tránh thai.
- **Không có ngưỡng "ngủ được" chuẩn:** ngưỡng $N$ là giả thiết của nhóm. Nhóm sẽ khảo sát xem kết quả thay đổi thế nào khi $N$ và half-life thay đổi.

---

## 3. Dữ liệu

| Mô hình | Nguồn | Ghi chú |
|---|---|---|
| Tuyến tính | Hàm lượng caffeine theo cỡ ly do các chuỗi cà phê công bố; bổ sung từ cơ sở dữ liệu công khai (vd. USDA FoodData Central) | Cố định một loại đồ uống; ghi rõ nguồn từng điểm dữ liệu |
| Mũ (chính) | Bộ dữ liệu `Theoph` có sẵn trong R: 12 người uống theophylline, đo nồng độ trong máu (mg/L) tại 11 thời điểm trong khoảng 25 giờ | Theophylline cùng họ methylxanthine với caffeine. Dùng để fit bằng gradient descent; kết luận về caffeine dùng half-life từ tài liệu để đối chiếu |
| Mũ (nâng cấp) | Bài báo dược động học caffeine có bảng hoặc đồ thị nồng độ theo thời gian, số hóa bằng WebPlotDigitizer | Làm nếu tìm được nguồn phù hợp |
| Mũ (dự phòng) | Dữ liệu mô phỏng từ half-life caffeine trong tài liệu, có thêm nhiễu | **Ghi rõ là dữ liệu mô phỏng** |

---

## 4. Mục tiêu và kết quả cần có

1. **Cài đặt gradient descent** cho cả hai mô hình (Python: NumPy + Matplotlib).
2. **Thí nghiệm learning rate:** dưới ngưỡng, gần ngưỡng, vượt ngưỡng. Vẽ **loss theo số vòng lặp**.
3. **Thí nghiệm điểm xuất phát $a_0$:** đặc biệt với mô hình mũ, khi $a_0$ xa nghiệm thì gradient có thể rất lớn do có $e^{at}$.
4. **Đường fit chồng lên dữ liệu** cho cả hai mô hình.
5. **Diễn giải:** $a_1$ (mg/ml), $a_2$ (1/giờ), half-life, và giờ uống cà phê muộn nhất theo từng kịch bản ngưỡng.
6. **So sánh hai mô hình:** mô hình nào giải trực tiếp được, mô hình nào nhạy hơn với $\eta$ và $a_0$, và vì sao.
7. **Demo tương tác** (QR code trên poster): chọn cỡ ly và giờ uống để xem đường caffeine còn lại và giờ đi ngủ phù hợp; kèm một bảng điều khiển $\eta$, $a_0$ để xem gradient descent chạy từng bước.

## 5. Mở rộng (nếu còn thời gian)

- **Uống hai ly trong ngày:** lượng caffeine còn lại là tổng của hai đường cong mũ lệch thời gian.
- **So sánh giữa các cá nhân:** fit $a$ cho cả 12 người trong `Theoph` để thấy half-life khác nhau đến đâu.
