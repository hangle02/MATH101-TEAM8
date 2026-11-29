# Phân công công việc — Project 2 (Team 8, 5 người)

Đề tài: *Ly cà phê của bạn ở lại trong người bao lâu?*
Tài liệu liên quan: [Plan tổng](Project2_Plan.md) · [Proposal caffeine](Project2_Caffeine_Proposal.md) · [Guideline](Math_101_Project_Guidelines.pdf)

> Điền tên vào cột **Người phụ trách** ở mục 1, rồi thay "TV1–TV5" trong cả file. Timeline tính theo tuần kể từ lúc bắt đầu; khi có deadline thật thì đổi sang ngày cụ thể.

---

## 1. Vai trò

| Mã | Vai trò | Người phụ trách | Phần đề phụ trách | Review chéo cho |
|---|---|---|---|---|
| **TV1** | Toán lý thuyết | _______ | C1.1, C1.2, C1.3 | TV2 |
| **TV2** | Toán nâng cao & nghiên cứu | _______ | C1.4 + cơ sở dược học của caffeine | TV1 |
| **TV3** | Dữ liệu & diễn giải | _______ | C2.1, C2.4 | TV4 |
| **TV4** | Code & thí nghiệm | _______ | C2.2, C2.3 | TV3 |
| **TV5** | Trình bày & tổng hợp | _______ | C2.5, demo, poster, biên tập báo cáo | Cả nhóm (kiểm tra tính thống nhất) |

**Nguyên tắc chung**
- Mỗi người **viết luôn phần báo cáo** cho phần mình làm (không dồn hết cho TV5). TV5 chỉ ghép và biên tập.
- Mỗi công thức, mỗi đồ thị phải được **ít nhất 1 người khác kiểm tra** trước khi đưa vào báo cáo.
- Ai dùng nguồn nào thì **tự ghi trích dẫn** vào `docs/references.md` ngay lúc dùng.

---

## 2. Việc chi tiết từng người

### TV1 — Toán lý thuyết
| ID | Việc | Sản phẩm | Hạn |
|---|---|---|---|
| T1.1 | Giải thích dấu $L'(a)$ ↔ hướng xuống dốc; ý nghĩa $a_{n+1}=a_n-\eta L'(a_n)$ | Đoạn viết + hình tiếp tuyến | Tuần 2 |
| T1.2 | Chỉ ra bước lớn có thể làm loss tăng (ví dụ số cụ thể trên parabol) | Ví dụ + hình bước nhỏ/bước lớn | Tuần 2 |
| T1.3 | Chứng minh $e_{n+1}=(1-2c\eta)e_n$; bảng phân loại hội tụ / dao động / phân kỳ | Lời giải đầy đủ + bảng | Tuần 2 |
| T1.4 | Thí nghiệm số cho T1.3 (dùng hàm `gd` của TV4): đường zig-zag trên parabol, $\lvert e_n\rvert$ theo $n$ (thang log) | Notebook `notebooks/01_quadratic.ipynb` + hình | Tuần 3 |
| T1.5 | So sánh gradient descent với giải trực tiếp $L'(a)=0$; khi nào lặp có lợi (nối sang mô hình mũ) | Đoạn viết | Tuần 3 |
| T1.6 | Viết phần Component 1 (mục 1.1–1.3) trong báo cáo | Bản nháp | Tuần 4 |

