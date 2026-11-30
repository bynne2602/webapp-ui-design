"""Sinh skill/rules/13-industries.md từ công thức viết tay + danh sách site đã chụp.

Site tham khảo lấy từ pipeline/sites/dataset-v1.csv; nếu có docs/dataset/sites.csv (kết quả chụp)
thì chỉ giữ site chụp thành công, thêm số đo và ghi chú bằng mắt (docs/dataset/visual-notes.jsonl).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "pipeline" / "sites" / "dataset-v1.csv"
MEAS = ROOT / "docs" / "dataset" / "sites.csv"
NOTES = ROOT / "docs" / "dataset" / "visual-notes.jsonl"
HEAD = ROOT / "tools" / "templates" / "industries-head.md"
OUT = ROOT / "skill" / "rules" / "13-industries.md"

# key: (tên, người dùng cần, khung trang, màu, chữ, bắt buộc, tránh)
IND = {
 "saas": ("SaaS / phần mềm B2B", "hiểu sản phẩm làm gì trong 5 giây, thấy giao diện thật, biết giá, dùng thử không rủi ro",
   "hero (giá trị cụ thể + ảnh chụp sản phẩm thật) → logo khách hàng thật → 3–4 việc sản phẩm giải quyết, mỗi việc kèm ảnh màn hình → tích hợp → bảng giá → bảo mật/tuân thủ → FAQ → CTA",
   "nền trắng/xám rất nhạt, 1 màu nhấn bão hoà vừa (xanh dương, xanh lục, tím than), trung tính pha hue nhấn; dark mode tuỳ chọn",
   "1 sans grotesk (Inter, Manrope, Be Vietnam Pro), tiêu đề 600–700, thang 1.25",
   "ảnh chụp sản phẩm thật, bảng giá so sánh chi tiết, trang bảo mật, nút 'Đặt lịch demo' cho gói doanh nghiệp",
   "gradient tím–xanh, blob, 3 card icon giống nhau, 'Giải pháp toàn diện', số liệu tăng trưởng không nguồn"),
 "fintech": ("Fintech / ngân hàng / ví", "tin cậy, an toàn, thấy rõ phí và lãi, thao tác tiền chính xác",
   "app: số dư + hành động nhanh (chuyển, nạp, thanh toán) → giao dịch gần đây → ưu đãi; web: giá trị + phí rõ → tính năng bảo mật → hướng dẫn mở tài khoản → giấy phép/pháp lý",
   "xanh dương/xanh lục đậm làm chủ, trung tính lạnh; tăng xanh, giảm đỏ theo quy ước VN (COL-11); không đỏ cho nút chính",
   "sans trung tính, số tabular-nums, số tiền lớn 600",
   "định dạng tiền đúng (TYP-06), xác nhận trước khi chuyển (3.3.4), ẩn/hiện số dư, thông tin giấy phép, hotline",
   "neon/crypto aesthetic cho ngân hàng, animation đếm số dư, phí ẩn"),
 "ecommerce-fashion": ("Thương mại điện tử thời trang", "xem sản phẩm đẹp và thật, chọn size đúng, đổi trả dễ",
   "header (tìm kiếm, giỏ) → banner bộ sưu tập (ảnh thật) → danh mục → lưới sản phẩm (ảnh 3:4/4:5) → trang sản phẩm: gallery, size, bảng size, chính sách đổi trả, đánh giá có ảnh",
   "gần như đơn sắc (đen/trắng/be), màu đến từ ảnh; nhấn rất ít; sale có thể đỏ",
   "serif display hoặc grotesk mảnh cho thương hiệu, sans cho UI; chữ hoa nhãn nhỏ có letter-spacing",
   "ảnh cùng tỷ lệ, hover đổi ảnh thứ hai, bảng size, phí ship trước checkout, bộ lọc size/màu/giá",
   "popup giảm giá ngay khi vào, đếm ngược giả, ảnh stock"),
 "ecommerce-general": ("Sàn / bán lẻ tổng hợp", "tìm nhanh, so giá, tin người bán, giao nhanh",
   "tìm kiếm to ở đầu → danh mục → khuyến mãi → gợi ý cá nhân hoá → lưới sản phẩm dày (giá, giảm, đánh giá, nơi bán, thời gian giao)",
   "trắng + 1 màu thương hiệu mạnh (cam, đỏ, xanh) cho CTA và giá giảm; nền xám nhạt tách khối",
   "sans dày, giá đậm, tabular-nums",
   "tìm kiếm không dấu, bộ lọc facet, so sánh, phí ship, đánh giá có số lượng thật",
   "quá nhiều banner tự chạy, badge đỏ khắp nơi"),
 "food-beverage": ("Nhà hàng / đồ uống", "xem món và giá, giờ mở cửa, địa chỉ, đặt bàn/đặt giao",
   "ảnh món thật lớn → giờ + địa chỉ + nút đặt → thực đơn có giá → không gian → bản đồ chi nhánh → đặt bàn",
   "ấm (kem, nâu, đỏ gạch, xanh rêu) hoặc theo nhận diện; ảnh món là màu chính",
   "serif hoặc display có cá tính cho tiêu đề, sans dễ đọc cho thực đơn",
   "thực đơn HTML (không PDF), giờ mở cửa, bản đồ, gọi điện 1 chạm, đặt bàn",
   "thực đơn chỉ là ảnh, nhạc tự phát, intro animation"),
 "travel": ("Du lịch / khách sạn / vé", "tìm theo ngày và số người, thấy giá tổng thật, ảnh phòng thật, chính sách huỷ",
   "ô tìm kiếm (điểm đến, ngày, khách) ngay hero → kết quả có bộ lọc + bản đồ → chi tiết: gallery, tiện nghi, giá tổng, chính sách huỷ, đánh giá → đặt",
   "trắng + 1 màu nhấn; khách sạn cao cấp: trung tính ấm, ít màu, ảnh lớn",
   "khách sạn cao cấp: serif display; đặt vé: sans rõ, số to",
   "date range picker, giá tổng gồm thuế phí, chính sách huỷ rõ, ảnh thật",
   "'chỉ còn 1 phòng' giả, phí lộ ở bước cuối"),
 "healthcare": ("Y tế / phòng khám / nhà thuốc", "đặt lịch dễ, biết bác sĩ, giá, giờ, đường đi; thông tin đáng tin",
   "đặt lịch/tìm bác sĩ ở đầu → chuyên khoa → bác sĩ (ảnh, bằng cấp) → bảng giá → địa chỉ, giờ → bài viết có người duyệt chuyên môn",
   "xanh dương/xanh ngọc nhạt, trắng, trung tính; tránh đỏ làm chủ đạo; contrast cao vì người dùng lớn tuổi",
   "sans dễ đọc, body ≥ 17px, line-height thoáng",
   "đặt lịch theo khung giờ trống, hotline, thông tin bác sĩ, bảo mật dữ liệu sức khoẻ",
   "ảnh stock bác sĩ cười, chữ nhỏ, hứa hẹn chữa khỏi"),
 "education": ("Giáo dục / khoá học", "biết học gì, ai dạy, học phí, lịch, kết quả đầu ra thật",
   "giá trị khoá học → lộ trình/giáo trình → giảng viên → lịch khai giảng + học phí → cảm nhận học viên có nguồn → đăng ký/tư vấn",
   "1 màu chủ (xanh, cam, xanh lá), nền sáng; trẻ em có thể nhiều màu nhưng ≤ 3 màu bão hoà",
   "sans thân thiện, tiêu đề đậm",
   "giáo trình mở rộng được, lịch khai giảng, học phí rõ, form tư vấn ngắn",
   "cam kết đầu ra không chứng minh, countdown tuyển sinh giả"),
 "real-estate": ("Bất động sản", "tìm theo khu vực, giá, diện tích; xem ảnh/bản đồ; liên hệ nhanh",
   "tìm kiếm (khu vực, loại, giá) → kết quả danh sách + bản đồ → chi tiết: ảnh, giá, diện tích, pháp lý, vị trí, tiện ích quanh → liên hệ môi giới",
   "trung tính sang (trắng, xám ấm, xanh đậm/đen), ảnh là trọng tâm",
   "serif hoặc grotesk sang cho dự án cao cấp; sans cho trang tìm kiếm",
   "bộ lọc giá/diện tích, bản đồ, thông tin pháp lý, giá/m², nút gọi/Zalo",
   "ảnh phối cảnh trình bày như ảnh thật, giá 'liên hệ' cho mọi tin"),
 "automotive": ("Ô tô / xe máy", "xem mẫu xe và màu thật, cấu hình, giá lăn bánh, đặt lái thử, tìm đại lý",
   "mẫu xe (ảnh/video lớn) → dòng xe → cấu hình (màu, phiên bản) với giá cập nhật → thông số → đặt lái thử → đại lý",
   "trung tính tối hoặc sáng, màu đến từ xe; nhấn tiết chế",
   "grotesk rộng/đậm cho tên xe, sans cho thông số",
   "bộ cấu hình có giá trực tiếp, so sánh phiên bản, ước tính trả góp, đặt lái thử",
   "video nền tự phát có tiếng, scroll-jacking"),
 "logistics": ("Logistics / vận chuyển", "tra vận đơn ngay, báo giá nhanh, biết thời gian giao",
   "ô tra vận đơn ở hero → báo giá nhanh → dịch vụ → mạng lưới/bưu cục → doanh nghiệp/API",
   "1 màu thương hiệu mạnh (cam, đỏ, vàng, xanh) + trung tính; trạng thái theo màu chuẩn có icon",
   "sans dày, mã vận đơn mono hoặc tabular",
   "tra nhiều mã, timeline trạng thái, tính cước, tìm bưu cục",
   "hero chỉ có ảnh xe tải và khẩu hiệu"),
 "legal": ("Luật / tư vấn", "biết luật sư xử lý được vụ của mình không, phí ra sao, liên hệ kín đáo",
   "lĩnh vực hành nghề → luật sư (kinh nghiệm thật) → cách làm việc và phí → vụ việc tiêu biểu (ẩn danh) → liên hệ bảo mật",
   "xanh navy, xám, kem, nhấn đồng/đỏ đô tiết chế",
   "serif tiêu đề, sans nội dung",
   "phí minh bạch, form mô tả vụ việc có cam kết bảo mật, chứng chỉ hành nghề",
   "ảnh búa/cán cân stock, cam kết thắng kiện"),
 "nonprofit": ("Phi lợi nhuận / từ thiện", "tin tiền đi đúng chỗ, ủng hộ nhanh, thấy tác động thật",
   "câu chuyện cụ thể + nút ủng hộ → số tiền gợi ý gắn với tác động → báo cáo tài chính → dự án → cách khác để giúp",
   "1 màu ấm thân thiện + trung tính; ảnh thật của người hưởng lợi (có đồng ý)",
   "sans thân thiện hoặc serif nhân văn",
   "ủng hộ một lần/hằng tháng, số tiền gợi ý, báo cáo minh bạch, biên lai",
   "ảnh gây sốc khai thác cảm xúc, số người được giúp không nguồn"),
 "fitness": ("Thể hình / thể thao", "lịch lớp, giá gói, địa điểm, buổi thử",
   "giá trị + buổi thử → lịch lớp (lọc theo cơ sở, giờ) → gói giá → huấn luyện viên → cơ sở",
   "tối hoặc sáng với 1 nhấn năng lượng (đỏ, cam, xanh lá) bão hoà vừa — không neon lime phát sáng",
   "grotesk đậm/condensed cho tiêu đề, sans cho lịch",
   "lịch lớp đặt chỗ được, giá gói rõ, bản đồ cơ sở",
   "neon + glow, ảnh body stock"),
 "government": ("Dịch vụ công", "làm xong thủ tục, biết cần chuẩn bị gì, mất bao lâu, theo dõi hồ sơ",
   "tìm thủ tục → trang thủ tục: điều kiện, giấy tờ, thời gian, phí → nộp trực tuyến từng bước → tra cứu hồ sơ",
   "trung tính, 1 màu xanh/đỏ quốc gia tiết chế, contrast rất cao",
   "sans rõ, body lớn (18–19px)",
   "một việc mỗi trang, tóm tắt lỗi, kiểm tra trước khi nộp, mã hồ sơ, hỗ trợ không cần JS",
   "banner tự chạy, PDF thay cho form, thuật ngữ khó"),
 "media": ("Báo / tạp chí / nội dung", "đọc nhanh tin chính, đọc bài thoải mái, tìm chủ đề",
   "tin chính lớn → các mục chuyên đề → mới nhất → bài: tiêu đề, sapo, tác giả + ngày, nội dung 65ch, liên quan",
   "trắng/kem, chữ đen, 1 màu nhận diện cho chuyên mục/nhãn",
   "serif cho tiêu đề và/hoặc nội dung, thang chữ rộng, đọc lâu",
   "độ dài dòng chuẩn, ngày đăng/cập nhật, tác giả, tìm kiếm, chế độ đọc tối",
   "quảng cáo chèn giữa đoạn làm nhảy layout, autoplay video"),
 "entertainment": ("Giải trí / phim / nhạc", "tìm nội dung để xem/nghe ngay, tiếp tục cái đang dở",
   "tiếp tục xem → nổi bật → hàng ngang theo thể loại → chi tiết: trailer, tập, diễn viên",
   "nền tối là quy ước; màu từ poster; nhấn 1 màu thương hiệu",
   "sans đậm, tiêu đề lớn trên ảnh có scrim",
   "hàng cuộn ngang có điều khiển, tiếp tục xem, tìm kiếm, phụ đề",
   "autoplay có tiếng, chữ trên ảnh không scrim"),
 "productivity": ("Công cụ năng suất", "vào việc ngay, thao tác nhanh, không mất dữ liệu",
   "app: sidebar (không gian, mục) → khu làm việc → panel chi tiết; marketing: demo tương tác/ảnh thật → use case → tích hợp → giá",
   "trung tính rất nhẹ, 1 nhấn; mật độ vừa–dày",
   "sans hệ thống/Inter, 14–15px cho app dày",
   "phím tắt, ⌘K, hoàn tác, tự lưu có trạng thái, đồng bộ offline",
   "onboarding dài trước khi cho dùng"),
 "agency": ("Agency / studio", "xem dự án thật, cách làm, liên hệ",
   "dự án nổi bật (ảnh lớn) → danh sách dự án → dịch vụ → đội ngũ → liên hệ",
   "tối giản, đen/trắng, để tác phẩm là màu",
   "display có cá tính, có thể cỡ rất lớn; thang chữ rộng",
   "case study có vấn đề → cách làm → kết quả thật",
   "con trỏ tuỳ chỉnh, scroll-jacking, loading intro dài"),
 "beauty": ("Làm đẹp / mỹ phẩm / spa", "xem sản phẩm/dịch vụ phù hợp loại da, thành phần, đặt lịch/mua",
   "sản phẩm/dịch vụ nổi bật → theo nhu cầu (loại da) → thành phần → đánh giá có ảnh → đặt lịch/mua",
   "pastel hoặc trung tính ấm, ảnh sạch; nhấn mềm",
   "serif thanh lịch hoặc sans mềm",
   "thành phần, hướng dẫn dùng, đặt lịch spa theo giờ trống",
   "trước–sau chỉnh ảnh, hứa hẹn y khoa"),
 "home-furniture": ("Nội thất / gia dụng", "thấy sản phẩm trong không gian thật, kích thước, chất liệu, giao lắp",
   "bộ sưu tập theo phòng → lưới sản phẩm → chi tiết: ảnh trong không gian, kích thước, chất liệu, màu, giao lắp → showroom",
   "trung tính ấm (be, gỗ, xanh rêu), ảnh là chủ đạo",
   "serif hoặc grotesk mềm",
   "kích thước rõ, mẫu vải/màu, phí giao lắp, showroom",
   "ảnh render như ảnh thật"),
 "telecom-utility": ("Viễn thông / tiện ích", "chọn gói, nạp tiền/thanh toán, tra cứu, hỗ trợ",
   "tác vụ nhanh (nạp, thanh toán, tra cứu) → gói cước so sánh → ưu đãi → hỗ trợ",
   "1 màu thương hiệu + trung tính, bảng gói rõ",
   "sans dày, số to",
   "so sánh gói dạng bảng, thanh toán nhanh, tra cứu hoá đơn",
   "quá nhiều banner, điều khoản ẩn"),
 "hardware": ("Phần cứng / thiết bị", "xem sản phẩm chi tiết, thông số, so sánh, mua",
   "sản phẩm (ảnh lớn) → tính năng có ảnh cận → thông số → so sánh dòng → mua/nơi bán",
   "trung tính sáng/tối, màu từ sản phẩm",
   "grotesk sạch, thang lớn cho tiêu đề",
   "bảng thông số, so sánh, hỗ trợ/bảo hành",
   "scroll animation nặng che thông tin"),
 "ai": ("Sản phẩm AI", "hiểu làm được gì cụ thể, thấy ví dụ thật, biết giới hạn và dữ liệu",
   "giá trị cụ thể + demo thật → use case có ví dụ đầu vào/đầu ra → bảo mật dữ liệu → giá → tài liệu",
   "trung tính, 1 nhấn; tránh tím–xanh gradient mặc định",
   "sans hoặc serif có chủ ý, mono cho ví dụ",
   "ví dụ thật, giới hạn, chính sách dữ liệu",
   "'magic', sparkle emoji, gradient tím, mesh, số liệu không nguồn"),
 "insurance": ("Bảo hiểm", "hiểu quyền lợi, giá, quy trình bồi thường; mua/nhận báo giá nhanh",
   "báo giá nhanh → sản phẩm theo nhu cầu → quyền lợi/loại trừ so sánh → quy trình bồi thường → đánh giá → hotline",
   "xanh dương/xanh lá tin cậy, trung tính, contrast cao",
   "sans rõ",
   "bảng quyền lợi + điều khoản loại trừ, bồi thường từng bước, tính phí",
   "chữ nhỏ ẩn loại trừ, ép để lại số điện thoại trước khi xem giá"),
 "recruitment-hr": ("Tuyển dụng / nhân sự", "tìm việc theo vị trí, lương, địa điểm; ứng tuyển nhanh",
   "tìm (vị trí, địa điểm) → danh sách việc có lương, công ty, ngày đăng → chi tiết → ứng tuyển",
   "1 màu thương hiệu + trung tính; nhãn lương/hình thức rõ",
   "sans, mật độ vừa",
   "bộ lọc lương/địa điểm/hình thức, lưu việc, ứng tuyển ít bước",
   "lương 'thoả thuận' cho mọi tin, ép tạo tài khoản trước khi xem"),
 "architecture-interior": ("Kiến trúc / nội thất thiết kế", "xem dự án, phong cách, liên hệ",
   "dự án ảnh lớn → danh mục theo loại → chi tiết dự án (ảnh, bản vẽ, thông tin) → studio → liên hệ",
   "đen/trắng/xám, ảnh là màu",
   "grotesk hoặc serif tối giản, khoảng trắng lớn",
   "lưới dự án, thông tin dự án (năm, địa điểm, diện tích)",
   "slider toàn màn tự chạy, chữ quá nhỏ xám nhạt"),
 "events-ticketing": ("Sự kiện / vé / cưới", "biết thời gian, địa điểm, giá vé, mua nhanh",
   "sự kiện nổi bật → lọc theo ngày/địa điểm → chi tiết: thời gian, địa điểm (bản đồ), giá các hạng, chính sách → mua",
   "theo nhận diện sự kiện; trang mua vé trung tính rõ ràng",
   "display cho tên sự kiện, sans cho thông tin",
   "giá theo hạng vé, sơ đồ chỗ, phí dịch vụ hiện từ đầu, thêm vào lịch",
   "đếm ngược giả, phí ẩn"),
 "pets": ("Thú cưng", "mua đồ/dịch vụ hợp loài và tuổi, đặt lịch chăm sóc",
   "theo loài (chó, mèo) → sản phẩm/dịch vụ → đặt lịch spa/thú y → cửa hàng",
   "ấm, thân thiện, 1–2 màu bão hoà vừa",
   "sans tròn thân thiện",
   "lọc theo loài/tuổi/cân nặng, đặt lịch",
   "minh hoạ quá trẻ con cho dịch vụ thú y"),
 "gaming": ("Game", "xem game (trailer, ảnh), nền tảng, giá, tải/chơi",
   "trailer/ảnh lớn → nền tảng + giá + nút tải → tính năng → cấu hình yêu cầu → tin tức",
   "tối là quy ước; màu theo game; nhấn rõ cho nút tải",
   "display theo game, sans cho thông tin",
   "nền tảng, cấu hình, xếp hạng độ tuổi",
   "glow neon khắp nơi làm khó đọc, video tự phát có tiếng"),
 "sports-outdoor": ("Thể thao / dã ngoại", "sản phẩm theo hoạt động, thông số kỹ thuật, size",
   "theo hoạt động → sản phẩm → chi tiết: thông số, size, chất liệu, bảo hành → câu chuyện thương hiệu",
   "trung tính tự nhiên, ảnh ngoài trời là màu",
   "grotesk chắc",
   "bảng size, thông số kỹ thuật, so sánh",
   "ảnh stock"),
 "developer-tools": ("Công cụ cho lập trình viên", "thấy code ngay, tài liệu tốt, giá theo mức dùng",
   "giá trị + đoạn code/CLI → tính năng có code mẫu → tài liệu → giá → trạng thái hệ thống",
   "tối hoặc sáng trung tính, 1 nhấn; code có syntax highlight chuẩn",
   "sans + mono",
   "code copy được, tài liệu tìm kiếm được, changelog, status page",
   "glow, gradient chữ"),
}


def _host(u):
    return u.split("//", 1)[1].rstrip("/").removeprefix("www.")


def _load_measure():
    if not MEAS.exists():
        return {}
    return {r["url"]: r for r in csv.DictReader(open(MEAS, encoding="utf-8"))}


def _load_notes():
    if not NOTES.exists():
        return {}
    out = {}
    for line in NOTES.read_text(encoding="utf-8").splitlines():
        if line.strip():
            n = json.loads(line)
            if n.get("good") is not None:
                out[n["url"]] = n
    return out


def _pick(notes, key, limit, vn_first):
    """Lấy tối đa `limit` ghi chú, mỗi site một ý, ưu tiên xen kẽ site VN và quốc tế."""
    # "cookie che ..." là nhiễu lúc chụp, không phải bài học thiết kế
    pool = []
    for n in notes:
        texts = [t for t in n.get(key) or [] if "cookie" not in t.lower()]
        if texts:
            pool.append((n["url"], texts[0]))
    vn = [x for x in pool if x[0] in vn_first]
    intl = [x for x in pool if x[0] not in vn_first]
    res = []
    while (vn or intl) and len(res) < limit:
        for src in (vn, intl):
            if src and len(res) < limit:
                res.append(src.pop(0))
    return res


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
    seen = set()
    rows = [r for r in rows if not (r["url"] in seen or seen.add(r["url"]))]
    meas = _load_measure()
    notes = _load_notes()
    out = [HEAD.read_text(encoding="utf-8").replace("<!-- INDUSTRY-SECTIONS -->", "").rstrip(), ""]
    for i, (k, (name, need, frame, color, typ, must, avoid)) in enumerate(IND.items(), 1):
        refs = [r for r in rows if r["industry"] == k]
        if meas:
            refs = [r for r in refs if meas.get(r["url"], {}).get("status") == "ok"]
        out += [f"## IND-{i:02d} · {name} (`{k}`)",
                f"- **Người dùng cần:** {need}.",
                f"- **Khung trang:** {frame}.",
                f"- **Màu:** {color}.",
                f"- **Chữ:** {typ}.",
                f"- **Bắt buộc:** {must}.",
                f"- **Tránh:** {avoid}."]
        if refs:
            vn = {r["url"] for r in refs if r["locale"] == "vi"}
            ms = [meas[r["url"]] for r in refs if r["url"] in meas]
            if ms:
                dark = sum(m["dark"] == "1" for m in ms)
                grad = sum(float(m["gradient_area"] or 0) >= 0.05 for m in ms)
                out.append(f"- **Đo trên {len(ms)} site:** nền tối {dark}, gradient lớn (≥ 5% trang) {grad}.")
            items = [f"[{_host(r['url'])}]({r['url']}){' (VN)' if r['url'] in vn else ''}" for r in refs]
            out.append("- **Site tham khảo:** " + " · ".join(items))
            ns = [notes[r["url"]] for r in refs if r["url"] in notes]
            good = _pick(ns, "good", 4, vn)
            bad = _pick(ns, "avoid", 2, vn)
            if good:
                out.append("- **Học từ site thật:** " + " · ".join(f"{t} ({_host(u)})" for u, t in good) + ".")
            if bad:
                out.append("- **Lỗi gặp trên site thật:** " + " · ".join(f"{t} ({_host(u)})" for u, t in bad) + ".")
        out.append("")
    OUT.write_text("\n".join(out), encoding="utf-8")
    print("wrote", OUT, len(IND), "ngành")


if __name__ == "__main__":
    main()
