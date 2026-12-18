# Thành lập Công ty TNHH Một thành viên

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-tnhh-1tv-incorporation` | **Giấy phép:** MIT

Hướng dẫn lập hồ sơ, kiểm tra điều kiện tên, trụ sở, ngành nghề, vốn điều lệ và nộp đăng ký thành lập Công ty TNHH Một thành viên trực tuyến qua Cổng thông tin quốc gia về đăng ký doanh nghiệp.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thành lập Công ty TNHH Một thành viên** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Cá nhân hoặc tổ chức muốn thành lập Công ty TNHH Một thành viên mới tại Việt Nam.
- Chủ đầu tư cần kiểm tra tính hợp lệ của tên doanh nghiệp, địa chỉ trụ sở và mã ngành kinh doanh trước khi nộp hồ sơ.
- Cần chuẩn bị đầy đủ bộ hồ sơ mẫu gồm Giấy đề nghị, Điều lệ và văn bản ủy quyền nộp qua mạng.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-tnhh-1tv-incorporation` để thực hiện: Thành lập Công ty TNHH Một thành viên."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thành lập Công ty TNHH Một thành viên."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thành lập Công ty TNHH Một thành viên."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Doanh nghiệp số 59/2020/QH14 (Chương III, Mục 2 về Công ty TNHH Một thành viên) và các văn bản sửa đổi, bổ sung hiện hành.
- Nghị định hướng dẫn về đăng ký doanh nghiệp (Nghị định 01/2021/NĐ-CP và các quy định cập nhật về hồ sơ, kê khai thông tin đăng ký).
- Quyết định 27/2018/QĐ-TTg về Hệ thống ngành kinh tế Việt Nam (VSIC 2018) để áp mã ngành cấp 4.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin Chủ sở hữu** | CCCD/Hộ chiếu (nếu là cá nhân) hoặc Giấy chứng nhận ĐKDN, quyết định cử người đại diện (nếu là tổ chức). |
| **Tên công ty dự kiến** | Tên tiếng Việt (Công ty TNHH + Tên riêng), tên tiếng nước ngoài và tên viết tắt (nếu có) để tra cứu trùng lặp. |
| **Địa chỉ trụ sở chính** | Số nhà, đường, phường/xã, tỉnh/thành phố theo địa giới hành chính hiện hành (không dùng chung cư chỉ để ở). |
| **Ngành nghề & Vốn điều lệ** | Danh sách ngành nghề dự kiến kinh doanh, mức vốn điều lệ đăng ký và thông tin Người đại diện theo pháp luật. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin Chủ sở hữu": "<CCCD/Hộ chiếu (nếu là cá nhân) hoặc Giấy chứng n>",
  "Tên công ty dự kiến": "<Tên tiếng Việt (Công ty TNHH + Tên riêng), tên t>",
  "Địa chỉ trụ sở chính": "<Số nhà, đường, phường/xã, tỉnh/thành phố theo đị>",
  "Ngành nghề & Vốn điều lệ": "<Danh sách ngành nghề dự kiến kinh doanh, mức vốn>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện tên, trụ sở và tư cách chủ sở hữu
  - Tra cứu tên dự kiến trên Cổng thông tin quốc gia về đăng ký doanh nghiệp để loại trừ tên trùng hoặc gây nhầm lẫn.
  - Xác minh địa chỉ trụ sở không thuộc căn hộ chung cư có mục đích chỉ để ở hoặc nhà tập thể không có chức năng thương mại.
  - Kiểm tra chủ sở hữu và Người đại diện theo pháp luật không thuộc đối tượng bị cấm thành lập, quản lý doanh nghiệp tại Điều 17 Luật Doanh nghiệp.

### Bước 2: Chuẩn hóa ngành nghề VSIC và vốn điều lệ
  - Áp mã ngành kinh tế cấp 4 theo Quyết định 27/2018/QĐ-TTg, ghi chú rõ ngành nghề kinh doanh có điều kiện (nếu có).
  - Xác định mức vốn điều lệ phù hợp với quy mô hoạt động và kiểm tra yêu cầu vốn pháp định đối với các ngành nghề đặc thù.

