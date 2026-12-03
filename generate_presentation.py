from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.xmlchemy import OxmlElement
from docx import Document
from docx.shared import Inches as DI, Pt as DP, RGBColor as DR
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT=Path(__file__).resolve().parent
AS=ROOT/'presentation_assets'
PPT=ROOT/'Vu_Huan_Shop_Presentation.pptx'
DOC=ROOT/'Loi_Thuyet_Trinh_Vu_Huan_Shop.docx'
RED=RGBColor(210,35,46); DARK=RGBColor(22,23,27); INK=RGBColor(47,48,53)
MID=RGBColor(112,114,120); LIGHT=RGBColor(246,246,247); WHITE=RGBColor(255,255,255)
PINK=RGBColor(255,237,238); GRAY=RGBColor(220,221,224); GREEN=RGBColor(35,145,97)
FONT='Aptos'
W,H=13.333,7.5

data=[
('VŨ HUÂN SHOP','Commerce, made practical','Kính thưa Hội đồng, em xin giới thiệu đồ án Vũ Huân Shop, một nền tảng mua sắm trực tuyến dành cho thiết bị công nghệ. Chúng em xây dựng trải nghiệm khám phá sản phẩm, đặt hàng, thanh toán và một khu vực vận hành cho cửa hàng. Hôm nay em sẽ trình bày sản phẩm đang chạy, cấu trúc giải pháp và những kết quả kỹ thuật đã thực sự xác nhận.'),
('Một cửa hàng. Trọn hành trình số.','Từ khám phá sản phẩm đến vận hành đơn hàng','Vũ Huân Shop đưa các nhóm hàng như điện thoại, laptop, tablet, đồng hồ và phụ kiện vào một hành trình mua sắm thống nhất. Khách tìm sản phẩm, xem thông tin, thêm vào giỏ và gửi đơn. Cửa hàng tổ chức danh mục và tiếp nhận đơn qua công cụ quản trị. Website tại vuhuanshop.online đã được mở trong lúc chuẩn bị slide và các ảnh chụp tiếp theo là từ chính giao diện công khai.'),
('Bắt đầu từ trải nghiệm mua dễ hiểu','Chọn đúng thiết bị không nên là một mê cung','Sản phẩm công nghệ có nhiều thương hiệu, cấu hình và mức giá. Người mua cần lướt danh mục, thu hẹp lựa chọn rồi kiểm tra thông tin quan trọng. Phía cửa hàng cần nối catalog với giỏ, thanh toán và xử lý đơn. Vì vậy đề tài tập trung vào toàn bộ hành trình thương mại thay vì chỉ dựng một trang trưng bày.'),
('Một hành trình, hai góc nhìn','Khách hàng khám phá. Cửa hàng hoàn tất đơn.','Từ góc nhìn khách hàng, điểm khởi đầu là tìm kiếm hoặc danh mục, sau đó là trang chi tiết, giỏ và checkout. Từ góc nhìn cửa hàng, yêu cầu mới trở thành một đơn cần rà soát, cập nhật trạng thái và hỗ trợ sau mua. Hai góc nhìn cùng gặp nhau tại dữ liệu đơn hàng, nơi sản phẩm, người nhận, thanh toán và lịch sử xử lý được liên kết.'),
('Phạm vi sản phẩm','Phần mua sắm và phần vận hành cùng một hệ thống','Trong phạm vi xây dựng có catalog, tìm kiếm, lọc, so sánh, chi tiết sản phẩm, giỏ hàng, checkout, tài khoản, coupon, đánh giá và các khu vực quản trị. Luồng vận chuyển hãng thứ ba chưa được tích hợp để tự tạo vận đơn. Trạng thái hiện tại của từng phần được tách riêng ở phần kiểm thử để không đánh đồng việc có mã nguồn với việc đã nghiệm thu end-to-end.'),
('Từ trình duyệt đến dữ liệu','Một ứng dụng PHP nối giao diện với nghiệp vụ','Trình duyệt gửi yêu cầu đến index.php, điểm vào và bộ định tuyến của ứng dụng. Controller tiếp nhận nghiệp vụ, Model làm việc với dữ liệu, còn View trả giao diện HTML. PDO kết nối database. Một số luồng gọi dịch vụ ngoài: SMTP cho email và VNPay Sandbox cho thanh toán. Cấu hình hỗ trợ MySQL trên hosting và SQL Server trong phát triển, mỗi hệ có schema riêng.'),
('MVC, giải thích bằng một yêu cầu','“Thêm vào giỏ” đi qua ba lớp','Khi khách nhấn thêm vào giỏ, View gửi yêu cầu. Controller kiểm tra đầu vào và điều phối hành động. Model đọc hoặc cập nhật giỏ và sản phẩm trong database. Sau đó View hiển thị kết quả cho khách. MVC viết tắt của Model–View–Controller, giúp tách giao diện, xử lý yêu cầu và truy cập dữ liệu để code dễ tổ chức hơn.'),
('Dữ liệu bám theo nghiệp vụ','Đơn hàng là điểm giao nhau của các thực thể','Database lưu người dùng, vai trò, danh mục, thương hiệu, sản phẩm, giỏ hàng, đơn hàng, thanh toán, coupon và đánh giá. Một đơn có nhiều dòng chi tiết; sản phẩm thuộc danh mục và thương hiệu; người mua có thể có nhiều đơn. Schema MySQL và SQL Server có trong dự án. Migration SQL Server mới chưa được chạy trên database trong môi trường hiện tại.'),
('Dữ liệu quan hệ, không phải hộp tên','Các liên kết chính trong lược đồ bán hàng','ERD cho thấy khóa chính và khóa ngoại nối người dùng với đơn, đơn với chi tiết và thanh toán, sản phẩm với danh mục/thương hiệu, đồng thời nối đánh giá với khách và sản phẩm. Đơn hàng còn có lịch sử trạng thái; coupon nối với các lần sử dụng. Sơ đồ là lát cắt các bảng trong schema dự án, tập trung vào luồng mua và không thay toàn bộ từ điển dữ liệu.'),
('Bước vào Vũ Huân Shop','Trang chủ đưa danh mục và sản phẩm lên trước','Đây là ảnh chụp trực tiếp từ trang chủ công khai. Phần đầu trang gồm nhận diện, tìm kiếm và điều hướng danh mục; tiếp theo là banner, thông điệp dịch vụ, danh mục nổi bật và khu vực sản phẩm. Ảnh minh họa được chụp trong phiên làm việc này. Banner và nội dung khuyến mại hiển thị là nội dung của website tại thời điểm chụp, không phải lời xác nhận chương trình còn hiệu lực.'),
('Danh mục thành trải nghiệm khám phá','Một catalog có lọc, sắp xếp và sản phẩm trực quan','Ảnh chụp thật cho thấy danh mục bên trái, điều khiển sắp xếp và lưới sản phẩm. Người mua có thể duyệt các nhóm và nhận diện nhanh sản phẩm qua ảnh, tên, giá hiển thị và nút hành động. Từ source xác nhận có tìm kiếm, lọc, sắp xếp và so sánh. Dữ liệu số lượng trên trang thay đổi theo thời điểm, nên slide này tập trung vào giao diện thay vì coi con số là chỉ tiêu kinh doanh.'),
('Trang sản phẩm: thông tin rồi hành động','Thông số, giá và lựa chọn mua nằm cùng một màn hình','Ảnh giao diện công khai của iPhone 15 Pro Max minh họa cách kết hợp ảnh lớn, nhận diện sản phẩm, giá và khu vực thao tác mua. Trang còn trình bày thông tin giao hàng, trả góp và cam kết cửa hàng. Đây là ảnh chụp thời điểm chuẩn bị tài liệu; giá và tồn kho trên website có thể thay đổi, không nên dùng làm báo giá hay dữ liệu phân tích.'),
('Một màn hình, một lý do để tin','Cấu trúc trang chi tiết được áp dụng cho nhiều nhóm hàng','Trang MacBook Pro cho thấy cùng một cấu trúc thông tin được dùng cho thiết bị khác: ảnh sản phẩm, tên/cấu hình, giá, mô tả ngắn và hành động thêm giỏ hoặc mua ngay. Việc chụp thêm một laptop giúp minh họa tính nhất quán giữa danh mục điện thoại và máy tính. Giá hiển thị là nội dung ảnh chụp, không phải số liệu cố định của dự án.'),
('Từ lựa chọn đến giỏ hàng','Giỏ gom các mặt hàng trước bước xác nhận','Sau khi chọn sản phẩm, khách rà soát mặt hàng và số lượng trong giỏ rồi tiếp tục checkout. Bảng cart_items liên kết giỏ với sản phẩm và lưu số lượng, giá. Tại checkout, giá, coupon và dữ liệu quan trọng cần được máy chủ kiểm tra lại, thay vì tin trực tiếp vào giá gửi từ trình duyệt. Slide dùng sơ đồ nghiệp vụ và ảnh sản phẩm, không giả làm ảnh giao diện giỏ.'),
('Checkout kết nối khách với cửa hàng','Đặt đơn là một chuỗi xác thực và quyết định thanh toán','Khách gửi thông tin nhận hàng và phương thức thanh toán. Ứng dụng kiểm tra dữ liệu, tính tổng phía máy chủ, tạo đơn cùng các dòng chi tiết. Sau đó đơn đi vào hàng đợi xử lý của cửa hàng. Với COD, thanh toán khi nhận hàng; với VNPay, khách chuyển sang cổng sandbox. Luồng kết nối là trong source nhưng chưa chạy end-to-end với merchant/callback công khai.'),
('Thanh toán: xác nhận đúng nguồn','IPN chữ ký mới là tín hiệu xác nhận giao dịch','Luồng VNPay tạo yêu cầu có chữ ký, chuyển khách tới sandbox và nhận kết quả trả về. Trang return phục vụ hiển thị, không tự xác nhận đã thanh toán. IPN kiểm tra chữ ký, mã merchant, mã đơn/giao dịch và số tiền trước khi cập nhật. Chúng tôi đã chạy bộ test chữ ký giả lập bốn assertions, nhưng chưa thực hiện thanh toán Sandbox end-to-end.'),
('Tài khoản gắn khách với lịch sử','Hồ sơ, địa chỉ và đơn hàng ở cùng một hành trình','Lược đồ có users, user_addresses và orders; ứng dụng cung cấp các khu vực tài khoản và lịch sử đơn. Tài khoản giúp khách theo dõi giao dịch gắn với mình và dùng lại thông tin nhận hàng. Source làm nền cho trải nghiệm này; vận hành đăng nhập và dữ liệu thực cần được xác minh trong môi trường có database và email đã cấu hình.'),
('Bảo mật nằm trong luồng thao tác','Các lớp kiểm soát hỗ trợ giao dịch an toàn hơn','Source có các lớp kiểm soát như băm mật khẩu, truy vấn tham số hóa, escape đầu ra, phân quyền, CSRF cho hành động thay đổi dữ liệu và xác minh chữ ký thanh toán. Đây là những biện pháp kỹ thuật đã thấy trong mã, không phải tuyên bố đã vượt qua pentest. Kiểm tra bảo mật và kiểm thử trên môi trường thực vẫn thuộc các bước tiếp theo.'),
('Từ đơn mới đến đơn hoàn tất','Vòng đời có trạng thái và lịch sử xử lý','Đơn có thể đi từ pending sang confirmed, processing, shipping và delivered; các nhánh hủy hoặc yêu cầu trả hàng được thể hiện theo quy tắc hệ thống. order_status_history ghi trạng thái trước/sau và người thao tác. Luồng source cũng có kiểm tra bước chuyển. Chưa có tích hợp hãng vận chuyển, nên cập nhật vận chuyển không tự đồng bộ với đối tác ngoài.'),
('Quản trị sản phẩm và tồn kho','Catalog tốt bắt đầu từ dữ liệu quản trị tốt','Phía vận hành có các khu vực quản lý sản phẩm, danh mục, thương hiệu, hình ảnh, thông số và tồn kho. Lược đồ có products cùng các quan hệ danh mục, thương hiệu và ảnh. Có thay đổi source cho SKU/biến thể và tồn riêng; phần migration mới chưa áp dụng vào database hiện có. Vì vậy tính năng có trong mã và vận hành đã xác minh là hai trạng thái khác nhau.'),
('Sau mua hàng vẫn là trải nghiệm','Đánh giá nối sản phẩm với phản hồi khách hàng','Bảng reviews liên kết sản phẩm và người dùng, có trạng thái nội dung; tài liệu nghiệp vụ mô tả đánh giá sau khi nhận hàng và kiểm duyệt quản trị. Cấu trúc này giúp phản hồi gắn với sản phẩm, đồng thời để cửa hàng kiểm soát nội dung trước khi hiển thị. Chưa có dữ liệu đánh giá đủ để suy ra điểm hài lòng hoặc hiệu quả dịch vụ.'),
('Khuyến mãi là quy tắc, không chỉ là mã','Coupon cần được xác thực ngay tại checkout','Coupon có mã, loại và giá trị giảm, mức đơn tối thiểu, giới hạn lượt dùng, thời gian hiệu lực và trạng thái. Bảng coupon_uses ghi việc sử dụng theo đơn và người dùng. Khi áp dụng, backend cần đối chiếu điều kiện rồi mới tính giảm giá. Công cụ khuyến mại có trong phạm vi; chiến dịch thực tế và kết quả marketing chưa được đo lường.'),
('Vận hành có điểm nhìn tổng hợp','Dashboard và báo cáo dành cho đội cửa hàng','Source có dashboard quản trị và các controller cho đơn hàng, tài khoản, đánh giá, coupon, báo cáo cùng xuất dữ liệu. Vì chưa có ảnh chụp màn hình quản trị đã xác thực trong tài liệu cung cấp, slide trình bày sơ đồ các khu vực thay vì dựng giao diện giả. Không dùng dữ liệu minh họa để ngụ ý doanh thu hay số đơn thật.'),
('Đã kiểm tra gì?','Phân biệt kiểm tra cú pháp với kiểm thử nghiệp vụ','Các kết quả ghi nhận gồm PHP lint qua 198 tệp, node --check JavaScript chính và bốn assertions cho logic chữ ký VNPay giả lập. Đây là kiểm tra tĩnh/đơn vị hẹp, không phải kiểm thử toàn bộ website. Kết nối SQL Server thất bại nên chưa chạy migration hoặc tích hợp checkout. Thanh toán sandbox E2E, kiểm thử đồng thời, pentest và hiệu năng chưa thực hiện.'),
('Những gì dự án đã tạo ra','Một nền tảng bán hàng với luồng kỹ thuật rõ ràng','Thành quả là một website có giao diện cửa hàng công khai, danh mục và trang sản phẩm trực quan; source tổ chức MVC, schema cho MySQL và SQL Server, cùng nghiệp vụ giỏ, đơn, coupon và các công cụ quản trị. Luồng VNPay và biện pháp xác thực giao dịch có trong mã; một số kiểm tra tĩnh đã chạy. Ảnh thật giúp Hội đồng thấy sản phẩm, còn các phát biểu kỹ thuật được giữ đúng phạm vi bằng chứng.'),
('Tiếp theo: từ code sang xác minh vận hành','Staging → tích hợp → nghiệm thu','Bước tiếp theo là sao lưu và dựng môi trường staging đúng database engine, áp dụng migration trên bản sao, rồi chạy đăng nhập, checkout, tồn kho và callback sandbox end-to-end. Sau đó bổ sung kiểm thử đồng thời, bảo mật, hiệu năng và kiểm tra giao diện mobile. API vận chuyển chỉ nên tích hợp sau khi luồng đơn hàng hiện tại đã được nghiệm thu.'),
('Một nền tảng. Một lộ trình rõ.','Vũ Huân Shop — từ khám phá đến xử lý đơn hàng','Đồ án đã tạo được nền tảng thương mại điện tử với trải nghiệm cửa hàng, các luồng nghiệp vụ chính và kiến trúc MVC. Website công khai đã được chụp để minh họa giao diện thực; các kiểm tra kỹ thuật và phần chưa xác minh cũng được trình bày đúng phạm vi. Nhóm thực hiện gồm Vũ Văn Huân, Lò Anh Tuấn, Phạm Tùng Dương, Nguyễn Trí Sơn và Phạm Văn Dương. Em xin cảm ơn Hội đồng đã lắng nghe.'),
('Từ khám phá đến đơn hàng','Cảm ơn Hội đồng  •  Vũ Huân Shop','Một lần nữa, em xin cảm ơn Hội đồng và thầy cô đã theo dõi phần trình bày. Nhóm xin tiếp thu các góp ý để hoàn thiện sản phẩm, kiểm tra các luồng còn thiếu và chuẩn bị nghiệm thu trên môi trường phù hợp.'),
]
seconds=[30,35,35,40,35,40,35,35,40,35,35,35,30,35,40,40,40,35,35,35,35,30,35,40,35,40,40,25]