### TV2 — Toán nâng cao & nghiên cứu
| ID | Việc | Sản phẩm | Hạn |
|---|---|---|---|
| T2.1 | Chọn hàm có 2 cực tiểu khác độ cao (vd. $a^4-4a^2+a$); tính $L'$, các điểm tới hạn, xác định global min | Lời giải | Tuần 2 |
| T2.2 | Chạy GD từ nhiều $a_0$; vẽ "điểm xuất phát → cực tiểu đạt được" | Notebook `notebooks/02_local_minima.ipynb` + hình | Tuần 3 |
| T2.3 | Giải thích vì sao GD đứng yên ở cực tiểu khả vi ($L'=0$ ⇒ điểm bất động) | Đoạn viết | Tuần 3 |
| T2.4 | Nghiên cứu cách thoát local min (random restart, momentum, ...) **hoặc** khi nào local min là đủ; có trích dẫn. Nếu kịp: cài thử random restart | Đoạn viết + nguồn | Tuần 3 |
| T2.5 | Cơ sở dược học: vì sao đào thải caffeine theo hàm mũ ($y'=ay$), half-life caffeine trong tài liệu, các yếu tố làm thay đổi half-life | Đoạn viết + nguồn | Tuần 2 |
| T2.6 | Viết phần mục 1.4 + đoạn nền tảng dược học trong báo cáo | Bản nháp | Tuần 4 |

### TV3 — Dữ liệu & diễn giải
| ID | Việc | Sản phẩm | Hạn |
|---|---|---|---|
| T3.1 | Thu thập hàm lượng caffeine theo cỡ ly (các chuỗi công bố + USDA FoodData Central); cố định 1 loại đồ uống | `data/caffeine_by_size.csv` + `data/README.md` (nguồn từng dòng) | Tuần 1 |
| T3.2 | Xuất bộ `Theoph` từ R ra CSV; chọn 1 người làm ví dụ chính; cắt từ đỉnh, dời gốc thời gian, xác định $A$ | `data/theoph.csv`, `data/theoph_subjectX_elim.csv` | Tuần 1 |
| T3.3 | Tìm bài báo có dữ liệu nồng độ caffeine theo thời gian; nếu có thì số hóa bằng WebPlotDigitizer | `data/caffeine_pk.csv` hoặc ghi chú "không tìm được" | Tuần 2 |
| T3.4 | Mô tả ứng dụng, dữ liệu, giả thiết; lý giải đường thẳng qua gốc và cách chọn $A$ | Đoạn viết | Tuần 3 |
| T3.5 | Diễn giải kết quả: ý nghĩa & đơn vị $a_1$, $a_2$; half-life; giờ uống muộn nhất $t>\ln(N/D)/a$ cho vài kịch bản (cỡ ly, ngưỡng $N$, half-life) | Bảng kịch bản + đoạn viết | Tuần 4 |
| T3.6 | (Mở rộng) Fit $a$ cho cả 12 người trong `Theoph`, so sánh half-life | Hình + 1 đoạn | Tuần 4 |

### TV4 — Code & thí nghiệm
| ID | Việc | Sản phẩm | Hạn |
|---|---|---|---|
| T4.1 | Viết hàm dùng chung: `gd(dL, a0, eta, max_iter, tol)` trả về lịch sử $a_n$ và $L(a_n)$; style vẽ hình chung | `src/gd.py`, `src/plot_style.py` | **Tuần 1** (TV1, TV2 cần dùng) |
| T4.2 | Dựng môi trường: `requirements.txt`, cấu trúc thư mục | Repo chạy được | Tuần 1 |
| T4.3 | Viết $L$, $L'$ cho 2 mô hình; kiểm tra $L'$ bằng sai phân hữu hạn | `src/models.py` | Tuần 2 |
| T4.4 | Mô hình tuyến tính: so GD với nghiệm đóng $a_*$; dự đoán ngưỡng $\eta<1/c$ rồi kiểm chứng | Notebook `notebooks/03_linear_fit.ipynb` | Tuần 3 |
| T4.5 | Mô hình mũ: thí nghiệm nhiều $\eta$ và $a_0$; loss theo vòng lặp; đường fit vs dữ liệu; vẽ phần dư | Notebook `notebooks/04_exp_fit.ipynb` | Tuần 3 |
| T4.6 | Xuất toàn bộ hình cuối cùng (cùng style, có đơn vị trục) | `figures/*.png` | Tuần 4 |
| T4.7 | Viết phần Component 2 mục 2.2–2.3 trong báo cáo | Bản nháp | Tuần 4 |

### TV5 — Trình bày & tổng hợp
| ID | Việc | Sản phẩm | Hạn |
|---|---|---|---|
| T5.1 | Lập khung báo cáo + quy ước chung (ký hiệu, đơn vị, cách trích dẫn); tạo `docs/references.md` | Template báo cáo | Tuần 1 |
| T5.2 | Hỏi giảng viên: deadline, rubric, độ dài, ngôn ngữ, khổ poster; xác nhận đề tài caffeine được chấp nhận | Cập nhật plan | Tuần 1 |
| T5.3 | Demo tương tác: chọn cỡ ly + giờ uống → đường caffeine còn lại & giờ ngủ phù hợp; bảng điều khiển $\eta$, $a_0$ xem GD chạy từng bước | `demo/` (bản thô tuần 3 với số liệu tạm, bản cuối tuần 4) | Tuần 4 |
| T5.4 | Viết phần so sánh 2 mô hình (độ nhạy, giải trực tiếp được không) dựa trên kết quả của TV4 | Đoạn viết | Tuần 4 |
| T5.5 | Ghép & biên tập báo cáo; kiểm tra ký hiệu, đơn vị, trích dẫn thống nhất | Báo cáo hoàn chỉnh | Tuần 5 |
| T5.6 | Thiết kế poster, tạo QR code tới demo, kiểm tra QR trên điện thoại | Poster | Tuần 5 |

---

## 3. Phụ thuộc giữa các việc

```
Tuần 1:  T4.1 gd.py ───────────┬──► T1.4 (TV1)  ──┐
         T3.1, T3.2 dữ liệu ───┼──► T4.4, T4.5 ───┼──► T3.5 diễn giải ──► T5.4 so sánh
                               └──► T2.2 (TV2)    │                        │
         T5.1 template ─────────────────────────────────────────────────► T5.5 ghép báo cáo
                                                  └──► T4.6 hình ─────► T5.6 poster
                                    T5.3 demo (bản thô dùng số liệu tạm) ─► cập nhật số cuối
```

**Hai việc chặn nhiều người nhất — phải xong tuần 1:**
1. `src/gd.py` (TV4)
2. Dữ liệu caffeine theo cỡ ly + `Theoph` đã cắt sẵn (TV3)

---

## 4. Timeline & mốc họp nhóm

| Tuần | Mốc cần đạt | Họp cuối tuần kiểm tra |
|---|---|---|
| **1** | Repo + `gd.py` + 2 bộ dữ liệu + template báo cáo + hỏi giảng viên | Mọi người chạy được `gd.py` trên máy mình |
| **2** | Lời giải toán C1.1–1.3, hàm 2 cực tiểu, nền tảng dược học, `models.py` | Review chéo lời giải toán (TV1↔TV2) |
| **3** | Toàn bộ notebook chạy xong; demo bản thô | Xem tất cả hình, chốt hình nào lên poster |
| **4** | Mỗi người nộp bản nháp phần mình; hình cuối; demo bản cuối | Đọc chéo bản nháp |
| **5** | Báo cáo hoàn chỉnh; poster; tập thuyết trình (mỗi người nói phần mình) | Tổng duyệt + in poster |

---

## 5. Quy ước làm việc

- **Git:** mỗi người làm trên branch riêng (`tv1-quadratic`, `tv4-gd-core`, ...), mở pull request và nhờ người review chéo duyệt trước khi merge vào `main`.
- **Ký hiệu thống nhất:** tham số $a$, learning rate $\eta$, điểm xuất phát $a_0$, loss $L(a)$, nghiệm $a_*$, sai số $e_n = a_n - a_*$, lượng caffeine trong ly $D$, ngưỡng ngủ $N$.
- **Đơn vị:** thể tích ml, caffeine mg, nồng độ mg/L, thời gian giờ.
- **Dữ liệu:** mọi file trong `data/` phải có dòng tương ứng trong `data/README.md` ghi nguồn, ngày lấy, cách xử lý. Dữ liệu mô phỏng ghi rõ chữ **"mô phỏng"**.
- **Hình:** dùng `src/plot_style.py`; trục có tên và đơn vị; lưu PNG vào `figures/` với tên mô tả (`linear_loss_vs_iter.png`).

---

## 6. Bảng theo dõi

| ID | Người | Trạng thái |
|---|---|---|
| T1.1–T1.6 | TV1 | ☐ ☐ ☐ ☐ ☐ ☐ |
| T2.1–T2.6 | TV2 | ☐ ☐ ☐ ☐ ☐ ☐ |
| T3.1–T3.6 | TV3 | ☐ ☐ ☐ ☐ ☐ ☐ |
| T4.1–T4.7 | TV4 | ☐ ☐ ☐ ☐ ☐ ☐ ☐ |
| T5.1–T5.6 | TV5 | ☐ ☐ ☐ ☐ ☐ ☐ |