### Bước 3: Soạn thảo bộ hồ sơ đăng ký thành lập
  - Lập Giấy đề nghị đăng ký doanh nghiệp Công ty TNHH Một thành viên theo mẫu quy định.
  - Soạn thảo Điều lệ công ty phù hợp với cơ cấu quản trị của chủ sở hữu là cá nhân hoặc tổ chức.
  - Lập Danh sách người đại diện theo ủy quyền (nếu chủ sở hữu là tổ chức) và Văn bản ủy quyền nộp hồ sơ (nếu thuê dịch vụ).

### Bước 4: Nộp hồ sơ trực tuyến và theo dõi xử lý
  - Tạo hồ sơ trên Cổng thông tin quốc gia về đăng ký doanh nghiệp bằng tài khoản VNeID định danh mức 2 hoặc chữ ký số.
  - Nộp lệ phí/công bố nội dung đăng ký doanh nghiệp và theo dõi thông báo sửa đổi, bổ sung (nếu có) trong 3 ngày làm việc.

### Bước 5: Hoàn tất thủ tục sau thành lập (Post-licensing)
  - Khắc dấu pháp nhân, treo biển hiệu tại trụ sở chính và mở tài khoản ngân hàng doanh nghiệp.
  - Mua chữ ký số (Token), đăng ký hóa đơn điện tử, nộp tờ khai lệ phí môn bài (nếu thuộc diện phải nộp) và góp đủ vốn trong 90 ngày.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thời hạn góp vốn điều lệ: Chủ sở hữu phải góp đủ và đúng loại tài sản đã cam kết trong vòng 90 ngày kể từ ngày được cấp Giấy chứng nhận ĐKDN.
- Thời gian giải quyết hồ sơ tại Phòng Đăng ký kinh doanh: 03 ngày làm việc kể từ ngày nhận đủ hồ sơ hợp lệ.
- Quy tắc đặt tên: Công ty trách nhiệm hữu hạn + Tên riêng (hoặc Công ty TNHH + Tên riêng), không trùng và không gây nhầm lẫn trên toàn quốc.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đặt trụ sở tại căn hộ chung cư chỉ có chức năng để ở dẫn đến bị từ chối hồ sơ hoặc khóa mã số thuế khi cơ quan thuế kiểm tra.
- [!] Quên góp vốn đủ trong thời hạn 90 ngày hoặc góp vốn bằng tiền mặt thay vì chuyển khoản đối với giao dịch góp vốn của tổ chức.
- [!] Chưa treo biển hiệu công ty tại trụ sở chính ngay sau khi có mã số thuế dẫn đến bị cơ quan thuế xác minh không hoạt động tại địa chỉ.

### Checklist đầu ra bắt buộc
- [ ] Giấy đề nghị đăng ký doanh nghiệp Công ty TNHH Một thành viên hoàn chỉnh.
- [ ] Dự thảo Điều lệ Công ty TNHH Một thành viên chuẩn Luật Doanh nghiệp.
- [ ] Bộ hồ sơ ủy quyền, bản sao giấy tờ pháp lý cá nhân/tổ chức hợp lệ.
- [ ] Checklist các việc cần làm trong 30-90 ngày sau khi nhận Giấy chứng nhận ĐKDN.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-tnhh-1tv-incorporation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-tnhh-1tv-incorporation` (Windows) hoặc `~/.gemini/config/plugins/ent-tnhh-1tv-incorporation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-tnhh-1tv-incorporation/` vào `.agents/skills/ent-tnhh-1tv-incorporation` hoặc `.claude/skills/ent-tnhh-1tv-incorporation`.

### Cấu trúc tệp trong Repository
```text
ent-tnhh-1tv-incorporation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-tnhh-1tv-incorporation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