prs=Presentation(); prs.slide_width=Inches(W); prs.slide_height=Inches(H); blank=prs.slide_layouts[6]
def shape(sl,x,y,w,h,fill=None,line=None,kind=MSO_SHAPE.RECTANGLE):
    a=sl.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:a.fill.background
    else:a.fill.solid(); a.fill.fore_color.rgb=fill
    a.line.color.rgb=line if line else (fill if fill else WHITE); a.line.width=Pt(.35)
    return a
def tx(sl,x,y,w,h,t,size=16,color=INK,bold=False,align=None,font=FONT):
    a=sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); f=a.text_frame; f.clear(); f.word_wrap=True
    f.margin_left=Inches(.02); f.margin_right=Inches(.02); f.margin_top=Inches(.015); f.margin_bottom=Inches(.01)
    for i,line_ in enumerate(t.split('\n')):
        p=f.paragraphs[0] if i==0 else f.add_paragraph(); p.text=line_; p.font.name=font; p.font.size=Pt(size); p.font.color.rgb=color; p.font.bold=bold
        p.space_after=Pt(3)
        if align is not None:p.alignment=align
    return a
def ln(sl,x1,y1,x2,y2,color=GRAY,width=1.2,arrow=False):
    a=sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)); a.line.color.rgb=color; a.line.width=Pt(width)
    if arrow:
        end=OxmlElement('a:tailEnd');end.set('type','triangle');a._element.spPr.ln.append(end)
    return a
