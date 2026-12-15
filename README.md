# Plugin Employee MCP cho Claude Code

Plugin đóng gói kết nối Employee ERP MCP cùng skill và các quy tắc sử dụng. Repository đồng thời cung cấp marketplace `ebomb-plugins`.

## Cài đặt cho nhân viên trên Claude

1. Mở **Customize → Plugins → Add → Add marketplace** trên Claude web hoặc Desktop.
2. Nhập URL `https://github.com/chucanhquan2001/erp-mcp-plugin`.
3. Chọn và cài plugin **employee-mcp-plugin**.
4. Bật **Sync automatically** cho marketplace nếu muốn tự đồng bộ các lần cập nhật.
5. Hoàn tất kết nối và xác thực Employee ERP khi được yêu cầu.

Nếu repository là private, tài khoản GitHub của nhân viên phải có quyền đọc; kết nối GitHub và cấp quyền cho Claude GitHub App khi giao diện yêu cầu. Nếu đã cài bản ZIP, gỡ bản đó sau khi chuyển sang bản marketplace để tránh dùng trùng hai bản.

Để lấy bản mới thủ công, mở marketplace trong **Customize → Plugins** và chọn **Check for updates**. Sau khi cập nhật, mở cuộc trò chuyện hoặc tác vụ mới để dùng các hướng dẫn mới.

## Cài đặt qua Claude Code

```text
/plugin marketplace add https://github.com/chucanhquan2001/erp-mcp-plugin
/plugin install employee-mcp-plugin@ebomb-plugins
```

## Phát hành bản cập nhật

Kiểm tra bản `1.0.13`: sau khi đồng bộ marketplace, mở cuộc trò chuyện mới, chọn skill `employee-erp` và hỏi “Kiểm tra phiên bản plugin Employee ERP”. Kết quả mong đợi có `1.0.13` và dấu `ERP-SKILL-1013`. Bước này xác nhận skill mới đã được nạp, không kiểm tra kết nối ERP.

1. Sửa skill hoặc quy tắc và tăng `version` trong `.claude-plugin/plugin.json`; cập nhật phiên bản và dấu kiểm tra tương ứng trong `skills/employee-erp/SKILL.md` cùng ví dụ kiểm tra ở README.
2. Chạy `claude plugin validate .` và kiểm tra thay đổi trước khi commit.
3. Push bản đã kiểm tra lên nhánh `main` của repository GitHub.
4. Kiểm tra marketplace trên Claude đã đồng bộ phiên bản mới.

## Đồng bộ skill sang Open WebUI

Mỗi lần push lên `main` có sửa `skills/`, workflow `.github/workflows/sync-openwebui-skills.yml` gửi toàn bộ file của từng skill (`SKILL.md` và `references/`) lên Open WebUI → Workspace → Skills. Id skill trên Open WebUI là tên thư mục, ví dụ `employee-erp`. Repo là bản gốc: sửa tay trên Open WebUI sẽ bị ghi đè ở lần sync sau; Open WebUI giữ lịch sử phiên bản nên vẫn xem lại hoặc khôi phục được.

Cấu hình một lần trong **Settings → Secrets and variables → Actions** của repository:

- Secret `OPENWEBUI_API_KEY`: API key (`sk-...`) của tài khoản có quyền sửa skill.
- Variable `OPENWEBUI_URL`: `https://open-webui.ebomb.edu.vn`.

Chạy tay hoặc kiểm tra trước: tab **Actions → Sync skills to Open WebUI → Run workflow** (có tuỳ chọn dry-run), hoặc ở máy:

```bash
OPENWEBUI_URL=https://open-webui.ebomb.edu.vn OPENWEBUI_API_KEY=sk-... python3 scripts/sync_openwebui_skills.py --dry-run
```

File `.claude-plugin/marketplace.json` khai báo plugin tại thư mục gốc bằng `source: "./"`; không cần nhân đôi thư mục plugin. Cấu hình kết nối không chứa thông tin đăng nhập của nhân viên.

## Điểm kết nối MCP

`https://erp-api-gateway-staging-v2.ebomb.edu.vn/mcp`

