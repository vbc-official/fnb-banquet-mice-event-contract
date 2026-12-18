# Lập báo giá và hợp đồng tổ chức Tiệc, Hội nghị (Banquet & MICE)

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Kho độc lập:** `vbc-official/fnb-banquet-mice-event-contract` | **Giấy phép:** MIT

Xây dựng bộ báo giá chuyên nghiệp (Banquet Proposal), bảng phân bổ công năng phòng tiệc (BEO - Banquet Event Order) và hợp đồng tổ chức sự kiện/tiệc cưới/hội nghị MICE chặt chẽ về đặt cọc, chốt số lượng khách (Guarantee Pax) và điều khoản hủy/phát sinh.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập báo giá và hợp đồng tổ chức Tiệc, Hội nghị (Banquet & MICE)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khách hàng doanh nghiệp hoặc cá nhân liên hệ đặt tiệc Gala Dinner, Tiệc cưới, Hội nghị khách hàng (MICE) tại khách sạn, trung tâm hội nghị hoặc nhà hàng.
- Cần chuẩn hóa quy trình phối hợp giữa bộ phận Kinh doanh Tiệc (Banquet Sales), Bếp, Phục vụ và Kỹ thuật âm thanh ánh sáng qua phiếu BEO.
- Cần rà soát lại các điều khoản hợp đồng tiệc để tránh rủi ro khách hủy sát ngày hoặc giảm đột ngột số lượng bàn tiệc gây thiệt hại nguyên liệu.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fnb-banquet-mice-event-contract` để thực hiện: Lập báo giá và hợp đồng tổ chức Tiệc, Hội nghị (Banquet & MICE)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập báo giá và hợp đồng tổ chức Tiệc, Hội nghị (Banquet & MICE)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập báo giá và hợp đồng tổ chức Tiệc, Hội nghị (Banquet & MICE)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Dân sự 2015 và Luật Thương mại 2005 về hợp đồng cung ứng dịch vụ, tiền đặt cọc (Điều 328 BLDS) và phạt vi phạm hợp đồng.
- Quy chuẩn vận hành tiệc và hội nghị chuyên nghiệp: Banquet Event Order (BEO), Room Setup Styles (Theater, Classroom, Banquet, U-shape) và Minimum Guarantee (MG).
- Quy định về bản quyền âm nhạc, an toàn PCCC và vệ sinh ATTP (lưu mẫu 24h) tại sự kiện tập trung đông người.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin sự kiện & số lượng khách** | Loại sự kiện (Hội nghị, Gala, Tiệc cưới), ngày giờ tổ chức, số lượng khách dự kiến và số lượng tối thiểu cam kết. |
| **Yêu cầu thực đơn & đồ uống** | Hình thức tiệc (Set Menu, Buffet, Tea-break), các gói đồ uống (bia/nước ngọt tính theo gói hay theo tiêu thụ thực tế) và yêu cầu ăn chay/dị ứng. |
| **Yêu cầu sảnh & kỹ thuật (AV)** | Kiểu sắp xếp bàn ghế, màn hình LED/máy chiếu, âm thanh, ánh sáng, sân khấu, backdrop và thời gian set-up trước giờ G. |
| **Chính sách giá & đặt cọc** | Đơn giá thuê sảnh, đơn giá thực đơn/bàn, thuế VAT, phí phục vụ (Service Charge) và tiến độ thanh toán. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin sự kiện & số lượng khách": "<Loại sự kiện (Hội nghị, Gala, Tiệc cưới), ngày g>",
  "Yêu cầu thực đơn & đồ uống": "<Hình thức tiệc (Set Menu, Buffet, Tea-break), cá>",
  "Yêu cầu sảnh & kỹ thuật (AV)": "<Kiểu sắp xếp bàn ghế, màn hình LED/máy chiếu, âm>",
  "Chính sách giá & đặt cọc": "<Đơn giá thuê sảnh, đơn giá thực đơn/bàn, thuế VA>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Lập Báo giá chuyên nghiệp (Banquet Proposal) theo nhiều lựa chọn gói
  - Thiết kế báo giá gồm 2-3 gói thực đơn/dịch vụ (Tiêu chuẩn, Cao cấp, VIP) kèm danh sách tiện ích đi kèm miễn phí (âm thanh cơ bản, màn chiếu, hoa tươi bàn tiệc, bảng chỉ dẫn).
  - Nêu rõ đơn giá chưa/đã bao gồm Thuế GTGT (VAT) và Phí phục vụ (Service Charge 5% nếu có), cùng thời hạn hiệu lực của báo giá.

### Bước 2: Soạn thảo Hợp đồng dịch vụ Tiệc/Hội nghị chặt chẽ về tài chính
  - Quy định lộ trình thanh toán 3 đợt: Đợt 1 (Đặt cọc giữ sảnh 30-50% khi ký hợp đồng), Đợt 2 (Tạm ứng thêm đạt 70-80% trước ngày tổ chức 7-10 ngày), Đợt 3 (Quyết toán phần còn lại và phát sinh ngay sau khi kết thúc tiệc hoặc trong 3-5 ngày đối với doanh nghiệp có công nợ).
  - Đưa vào điều khoản Chốt số lượng khách đảm bảo (Minimum Guarantee - MG) trước ngày diễn ra 3-5 ngày; nếu khách đến ít hơn MG vẫn thanh toán theo MG, nếu tăng thêm (trong ngưỡng dự phòng 5-10%) sẽ tính theo thực tế.

### Bước 3: Thiết lập điều khoản Hủy, Dời ngày và Phí mang đồ ngoài (Corkage Fee)
  - Quy định bậc thang phạt hủy hợp đồng theo mốc thời gian (ví dụ: hủy trước 30 ngày mất 30% cọc, trước 15 ngày mất 50%, trong vòng 7 ngày trước tiệc thanh toán 80-100% giá trị hợp đồng).
  - Ghi rõ quy định về phí phục vụ khi khách tự mang rượu/đồ uống ngoài (Corkage Fee), phí thuê nhà cung cấp trang trí/âm thanh bên ngoài và trách nhiệm đền bù nếu làm hư hỏng cơ sở vật chất.

### Bước 4: Phát hành Phiếu lệnh tổ chức tiệc nội bộ (BEO - Banquet Event Order)
  - Chuyển toàn bộ thông tin đã ký kết thành phiếu BEO chi tiết trước ngày tổ chức tối thiểu 3-5 ngày và họp phổ biến (BEO Meeting) cho Bếp, Bar, Phục vụ, Kỹ thuật, Bảo vệ.
  - Ghi chính xác timeline từng phút trên BEO: giờ mở cửa sảnh đón khách, giờ tea-break, giờ lên từng món ăn, giờ phát biểu và giờ dọn dẹp.

### Bước 5: Nghiệm thu hiện trường và quyết toán sau sự kiện
  - Kiểm đếm vỏ chai/lon đồ uống (nếu tính theo thực tế sử dụng) và xác nhận số bàn phát sinh ngay tại sảnh với đại diện khách hàng có chữ ký biên bản.
  - Xuất hóa đơn GTGT và gửi thư cảm ơn kèm khảo sát mức độ hài lòng trong vòng 48 giờ sau sự kiện.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc Chốt số lượng đảm bảo (Minimum Guarantee): Chốt cứng trước sự kiện 72 giờ (3 ngày) để Bếp nhập nguyên liệu; chuẩn bị dự phòng thêm 5% số suất ăn để ứng phó khách phát sinh đột xuất.
- Tổng giá trị thanh toán tiệc = (Số lượng thực tế hoặc MG x Đơn giá trọn gói) + Chi phí phát sinh (đồ uống ngoài gói, giờ thuê sảnh quá giờ, kỹ thuật thêm) + Service Charge (nếu có) + VAT.
- Quy tắc giữ sảnh (Option Hold): Chỉ giữ sảnh tạm thời (Tentative) tối đa 3-5 ngày; quá hạn không đặt cọc sẽ tự động giải phóng lịch cho khách khác.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Không quy định mốc thời gian chốt số lượng khách tối thiểu (MG), dẫn đến sáng ngày tổ chức khách báo giảm 30% số bàn trong khi bếp đã nhập và sơ chế hết hải sản.
- [!] Không làm rõ trong báo giá về phí ngoài giờ (Overtime Charge) nếu tiệc kéo dài quá 22h00 hoặc giờ setup sớm từ đêm hôm trước.
- [!] Quên kiểm đếm vỏ đồ uống và ký biên bản xác nhận phát sinh ngay tại chỗ với trưởng đoàn của khách, dẫn đến tranh cãi khi xuất hóa đơn quyết toán.

### Checklist đầu ra bắt buộc
- [ ] Mẫu Báo giá tổ chức Tiệc & Hội nghị (Banquet & MICE Proposal) chuyên nghiệp.
- [ ] Mẫu Hợp đồng tổ chức Tiệc/Sự kiện đầy đủ điều khoản Đặt cọc, Minimum Guarantee, Hủy hợp đồng và Corkage Fee.
- [ ] Mẫu Phiếu lệnh tổ chức tiệc (BEO - Banquet Event Order) dùng để điều phối nội bộ Bếp - Phục vụ - Kỹ thuật.
- [ ] Biên bản nghiệm thu dịch vụ và xác nhận chi phí phát sinh tại hiện trường.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fnb-banquet-mice-event-contract.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fnb-banquet-mice-event-contract` (Windows) hoặc `~/.gemini/config/plugins/fnb-banquet-mice-event-contract` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fnb-banquet-mice-event-contract/` vào `.agents/skills/fnb-banquet-mice-event-contract` hoặc `.claude/skills/fnb-banquet-mice-event-contract`.

### Cấu trúc tệp trong Repository
```text
fnb-banquet-mice-event-contract/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fnb-banquet-mice-event-contract/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