def base(i,title,sub,dark=False):
    sl=prs.slides.add_slide(blank); bg=DARK if dark else LIGHT; sl.background.fill.solid(); sl.background.fill.fore_color.rgb=bg
    fg=WHITE if dark else DARK; muted=RGBColor(190,190,194) if dark else MID
    shape(sl,0,0,.10,H,RED)
    tx(sl,.55,.25,11.9,.52,title,27,fg,True)
    tx(sl,.58,.83,11.7,.35,sub,13,muted)
    tx(sl,.58,7.13,7,.18,'VŨ HUÂN SHOP   •   THƯƠNG MẠI ĐIỆN TỬ',8,muted,True)
    tx(sl,12.1,7.04,.65,.22,f'{i:02d}',11,RED,True,PP_ALIGN.RIGHT)
    return sl
def card(sl,x,y,w,h,label,body,accent=RED,fill=WHITE,label_size=11,body_size=16):
    shape(sl,x,y,w,h,fill)
    shape(sl,x,y,.055,h,accent)
    tx(sl,x+.2,y+.12,w-.35,.24,label.upper(),label_size,accent,True)
    tx(sl,x+.2,y+.45,w-.35,h-.52,body,body_size,DARK if fill==WHITE else WHITE,True)
def pic(sl,name,x,y,w,h):
    path=AS/(name+'.png')
    if path.exists():
        return sl.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