Server vẫn chạy trên hạ tầng hiện tại; plugin không chứa hoặc triển khai mã nguồn server.
Luồng xác thực hiện tại được giữ nguyên. Nếu cần client ID hoặc thông tin OAuth khác, cấu hình qua giao diện xác thực mà ứng dụng khách hỗ trợ; không lưu secret trong repository.

## Chạy thử

Từ thư mục cha của plugin:

```powershell
claude plugin validate ./employee-mcp-plugin
claude --plugin-dir ./employee-mcp-plugin
```

Trong Claude Code:

```text
/mcp
/employee-mcp-plugin:employee-erp
```

Kiểm tra `employee-gateway` xuất hiện trong `/mcp`, hoàn tất xác thực nếu được yêu cầu, sau đó thử một yêu cầu chỉ đọc phù hợp với quyền của bạn.

Sau khi sửa plugin, chạy `/reload-plugins` hoặc mở phiên mới.

## Tùy chỉnh

- `.claude-plugin/plugin.json`: tên, phiên bản và mô tả plugin.
- `.claude-plugin/marketplace.json`: danh sách plugin trong marketplace.
- `.mcp.json`: cấu hình kết nối MCP.
- `skills/employee-erp/SKILL.md`: quy trình dùng MCP.
- `skills/employee-erp/references/rules.md`: quy tắc chung về quyền truy cập, bảo mật, phạm vi và dữ liệu đã xác minh.
- `skills/employee-erp/references/access-rules.md`: giới hạn dữ liệu cá nhân, xác minh phạm vi trước khi gọi tool lấy dữ liệu.
- `skills/employee-erp/references/query-rules.md`: quy tắc chọn tool, xử lý lỗi, phân trang và thiếu filter.
- `skills/employee-erp/references/response-rules.md`: cách trả lời ngắn gọn, trình bày danh sách, liên kết và thông báo giới hạn.
- `skills/employee-erp/references/id-mapping.md`: mapping ID–tên ORG/HR và quy trình tra cứu tên.

Mỗi quy tắc được duy trì trong file phụ trách nhóm tương ứng. `SKILL.md` chỉ dẫn rõ file nào bắt buộc đọc và khi nào cần đọc hướng dẫn ORG/HR.

Skill được nạp theo tác vụ hoặc khi gọi bằng lệnh. File Markdown trong plugin không tự trở thành quy tắc toàn cục.

## Quy tắc khi thiếu filter

Với yêu cầu tra cứu hoặc lọc dữ liệu, skill phải kiểm tra filter mà tool thực sự hỗ trợ trước khi lấy bản ghi. Nếu thiếu filter cần thiết, báo ngắn gọn tiêu chí chưa được hỗ trợ. Chỉ hỏi thêm định danh nếu tool hỗ trợ và có thể dùng để tiếp tục trong phạm vi được phép. Không lấy toàn bộ danh sách, lấy tập rộng hơn rồi tự lọc, quét các trang hay export để tìm kết quả, kể cả khi chỉ có một trang dữ liệu.

Ví dụ khi chưa hỗ trợ tìm theo họ tên, skill trả lời “Hiện chưa thể tìm nhân viên theo họ tên.” Nếu có thể tra cứu theo mã nhân viên trong phạm vi được phép, skill hỏi thêm mã.

## Phạm vi

Plugin chỉ phục vụ dữ liệu của tài khoản ERP đang đăng nhập. Không tra cứu dữ liệu cá nhân của người khác, kể cả cấp dưới; dữ liệu hóa đơn, opp và ticket chỉ được tra cứu khi xác minh thuộc phạm vi cá nhân được phép xem. Nếu chưa xác minh được, không gọi tool lấy dữ liệu để thử quyền. Các lookup bổ sung ID–tên cũng tuân thủ giới hạn này. Server vẫn phải thực thi phân quyền độc lập với skill.

Đây là mã nguồn plugin và marketplace để cài từ repository GitHub. Việc cài đặt trên tài khoản Claude, đồng bộ tự động, kết nối thực tế, OAuth và việc phát hiện tool cần được kiểm tra trong phiên đã đăng nhập.

Hướng dẫn chính thức: [cài và cập nhật plugin trên Claude](https://claude.com/docs/plugins/overview), [cấu trúc marketplace](https://code.claude.com/docs/en/plugins/marketplace-reference).
