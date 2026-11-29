# Project 2 — How does a computer learn? Gradient descent

**Kế hoạch thực hiện — MATH101 Team 8**
Nguồn yêu cầu: [Math_101_Project_Guidelines.pdf](Math_101_Project_Guidelines.pdf) (trang 3–4)

> **Guiding question:** Đạo hàm giúp cải thiện một dự đoán như thế nào, và khi nào quá trình đó thất bại?

---

## 0. Tổng quan sản phẩm cần nộp

| Sản phẩm | Ghi chú |
|---|---|
| **Báo cáo viết ngắn** (short written report) | Trình bày đủ Component 1 + Component 2, có trích dẫn nguồn |
| **Poster** | Trình bày trực quan; thuyết trình nhóm |
| **Code / spreadsheet** | Cài đặt gradient descent; phải *giải thích được toán bên dưới* |
| **Demo (khuyến khích)** | Project 2 không bắt buộc demo, nhưng một demo tương tác (QR code trên poster) sẽ tăng điểm trình bày |
| **Danh mục nguồn** | Trích dẫn dữ liệu, kiến thức toán, hình ảnh, code tham khảo |

Yêu cầu chung cần nhớ:
- Phải có **phân tích / lựa chọn mô hình của riêng nhóm**, không chỉ lặp lại ví dụ trên lớp.
- Dữ liệu: tự đo, dữ liệu công bố, hoặc dữ liệu mô phỏng **được ghi rõ là mô phỏng**.
- Rubric chấm điểm và yêu cầu nộp chi tiết sẽ được giảng viên gửi riêng → **theo dõi và cập nhật plan khi có**.

---

## 1. Component 1 — Mô hình toán & phân tích