def pill(sl,x,y,w,label,fill=RED,fg=WHITE):
    shape(sl,x,y,w,.34,fill,kind=MSO_SHAPE.ROUNDED_RECTANGLE); tx(sl,x+.06,y+.04,w-.12,.22,label,10,fg,True,PP_ALIGN.CENTER)
def node(sl,x,y,w,h,title,body,accent=RED):
    shape(sl,x,y,w,h,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE)
    shape(sl,x,y,.075,h,accent)
    tx(sl,x+.2,y+.12,w-.32,.3,title,15,DARK,True)
    tx(sl,x+.2,y+.52,w-.32,h-.58,body,11,MID)

for i,(title,sub,speech) in enumerate(data,1):
    if i in (1,28):
        s=prs.slides.add_slide(blank);s.background.fill.solid();s.background.fill.fore_color.rgb=DARK;shape(s,0,0,.1,H,RED)
        tx(s,.58,7.12,7,.18,'VŨ HUÂN SHOP   •   THƯƠNG MẠI ĐIỆN TỬ',8,RGBColor(185,185,190),True)
        tx(s,12.1,7.04,.65,.22,f'{i:02d}',11,RED,True,PP_ALIGN.RIGHT)
    else:
        s=base(i,title,sub)
    if i==1:
        # Full-bleed product and authentic site screenshot montage.
        pic(s,'home_clean',7.0,1.12,6.33,4.22)
        shape(s,6.85,1.12,.15,4.22,DARK)
        tx(s,.88,1.12,5.9,.35,'ĐỒ ÁN THƯƠNG MẠI ĐIỆN TỬ',14,RGBColor(241,166,171),True)
        tx(s,.82,2.02,6.2,1.5,'VŨ HUÂN\nSHOP',43,WHITE,True)
        tx(s,.9,4.0,5.6,.9,'Thiết bị công nghệ.\nMua sắm trực tuyến.',22,WHITE)
        pill(s,.9,5.44,1.95,'VŨHUANSHOP.ONLINE',RED)
        tx(s,.9,6.32,5.7,.4,'NHÓM ĐỒ ÁN  •  2026',11,RGBColor(190,190,194),True)
    elif i==2:
        pic(s,'home_clean',.65,1.35,8.0,5.25)
        card(s,9.0,1.65,3.55,1.08,'01  KHÁM PHÁ','Danh mục & tìm kiếm',RED)
        card(s,9.0,3.02,3.55,1.08,'02  CHỌN MUA','Chi tiết & giỏ hàng',DARK)
        card(s,9.0,4.39,3.55,1.08,'03  VẬN HÀNH','Đơn & quản trị',RED)
        pill(s,9.0,5.95,2.55,'LIVE SITE CAPTURE',DARK)
    elif i==3:
        pic(s,'phone_clean',7.3,1.75,5.45,3.63)
        tx(s,.9,1.5,5.6,.42,'THÁCH THỨC NGƯỜI MUA',12,RED,True)
        tx(s,.9,2.05,5.5,1.15,'Nhiều lựa chọn.\nÍt kiên nhẫn.',30,DARK,True)
        for j,(a,b) in enumerate([('01','Tìm đúng nhóm hàng'),('02','So sánh thông tin'),('03','Hoàn tất đơn')]):
            y=3.72+j*.78; pill(s,.9,y,.52,a,DARK); tx(s,1.6,y+.03,4.8,.32,b,17,INK,True)
    elif i==4:
        # dual-lane journey map
        shape(s,.85,1.55,11.8,4.65,WHITE)
        tx(s,1.05,1.78,1.5,.3,'KHÁCH',12,RED,True)
        tx(s,1.05,4.2,1.5,.3,'CỬA HÀNG',12,DARK,True)
        xs=[2.45,4.55,6.65,8.75,10.85]
        top=['Tìm kiếm','Chi tiết','Giỏ hàng','Thanh toán','Theo dõi']
        bot=['Catalog','Dữ liệu','Đơn mới','Xử lý','Hậu mãi']
        for x,a,b in zip(xs,top,bot):
            shape(s,x,2.22,1.45,.85,PINK,kind=MSO_SHAPE.ROUNDED_RECTANGLE); tx(s,x+.05,2.46,1.35,.3,a,13,DARK,True,PP_ALIGN.CENTER)
            shape(s,x,4.65,1.45,.85,LIGHT,kind=MSO_SHAPE.ROUNDED_RECTANGLE); tx(s,x+.05,4.9,1.35,.3,b,13,DARK,True,PP_ALIGN.CENTER)
        for x in xs[:-1]:ln(s,x+1.45,2.64,x+1.95,2.64,RED,2,True);ln(s,x+1.45,5.07,x+1.95,5.07,DARK,1.6,True)
        ln(s,3.16,3.07,3.16,4.57,GRAY);ln(s,7.36,3.07,7.36,4.57,RED,1.8);ln(s,9.46,3.07,9.46,4.57,GRAY)
    elif i==5:
        # horizontal scope rail
        for j,(a,b,p) in enumerate([('KHÁM PHÁ','Search • danh mục • so sánh','home_clean'),('CHỌN MUA','Chi tiết • giỏ • checkout','catalog_clean'),('VẬN HÀNH','Đơn • coupon • đánh giá',None)]):
            x=.75+j*4.18
            if p:pic(s,p,x,1.48,3.85,2.35)
            else:
                shape(s,x,1.48,3.85,2.35,DARK)
                for k,label in enumerate(['ĐƠN','COUPON','REVIEW']):
                    xx=x+.15+k*1.22;shape(s,xx,2.28,1.05,.66,RED if k==0 else RGBColor(55,56,61),kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,xx+.03,2.49,.99,.2,label,9,WHITE,True,PP_ALIGN.CENTER)
                    if k<2:ln(s,xx+1.05,2.61,xx+1.2,2.61,WHITE,1.2,True)
                tx(s,x+.15,3.35,3.55,.2,'SƠ ĐỒ NGHIỆP VỤ • KHÔNG PHẢI ẢNH UI',8,RGBColor(205,205,208),True,PP_ALIGN.CENTER)
            shape(s,x,3.86,3.85,.055,RED if j<2 else DARK); tx(s,x+.05,4.15,3.7,.3,a,13,RED if j<2 else DARK,True); tx(s,x+.05,4.58,3.65,.8,b,19,DARK,True)
        tx(s,.8,5.8,11.5,.5,'Ngoài phạm vi hiện tại: tạo vận đơn tự động qua API hãng giao hàng',13,MID)
    elif i==6:
        node(s,.75,2.55,2.25,1.3,'TRÌNH DUYỆT','HTML • CSS • JavaScript'); node(s,3.65,2.55,2.35,1.3,'ENTRY','index.php • Router',DARK); node(s,6.65,2.55,2.55,1.3,'PHP • MVC','Controller / Model / View'); node(s,9.85,1.72,2.55,1.15,'PDO • DB','MySQL / SQL Server',DARK); node(s,9.85,3.58,2.55,1.15,'TÍCH HỢP','SMTP • VNPay Sandbox',RED)
        for x1,x2 in [(3,3.65),(6,6.65),(9.2,9.85)]:ln(s,x1,3.2,x2,3.2,RED,2,True)
        ln(s,9.2,2.92,9.85,2.3,DARK); ln(s,9.2,3.45,9.85,4.12,DARK)
        tx(s,1.0,5.5,11,.5,'Cùng một ứng dụng; hai schema riêng theo database engine.',16,DARK,True,PP_ALIGN.CENTER)
    elif i==7:
        # Request trace
        labels=[('1','VIEW','Nút “Thêm giỏ”'),('2','CONTROLLER','Kiểm tra yêu cầu'),('3','MODEL','Đọc / ghi dữ liệu'),('4','VIEW','Phản hồi giao diện')]
        for j,(n,a,b) in enumerate(labels):
            x=.75+j*3.15; shape(s,x,2.35,2.65,2.0,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE); pill(s,x+.18,2.55,.48,n,RED); tx(s,x+.2,3.15,2.25,.3,a,13,DARK,True); tx(s,x+.2,3.62,2.25,.55,b,16,INK)
            if j<3:ln(s,x+2.67,3.35,x+3.1,3.35,RED,2.1)
        tx(s,1.0,5.25,11,.6,'Model  •  View  •  Controller',23,RED,True,PP_ALIGN.CENTER)
    elif i==8:
        # schema domains to ERD on next slide
        names=[('NGƯỜI','users • roles • addresses'),('CATALOG','products • categories • brands'),('MUA SẮM','carts • cart_items'),('GIAO DỊCH','orders • details • payments'),('TĂNG TRƯỞNG','coupons • reviews • history')]
        for j,(a,b) in enumerate(names):
            x=.7+j*2.52; y=2.25+(j%2)*.42; shape(s,x,y,2.2,1.4,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.14,y+.18,1.95,.25,a,12,RED if j%2==0 else DARK,True);tx(s,x+.14,y+.58,1.95,.68,b,13,INK,True)
        tx(s,1.05,5.3,11.1,.55,'MySQL schema  +  SQL Server schema',20,DARK,True,PP_ALIGN.CENTER)
    elif i==9:
        # Actual schema ER diagram with attributes and crow feet indicators
        tables={
            'users':(.55,1.55,2.0,['PK id','username','email','FK role_id']),
            'roles':(.55,4.25,2.0,['PK id','name']),
            'categories':(3.3,1.55,2.2,['PK id','FK parent_id','name','slug']),
            'brands':(3.3,4.25,2.2,['PK id','name','slug']),
            'products':(6.3,2.75,2.4,['PK id','FK category_id','FK brand_id','product_code','price_sale']),
            'orders':(9.5,1.45,2.25,['PK id','FK user_id','order_number','status','final_amount']),
            'order_details':(9.5,3.7,2.25,['PK id','FK order_id','FK product_id','quantity','subtotal']),
            'payments':(9.5,5.45,2.25,['PK id','FK order_id','amount','status'])}
        for name,(x,y,w,attrs) in tables.items():
            hh=.38+len(attrs)*.25; shape(s,x,y,w,hh,WHITE,kind=MSO_SHAPE.RECTANGLE); shape(s,x,y,w,.34,RED if name in ('orders','products') else DARK); tx(s,x+.08,y+.04,w-.16,.23,name.upper(),11,WHITE,True); tx(s,x+.1,y+.4,w-.2,hh-.43,'\n'.join(attrs),9,INK)
        # edges labels carry cardinality and FK context
        for x1,y1,x2,y2,label in [(2.55,2.35,3.3,2.35,'role 1:n user'),(5.5,2.35,6.3,3.15,'category 1:n'),(5.5,4.65,6.3,3.85,'brand 1:n'),(2.55,1.85,9.5,1.85,'user 1:n orders'),(8.7,3.3,9.5,3.95,'product 1:n details'),(10.6,3.2,10.6,3.7,'order 1:n details'),(10.6,4.95,10.6,5.45,'order 1:n payments')]:
            if label=='user 1:n orders':
                ln(s,1.55,1.55,1.55,1.45,RED,1.25);ln(s,1.55,1.45,10.62,1.45,RED,1.25);ln(s,10.62,1.45,10.62,1.45,RED,1.25)
                tx(s,5.15,1.22,2.55,.18,'users 1:n orders',8,MID,True,PP_ALIGN.CENTER)
            elif label=='role 1:n user':
                ln(s,1.55,2.93,1.55,4.25,RED,1.25);tx(s,1.72,3.44,1.55,.18,'roles 1:n users',8,MID,True)
            elif label=='category 1:n':
                ln(s,5.5,2.35,6.3,3.15,RED,1.25);tx(s,5.5,2.45,.8,.18,'1:n',8,MID,True)
            elif label=='brand 1:n':
                ln(s,5.5,4.65,6.3,4.15,RED,1.25);tx(s,5.55,4.38,.8,.18,'1:n',8,MID,True)
            elif label=='product 1:n details':
                ln(s,8.7,3.3,9.5,3.95,RED,1.25);tx(s,8.7,3.53,.8,.18,'product 1:n',8,MID,True)
            elif label=='order 1:n details':
                ln(s,10.62,3.08,10.62,3.7,RED,1.25);tx(s,10.78,3.22,.75,.35,'order 1:n',8,MID,True)
            elif label=='order 1:n payments':
                ln(s,11.75,2.7,12.0,2.7,RED,1.25);ln(s,12.0,2.7,12.0,6.1,RED,1.25);ln(s,12.0,6.1,11.75,6.1,RED,1.25);tx(s,11.78,4.15,.48,.72,'orders\n1:n\npayments',7,MID,True)
    elif i in (10,11,12,13):
        p={10:'home_clean',11:'catalog_clean',12:'phone_clean',13:'laptop_clean'}[i]
        left={10:'Trang chủ\ntrải nghiệm đầu tiên',11:'Danh mục\nthu hẹp lựa chọn',12:'Điện thoại\nđịnh giá rõ ràng',13:'Laptop\nđặc tả dễ quét'}[i]
        pic(s,p,.55,1.35,8.1,5.55)
        shape(s,8.95,1.55,3.7,4.95,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE)
        tx(s,9.25,1.92,3.1,.28,'LIVE WEBSITE',11,RED,True)
        tx(s,9.22,2.55,3.15,1.3,left,24,DARK,True)
        tx(s,9.25,4.25,3.0,1.2,{10:'Banner + danh mục\n+ sản phẩm nổi bật',11:'Lọc • sắp xếp\n• lưới sản phẩm',12:'Ảnh • giá • tồn\n• thêm giỏ',13:'Cấu hình • giá\n• mua ngay'}[i],16,INK)
        tx(s,9.25,5.88,3,.32,'Ảnh chụp: vuhuanshop.online',9,MID)
    elif i==14:
        pic(s,'phone_clean',8.0,1.78,4.6,3.07)
        # basket visual with line items
        shape(s,.78,1.72,6.2,4.5,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE)
        tx(s,1.15,2.02,5.4,.35,'GIỎ HÀNG  →  KIỂM TRA  →  XÁC NHẬN',14,DARK,True)
        for j,(a,b) in enumerate([('SẢN PHẨM','Giữ mặt hàng đã chọn'),('SỐ LƯỢNG','Rà soát số lượng'),('TỔNG TẠM TÍNH','Tính lại phía máy chủ')]):
            y=2.78+j*.87; pill(s,1.15,y,.55,f'0{j+1}',RED); tx(s,1.92,y,1.9,.25,a,11,RED,True);tx(s,3.85,y,2.55,.3,b,14,INK,True);ln(s,1.15,y+.52,6.52,y+.52,GRAY,.8)
    elif i==15:
        # Customer/admin swimlane
        shape(s,.7,1.45,12.0,4.95,WHITE)
        tx(s,.95,1.72,1.8,.3,'KHÁCH',12,RED,True);tx(s,.95,4.0,1.8,.3,'ỨNG DỤNG / SHOP',12,DARK,True)
        top=[('Thông tin\ngiao hàng',2.45),('Chọn\nthanh toán',5.0),('Xác nhận\nđặt hàng',7.55),('Theo dõi\ntrạng thái',10.1)]
        for label,x in top:
            shape(s,x,2.15,1.8,.92,PINK,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.08,2.38,1.65,.48,label,13,DARK,True,PP_ALIGN.CENTER)
        bot=[('Kiểm tra\nđầu vào',2.45),('Tính lại\ngiá / coupon',5.0),('Tạo order +\norder_details',7.55),('Quản trị\nxử lý đơn',10.1)]
        for label,x in bot:
            shape(s,x,4.45,1.8,.92,LIGHT,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.08,4.67,1.65,.48,label,13,DARK,True,PP_ALIGN.CENTER)
        for j,x in enumerate([2.45,5.0,7.55,10.1]):ln(s,x+.9,3.1,x+.9,4.42,RED,1.7)
        for x in [4.28,6.83,9.38]:ln(s,x,2.61,x+.68,2.61,RED,1.8)
    elif i==16:
        # VNPay sequence
        roles=[('KHÁCH',.8),('VŨ HUÂN SHOP',4.0),('VNPAY SANDBOX',8.1),('IPN',11.0)]
        for label,x in roles:shape(s,x,1.55,1.65,.58,DARK if x>7 else RED,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.06,1.72,1.52,.22,label,10,WHITE,True,PP_ALIGN.CENTER);ln(s,x+.82,2.15,x+.82,5.88,GRAY,1)
        seq=[(2.55,1.62,4.05,'Tạo yêu cầu có chữ ký'),(3.32,4.87,8.15,'Chuyển tới Sandbox'),(4.1,8.15,4.87,'Kết quả giao dịch'),(4.9,8.15,11.0,'IPN: xác minh chữ ký / đơn / tiền'),(5.55,11.0,4.87,'Cập nhật sau xác minh')]
        for y,x1,x2,label in seq:
            ln(s,x1,y,x2,y,RED,1.8,True);tx(s,min(x1,x2),y-.24,abs(x2-x1),.2,label,9,INK,True,PP_ALIGN.CENTER)
        pill(s,3.85,6.15,5.3,'RETURN URL HIỂN THỊ • KHÔNG TỰ XÁC NHẬN',DARK)
    elif i==17:
        # Customer account hub
        circle=shape(s,5.05,2.45,2.65,2.65,PINK,kind=MSO_SHAPE.OVAL);tx(s,5.45,3.27,1.8,.6,'KHÁCH\nHÀNG',16,RED,True,PP_ALIGN.CENTER)
        for a,b,x,y in [('HỒ SƠ','users',1.0,1.65),('ĐỊA CHỈ','user_addresses',1.0,4.5),('ĐƠN HÀNG','orders',9.65,1.65),('THIẾT BỊ','đăng nhập',9.65,4.5)]:
            shape(s,x,y,2.7,1.1,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.15,y+.15,2.4,.25,a,11,RED,True);tx(s,x+.15,y+.52,2.4,.35,b,15,DARK,True)
        for x,y,xx,yy in [(3.7,2.2,5.0,3.0),(3.7,5.0,5.0,4.5),(7.7,3.0,9.6,2.2),(7.7,4.5,9.6,5.0)]:ln(s,x,y,xx,yy,RED,1.5)
        tx(s,4.55,5.88,4,.28,'Hồ sơ • địa chỉ • lịch sử mua',11,MID,True,PP_ALIGN.CENTER)
    elif i==18:
        # layered security concentric stacks
        labels=[('GIAO DỊCH','IPN signature • đối chiếu đơn / tiền'),('REQUEST','CSRF • kiểm tra đầu vào • phân quyền'),('DỮ LIỆU','PDO parameters • escape output'),('TÀI KHOẢN','Password hashing • session flags')]
        for j,(a,b) in enumerate(labels):
            y=1.55+j*1.12; shape(s,1.05+j*.38,y,10.9-j*.76,.86,RED if j==0 else (DARK if j==3 else WHITE),kind=MSO_SHAPE.ROUNDED_RECTANGLE); fg=WHITE if j in (0,3) else DARK; tx(s,1.38+j*.38,y+.13,2.1,.24,a,11,RGBColor(245,173,177) if j==0 else RED,True);tx(s,3.55+j*.38,y+.12,7.7-j*.76,.33,b,15,fg,True)
        tx(s,1.1,6.32,11,.3,'Các biện pháp trong source; chưa thay thế pentest.',11,MID,False,PP_ALIGN.CENTER)
    elif i==19:
        # status timeline
        states=[('PENDING','Chờ xác nhận'),('CONFIRMED','Đã xác nhận'),('PROCESSING','Đang xử lý'),('SHIPPING','Đang giao'),('DELIVERED','Đã giao')]
        for j,(a,b) in enumerate(states):
            x=.82+j*2.55;shape(s,x,2.55,1.9,.7,RED if j<3 else DARK,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.05,2.77,1.8,.23,a,10,WHITE,True,PP_ALIGN.CENTER);tx(s,x-.05,3.5,2,.4,b,14,DARK,True,PP_ALIGN.CENTER)
            if j<4:ln(s,x+1.9,2.9,x+2.53,2.9,RED,2)
        shape(s,2.1,4.75,3.3,.78,PINK,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,2.25,4.98,3,.24,'NHÁNH: CANCELLED',12,RED,True,PP_ALIGN.CENTER)
        shape(s,7.75,4.75,3.8,.78,LIGHT,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,7.9,4.98,3.5,.24,'RETURN REQUEST → REFUND',12,DARK,True,PP_ALIGN.CENTER)
        ln(s,1.75,3.24,3.1,4.7,MID,1);ln(s,9.8,3.24,9.65,4.7,MID,1)
        tx(s,3.55,5.9,6,.3,'Lịch sử trạng thái • người thao tác • thời điểm',12,MID,True,PP_ALIGN.CENTER)
    elif i==20:
        # product data cards + variant branch
        pic(s,'catalog_clean',.65,2.08,5.0,3.33)
        labels=[('PRODUCT','Tên • giá • mô tả'),('CATEGORY / BRAND','Phân loại • thương hiệu'),('IMAGES / SPECS','Ảnh • thông số'),('VARIANT / SKU','Biến thể • tồn riêng')]
        for j,(a,b) in enumerate(labels):
            x=6.25+(j%2)*3.15; y=1.72+(j//2)*1.8;card(s,x,y,2.8,1.32,a,b,RED if j!=3 else DARK,WHITE,10,15)
        tx(s,6.4,5.55,5.7,.5,'SKU / migration mới: source có, DB chưa xác minh',11,MID)
    elif i==21:
        # review lifecycle
        stages=[('MUA HÀNG','Order'),('ĐÃ GIAO','Delivered'),('GỬI ĐÁNH GIÁ','Review'),('KIỂM DUYỆT','Moderation'),('HIỂN THỊ','Product')]
        for j,(a,b) in enumerate(stages):
            x=.78+j*2.55; shape(s,x,2.4,1.85,1.3,PINK if j<3 else LIGHT,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.08,2.67,1.7,.25,a,10,RED if j<3 else DARK,True,PP_ALIGN.CENTER);tx(s,x+.1,3.12,1.65,.28,b,14,DARK,True,PP_ALIGN.CENTER)
            if j<4:ln(s,x+1.85,3.05,x+2.5,3.05,RED,2)
        tx(s,1.15,4.55,11,.6,'reviews: user_id • product_id • order_id • rating • status',17,INK,True,PP_ALIGN.CENTER)
        tx(s,1.15,5.25,11,.35,'Quy tắc sau giao hàng theo nghiệp vụ; chưa có dữ liệu đánh giá để báo cáo xu hướng.',11,MID,False,PP_ALIGN.CENTER)
    elif i==22:
        # coupon rule stack
        pic(s,'catalog_clean',7.65,2.08,4.95,3.30)
        tx(s,.9,1.58,5.9,.3,'MÃ GIẢM GIÁ  →  QUYẾT ĐỊNH  →  ĐƠN',13,RED,True)
        rules=[('01','Mã còn hiệu lực'),('02','Đủ giá trị đơn tối thiểu'),('03','Còn lượt sử dụng'),('04','Ghi coupon_uses theo đơn')]
        for j,(n,t) in enumerate(rules):
            y=2.22+j*.85;pill(s,.92,y,.55,n,RED if j<3 else DARK);tx(s,1.7,y+.04,5.2,.3,t,16,DARK,True)
    elif i==23:
        # admin information architecture, expressly not screenshot
        center=shape(s,5.15,2.55,2.75,1.3,DARK,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,5.35,2.95,2.35,.35,'QUẢN TRỊ',18,WHITE,True,PP_ALIGN.CENTER)
        labels=[('DASHBOARD',.9,1.65),('SẢN PHẨM',.9,4.75),('ĐƠN HÀNG',9.65,1.65),('KHÁCH / REVIEW',9.65,4.75),('COUPON / BANNER',5.15,4.8)]
        for a,x,y in labels:shape(s,x,y,2.65,.85,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.1,y+.27,2.45,.3,a,12,RED,True,PP_ALIGN.CENTER);ln(s,6.52,3.2,x+1.32,y+.42,GRAY,1.3)
        pill(s,3.5,6.18,6.4,'SƠ ĐỒ KHU VỰC • KHÔNG PHẢI ẢNH UI ADMIN',DARK)
    elif i==24:
        # three large testing signals and pending track
        metrics=[('198','PHP FILES','lint cú pháp qua'),('PASS','JS CHECK','node --check'),('4','ASSERTIONS','VNPay signature')]
        for j,(a,b,c) in enumerate(metrics):
            x=.85+j*4.08;shape(s,x,1.75,3.55,2.05,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.25,2.02,3,.62,a,34,RED if j!=1 else GREEN,True);tx(s,x+.27,2.83,3,.24,b,11,DARK,True);tx(s,x+.27,3.2,3,.32,c,13,MID)
        tx(s,.98,4.45,2.7,.3,'CHƯA CHẠY END-TO-END',12,DARK,True)
        unmet=['SQL migration','Checkout / tồn kho','VNPay sandbox','Pentest / hiệu năng']
        for j,t in enumerate(unmet):
            x=.95+j*3.05;shape(s,x,5.0,2.7,.68,PINK,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.08,5.2,2.54,.25,t,12,RED,True,PP_ALIGN.CENTER)
    elif i==25:
        # product results mosaic: authentic screenshots + tags
        pic(s,'home_clean',.75,1.6,3.85,2.57);pic(s,'catalog_clean',4.75,1.6,3.85,2.57);pic(s,'phone_clean',8.75,1.6,3.85,2.57)
        for x,label in [(.75,'TRANG CHỦ'),(4.75,'DANH MỤC'),(8.75,'CHI TIẾT')]:pill(s,x,4.32,1.4,label,RED)
        tx(s,.85,5.05,11.5,.38,'Một sản phẩm thật qua ba điểm chạm: khám phá → lựa chọn → hành động mua.',18,DARK,True)
        tx(s,.85,5.75,10,.24,'Ảnh website công khai • chụp trong phiên làm tài liệu',9,MID)
    elif i==26:
        # staged roadmap
        steps=[('01','STAGING','Backup + migration đúng engine'),('02','INTEGRATION','Checkout • tồn kho • callback'),('03','QUALITY','Security • performance • mobile'),('04','EXTEND','Carrier API sau nghiệm thu')]
        for j,(n,a,b) in enumerate(steps):
            x=.8+j*3.1;shape(s,x,2.0,2.55,2.5,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE);pill(s,x+.18,2.2,.52,n,RED if j<2 else DARK);tx(s,x+.18,2.95,2.18,.34,a,13,DARK,True);tx(s,x+.18,3.53,2.16,.7,b,14,MID)
            if j<3:ln(s,x+2.55,3.25,x+3.02,3.25,RED,2)
        tx(s,1,5.3,11,.55,'Ưu tiên đầu tiên: bản sao database và kiểm thử luồng đơn hoàn chỉnh.',15,RED,True,PP_ALIGN.CENTER)
    elif i==27:
        anchors=[('TRẢI NGHIỆM','Website công khai đã chụp',.85,1.75),('NGHIỆP VỤ','Luồng mua & quản trị',6.95,1.75),('KỸ THUẬT','MVC • database • VNPay',.85,4.1),('KIỂM CHỨNG','Lint • JS • chữ ký test',6.95,4.1)]
        center=shape(s,5.17,2.75,2.8,1.25,RED,kind=MSO_SHAPE.OVAL);tx(s,5.48,3.1,2.15,.45,'VŨ HUÂN\nSHOP',15,WHITE,True,PP_ALIGN.CENTER)
        for a,b,x,y in anchors:
            shape(s,x,y,4.1,1.05,WHITE,kind=MSO_SHAPE.ROUNDED_RECTANGLE);tx(s,x+.2,y+.14,3.65,.24,a,11,RED,True);tx(s,x+.2,y+.49,3.6,.3,b,14,DARK,True);ln(s,6.55,3.37,x+2.05,y+.52,GRAY,1.2)
        tx(s,1.0,5.7,11.2,.36,'Nền tảng đã có • kiểm tra đã phân định • lộ trình nghiệm thu rõ',12,MID,True,PP_ALIGN.CENTER)
    elif i==28:
        # Closing statement without repetitive cover imagery.
        tx(s,.85,1.25,5.7,.35,'CẢM ƠN HỘI ĐỒNG',14,RGBColor(239,165,170),True)
        tx(s,.82,2.0,11.8,.9,title.upper(),34,WHITE,True)
        shape(s,.9,3.25,11.55,.045,RGBColor(72,72,78))
        tx(s,.9,3.75,5.4,.65,'Một cửa hàng số.\nMột lộ trình vận hành rõ ràng.',20,WHITE,True)
        tx(s,7.15,3.75,5.0,.85,'Vũ Văn Huân  •  Lò Anh Tuấn\nPhạm Tùng Dương  •  Nguyễn Trí Sơn\nPhạm Văn Dương',12,RGBColor(213,213,216))
        pill(s,.9,5.55,2.35,'TRÂN TRỌNG CẢM ƠN',RED)
    # speaker notes stored in PowerPoint, not displayed as slide content
    s.notes_slide.notes_text_frame.text=f'Lời thuyết trình ({seconds[i-1]} giây):\n{speech}'

prs.core_properties.title='Vũ Huân Shop | Thương mại điện tử'
prs.core_properties.subject='Bảo vệ đồ án • 28 slide'
prs.core_properties.author='Nhóm đồ án Vũ Huân Shop'
prs.save(PPT)

# Rebuild the Word narration to match the exact slide sequence and titles.
doc=Document(); sec=doc.sections[0];sec.top_margin=DI(.68);sec.bottom_margin=DI(.65);sec.left_margin=DI(.83);sec.right_margin=DI(.83)
styles=doc.styles
styles['Normal'].font.name=FONT;styles['Normal']._element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia',FONT);styles['Normal'].font.size=DP(11);styles['Normal'].font.color.rgb=DR(45,46,50)
for sty,size in [('Title',32),('Heading 1',19),('Heading 2',13)]:styles[sty].font.name=FONT;styles[sty]._element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia',FONT);styles[sty].font.size=DP(size)
styles['Heading 1'].font.color.rgb=DR(210,35,46)
p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_before=DP(85);r=p.add_run('VŨ HUÂN SHOP');r.bold=True;r.font.size=DP(34);r.font.color.rgb=DR(210,35,46)
p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=p.add_run('LỜI THUYẾT TRÌNH BẢO VỆ ĐỒ ÁN');r.bold=True;r.font.size=DP(20)
p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.add_run('28 slide  •  khoảng 16 phút 40 giây  •  đồng bộ PowerPoint').font.size=DP(13)
doc.add_page_break();doc.add_heading('Gợi ý trình bày',level=1);doc.add_paragraph('Lời thoại được viết theo văn nói, để diễn giải hình ảnh và luồng nghiệp vụ thay vì đọc lại chữ trên slide. Thời lượng từng slide là ước tính; có thể rút gọn khi cần demo. Các ảnh giao diện trong PowerPoint được chụp trực tiếp từ vuhuanshop.online trong phiên chuẩn bị tài liệu. Không sử dụng ảnh giao diện giả cho khu vực quản trị.')
for i,(title,sub,speech) in enumerate(data,1):
    p=doc.add_paragraph();p.paragraph_format.space_before=DP(8);p.paragraph_format.space_after=DP(0);p.paragraph_format.keep_with_next=True;r=p.add_run(f'SLIDE {i:02d}  |  {seconds[i-1]} giây');r.bold=True;r.font.size=DP(10);r.font.color.rgb=DR(210,35,46)
    doc.add_heading(title,level=1)
    p=doc.add_paragraph();p.paragraph_format.space_after=DP(3);r=p.add_run(sub);r.italic=True;r.font.size=DP(10);r.font.color.rgb=DR(112,114,120)
    p=doc.add_paragraph(speech);p.paragraph_format.line_spacing=1.15;p.paragraph_format.space_after=DP(6)
for sec in doc.sections:
    f=sec.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=f.add_run('VŨ HUÂN SHOP  •  LỜI THUYẾT TRÌNH');r.font.size=DP(9);r.font.color.rgb=DR(125,126,130)
doc.core_properties.title='Lời thuyết trình bảo vệ đồ án Vũ Huân Shop';doc.core_properties.author='Nhóm đồ án Vũ Huân Shop';doc.save(DOC)
print('Generated',PPT.name,len(prs.slides),'slides;',DOC.name,'scripts;',sum(seconds),'seconds')