### 1.1 Ý tưởng hình học
**Cần làm:**
- Giải thích dấu của $L'(a)$: nếu $L'(a) > 0$ thì hàm đang tăng → đi xuống dốc là sang **trái**; nếu $L'(a) < 0$ → sang **phải**. Do đó bước $-\eta L'(a)$ luôn có hướng xuống dốc.
- Giải thích công thức cập nhật $a_{n+1} = a_n - \eta L'(a_n)$, $\eta > 0$: hướng do dấu đạo hàm quyết định, độ lớn bước tỉ lệ với $|L'(a_n)|$ (dốc càng đứng bước càng dài, gần đáy bước tự nhỏ lại).
- Giải thích vì sao **bước quá lớn có thể làm loss tăng** dù hướng ban đầu đúng: đạo hàm chỉ là thông tin *cục bộ* (xấp xỉ tuyến tính $L(a+h) \approx L(a) + L'(a)h$ chỉ đúng khi $h$ nhỏ) → bước lớn "nhảy qua" đáy sang sườn bên kia, cao hơn điểm xuất phát.
- **Hình minh họa:** parabol + tiếp tuyến + 1 bước nhỏ (loss giảm) và 1 bước lớn (loss tăng).

### 1.2 Khảo sát learning rate với $L(a) = c(a-a_*)^2 + d$
**Cần làm (đã phác thảo lời giải):**
- $L'(a) = 2c(a - a_*)$. Đặt sai số $e_n = a_n - a_*$:
  $$e_{n+1} = e_n - \eta \cdot 2c\, e_n = (1 - 2c\eta)\, e_n \;\Rightarrow\; e_n = (1-2c\eta)^n e_0.$$
- Phân loại theo $r = 1 - 2c\eta$:

| Khoảng $\eta$ | $r$ | Hành vi |
|---|---|---|
| $0 < \eta < \frac{1}{2c}$ | $0 < r < 1$ | Hội tụ **đơn điệu** (từ một phía) |
| $\eta = \frac{1}{2c}$ | $r = 0$ | Tới $a_*$ **sau đúng 1 bước** |
| $\frac{1}{2c} < \eta < \frac{1}{c}$ | $-1 < r < 0$ | Hội tụ nhưng **dao động** qua lại quanh $a_*$ |
| $\eta = \frac{1}{c}$ | $r = -1$ | Dao động mãi giữa $a_* \pm e_0$ |
| $\eta > \frac{1}{c}$ | $r < -1$ | **Phân kỳ** (dao động, biên độ tăng) |

- Tính thêm: loss $L(a_n) - d = c\,e_n^2 = c\,r^{2n} e_0^2$ → loss giảm theo cấp số nhân với tỉ số $r^2$.
- **Đồ thị cần vẽ:** (a) "cobweb"/đường zig-zag các điểm $a_n$ trên parabol cho 4–5 giá trị $\eta$; (b) $|e_n|$ theo $n$ (thang log) để thấy tốc độ hội tụ.
- Chọn cụ thể ví dụ số, vd. $c = 2, a_* = 3, d = 1$ → ngưỡng $\eta = 0.25$ và $\eta = 0.5$.

### 1.3 So sánh với giải trực tiếp $L'(a) = 0$
**Cần làm:**
- Với hàm bậc hai: giải trực tiếp ra ngay $a_*$ → gradient descent "thừa".
- Khi $L'(a) = 0$ khó/không giải được dạng đóng (vd. loss của mô hình mũ ở Component 2, hoặc mô hình nhiều tham số): lặp chỉ cần **tính được $L'$ tại một điểm**, không cần giải phương trình.
- Nêu thêm: chi phí mỗi bước rẻ, mở rộng được cho hàng triệu tham số (machine learning thực tế); nhược điểm: phải chọn $\eta$, số bước, điều kiện dừng, có thể kẹt local min.
- (Tùy chọn) nhắc tới Newton's method như một phương pháp lặp khác để so sánh.

### 1.4 Hạn chế: nhiều cực tiểu địa phương
**Cần làm:**
- Xây dựng hàm có 2 cực tiểu địa phương **cao thấp khác nhau**, vd. $L(a) = a^4 - 4a^2 + a$ (hoặc tự thiết kế). Tính $L'$, tìm các điểm tới hạn (có thể giải số), xác định min nào là global.
- Thí nghiệm: chạy GD từ nhiều điểm xuất phát $a_0$ → vẽ "điểm xuất phát → cực tiểu đạt được" (basin of attraction).
- Giải thích vì sao thuật toán **đứng yên** tại cực tiểu khả vi: $L'(a_*) = 0 \Rightarrow a_{n+1} = a_n - \eta\cdot 0 = a_n$ (điểm bất động); và gần đó mọi bước đều hướng về $a_*$.
- Chọn **một** trong hai hướng (có trích dẫn nguồn):
  - **Thoát local min:** random restarts / multi-start, momentum, simulated annealing, nhiễu trong stochastic gradient descent (có thể cài đặt thử random restart — đơn giản nhất).
  - **Khi nào local min là đủ:** khi chênh lệch loss nhỏ hơn sai số đo/độ chính xác cần thiết; trong deep learning nhiều local min có loss gần như nhau.
- Nguồn gợi ý: Goodfellow, Bengio, Courville — *Deep Learning* (2016), Ch. 4 & 8; Ruder (2016) *An overview of gradient descent optimization algorithms* (arXiv:1609.04747).

---

## 2. Component 2 — Ứng dụng: fit 2 mô hình một tham số

Phải fit **cả hai** mô hình: $f_a(x) = ax$ và $f_a(x) = Ae^{ax}$ (A cố định, A > 0).

### 2.1 Ứng dụng & dữ liệu — ĐÃ CHỐT: "Ly cà phê của bạn ở lại trong người bao lâu?"
Chi tiết đầy đủ: [Project2_Caffeine_Proposal.md](Project2_Caffeine_Proposal.md)

| Mô hình | Ứng dụng | Dữ liệu | Phương án dự phòng |
|---|---|---|---|
| Tuyến tính $C = ax$ | Lượng caffeine (mg) theo thể tích ly (ml). Qua gốc vì 0 ml ⇒ 0 mg. $a$ = nồng độ caffeine (mg/ml). | Hàm lượng caffeine theo cỡ ly do các chuỗi cà phê công bố + cơ sở dữ liệu công khai (USDA FoodData Central) | Gộp nhiều loại cà phê pha máy để có đủ điểm |
| Mũ $y = Ae^{at}$ | Nồng độ thuốc trong máu giảm dần (pha đào thải). $A$ = nồng độ tại đỉnh, $a<0$, tính **half-life**. Áp dụng: uống cà phê muộn nhất lúc mấy giờ. | Bộ `Theoph` trong R (theophylline, cùng họ với caffeine); nâng cấp: số hóa dữ liệu caffeine từ bài báo | Dữ liệu mô phỏng từ half-life caffeine trong tài liệu, **ghi rõ nhãn** |

Liên kết hai mô hình: lượng caffeine $D$ từ mô hình tuyến tính là điểm xuất phát của đường đào thải $De^{at}$ (làm việc theo **lượng mg**, không theo nồng độ, để khớp đơn vị).

### 2.2 Xây dựng loss và đạo hàm
- **Tuyến tính:**
  $L(a) = \frac{1}{m}\sum (a x_i - y_i)^2$, $\;L'(a) = \frac{2}{m}\sum x_i(a x_i - y_i)$.
  → $L$ là **parabol** dạng $c(a-a_*)^2 + d$ với $c = \frac{1}{m}\sum x_i^2$, $a_* = \frac{\sum x_i y_i}{\sum x_i^2}$ → **nối trực tiếp với 1.2**: ngưỡng hội tụ $\eta < 1/c = m/\sum x_i^2$ (dự đoán trước rồi kiểm chứng bằng code!).
- **Mũ:**
  $L(a) = \frac{1}{m}\sum (A e^{a x_i} - y_i)^2$, $\;L'(a) = \frac{2}{m}\sum (A e^{a x_i} - y_i)\, A x_i e^{a x_i}$.
  → $L'(a) = 0$ **không giải được dạng đóng** → nối với 1.3.
- **Cách chọn A:** chỉ fit từ lúc nồng độ đạt đỉnh, dời gốc thời gian về thời điểm đỉnh, $A$ = nồng độ đo tại đỉnh; bàn về ảnh hưởng nếu điểm đỉnh có sai số.
- Lưu ý đề: dùng sai số bình phương trên **y gốc**, KHÔNG lấy log rồi fit tuyến tính (đó là loss khác). Có thể dùng log-fit chỉ để *so sánh* hoặc chọn $a_0$.

### 2.3 Cài đặt gradient descent
- Công cụ: **Python (Jupyter notebook: numpy + matplotlib)** là chính; có thể làm thêm bản Google Sheets để minh họa từng bước trên poster.
- Thí nghiệm bắt buộc:
  - Nhiều **learning rate** (dưới ngưỡng, gần ngưỡng, vượt ngưỡng) và nhiều **giá trị khởi đầu** $a_0$.
  - Biểu đồ **loss vs iteration** cho mỗi cấu hình.
  - Biểu đồ **đường fit vs dữ liệu**.
  - Điều kiện dừng: $|L'(a_n)| < \varepsilon$ hoặc số vòng tối đa.
- Kiểm tra: mô hình tuyến tính so với nghiệm đóng $a_*$; mô hình mũ so với kết quả GD từ các $a_0$ khác nhau (và có thể đối chiếu `scipy.optimize` chỉ để kiểm tra).
- Quan sát mô hình mũ: $L'$ có thể rất lớn khi $a$ xa nghiệm (do $e^{ax}$) → nhạy với $\eta$ và $a_0$, dễ tràn số → ghi lại và giải thích.

### 2.4 Diễn giải kết quả
- **Đơn vị & ý nghĩa của $a$:** tuyến tính: mg/ml (nồng độ caffeine của đồ uống); mũ: 1/giờ (tốc độ đào thải).
- **Half-life:** từ $Ae^{a t_{1/2}} = \tfrac12 A$ ⇒ $t_{1/2} = \frac{\ln 2}{|a|}$. Tính số cụ thể, đối chiếu với half-life caffeine trong tài liệu (thường trích khoảng 3–7 giờ).
- **Giờ uống muộn nhất:** $De^{at} < N \iff t > \ln(N/D)/a$, với ngưỡng $N$ do nhóm đặt; khảo sát độ nhạy theo $N$ và half-life.

### 2.5 So sánh hai mô hình (phần thảo luận)
- Mô hình nào tìm được tham số tốt nhất **trực tiếp** (tuyến tính: có; mũ: không).
- **Độ nhạy** với $\eta$ và $a_0$: tuyến tính có ngưỡng rõ ràng $1/c$; mũ thì độ cong thay đổi theo $a$ → không có một ngưỡng cố định.
- Hạn chế: hàm lượng caffeine dao động theo cách pha; pha hấp thụ và pha phân bố không theo một hàm mũ đơn; dữ liệu `Theoph` là chất cùng họ chứ không phải caffeine; half-life khác nhau giữa các cá nhân; ngưỡng "ngủ được" là giả thiết.
- Ghi chú: ứng dụng không bắt buộc thể hiện hiện tượng local minimum.

---

## 3. Demo & poster

- **Demo tương tác (đề xuất):** trang web nhỏ (HTML/JS) hoặc notebook có slider $\eta$, $a_0$ → xem các bước đi trên đồ thị loss và loss theo iteration. Đặt **QR code** trên poster hoặc mang laptop.
- **Bố cục poster gợi ý:**
  1. Câu hỏi + hình "đứng trên đồ thị loss"
  2. Công thức cập nhật & ý nghĩa hình học
  3. Bảng phân loại $\eta$ (1.2) + hình zig-zag
  4. Hàm hai cực tiểu + basin of attraction
  5. Ứng dụng tuyến tính: dữ liệu, fit, loss curve
  6. Ứng dụng mũ: dữ liệu, fit, half-life
  7. So sánh, hạn chế, kết luận + QR + nguồn

---

## 4. Phân công đề xuất (4–5 người)

> Bản chi tiết từng việc, hạn và phụ thuộc: [Project2_Task_Assignment.md](Project2_Task_Assignment.md)

| Vai trò | Nhiệm vụ chính |
|---|---|
| **TV1 — Toán lý thuyết** | 1.1, 1.2 (chứng minh, bảng phân loại), viết phần lý thuyết báo cáo |
| **TV2 — Toán + nghiên cứu** | 1.3, 1.4 (hàm 2 cực tiểu, nghiên cứu cách thoát local min, nguồn trích dẫn) |
| **TV3 — Dữ liệu** | Thu thập hàm lượng caffeine theo cỡ ly, xử lý bộ `Theoph`, tìm nguồn dữ liệu caffeine thật, ghi giả thiết & trích dẫn; 2.1, 2.4 |
| **TV4 — Code** | Notebook GD, tất cả đồ thị, thí nghiệm $\eta$/$a_0$; 2.2–2.3 |
| **TV5 — Trình bày** | Demo tương tác + QR, thiết kế poster, ghép & biên tập báo cáo, 2.5 |

Mọi người cùng review chéo phần toán (mỗi công thức có ít nhất 1 người khác kiểm tra).

---

## 5. Timeline đề xuất (điều chỉnh theo deadline thật)

| Tuần | Mốc |
|---|---|
| **1** | Chốt ứng dụng & cách đo; phân công; dựng repo/notebook; bắt đầu đo dữ liệu |
| **2** | Hoàn thành 1.1–1.3 (lời giải viết tay → LaTeX/Markdown); code GD cho hàm bậc hai + đồ thị 1.2 |
| **3** | 1.4 (hàm 2 cực tiểu, nghiên cứu); fit 2 mô hình trên dữ liệu thật; các thí nghiệm $\eta$, $a_0$ |
| **4** | Diễn giải, so sánh; viết bản nháp báo cáo; làm demo |
| **5** | Thiết kế poster, review chéo, sửa báo cáo; tập thuyết trình; in poster + kiểm tra QR |

---

## 6. Cấu trúc thư mục dự kiến

```
MATH101-TEAM8/
├── docs/
│   ├── Math_101_Project_Guidelines.pdf
│   └── Project2_Plan.md          ← file này
├── data/                          # dữ liệu đo (csv) + mô tả cách đo
├── notebooks/                     # gradient_descent.ipynb
├── src/                           # hàm GD dùng chung (nếu cần)
├── figures/                       # hình xuất cho báo cáo & poster
├── demo/                          # demo tương tác (HTML/JS)
├── report/                        # báo cáo (LaTeX hoặc docx)
└── poster/
```

---

## 7. Checklist đối chiếu yêu cầu đề

**Component 1**
- [ ] Dấu $L'(a)$ ↔ hướng xuống dốc; giải thích $a_{n+1} = a_n - \eta L'(a_n)$
- [ ] Vì sao bước lớn làm loss tăng
- [ ] $e_{n+1} = (1-2c\eta)e_n$; hội tụ / dao động / phân kỳ; minh họa đồ thị
- [ ] So sánh GD với giải $L'(a)=0$; khi nào lặp hữu ích
- [ ] Hàm 2 cực tiểu khác độ cao; ảnh hưởng điểm xuất phát
- [ ] Giải thích vì sao GD đứng yên ở cực tiểu khả vi
- [ ] Nghiên cứu cách thoát local min **hoặc** khi nào local min là đủ — có trích dẫn

**Component 2**
- [ ] Mô tả ứng dụng, dữ liệu, giả thiết, lý do chọn mô hình; giải thích đường thẳng qua gốc
- [ ] Giải thích cách chọn $A$
- [ ] Loss MSE và $L'(a)$ cho cả hai mô hình
- [ ] Cài đặt GD; so sánh learning rate & giá trị khởi đầu
- [ ] Đồ thị loss vs iteration; đường fit vs dữ liệu
- [ ] Ý nghĩa & đơn vị của $a$; half-life/doubling time
- [ ] So sánh 2 mô hình: độ nhạy, có giải trực tiếp được không
- [ ] Dùng squared error trên $y$ gốc (không fit log)

**Chung**
- [ ] Dữ liệu mô phỏng (nếu có) được ghi nhãn rõ
- [ ] Trích dẫn đủ nguồn (dữ liệu, toán, hình, code)
- [ ] Báo cáo ngắn + poster (+ QR demo)

---

## 8. Câu hỏi cần làm rõ với giảng viên / nhóm
- Deadline báo cáo & ngày trình bày poster?
- Rubric chấm điểm, độ dài báo cáo, khổ poster?
- Báo cáo viết bằng tiếng Anh hay tiếng Việt? Định dạng (LaTeX/Word)?
- Nhóm chốt dữ liệu tự đo hay dùng dữ liệu công bố?
