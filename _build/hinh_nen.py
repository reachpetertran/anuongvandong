# Hình lớn bấm được cho trang chủ từng site (hệ "Nền"). Chỉ SVG + CSS, không JS (vài site chặn mọi script).
# Mỗi phần của hình là một <a> tới mục thật của site; nhãn chữ nằm trong hình.
INK = '#1f2a48'

CSS = '''
/* Hình lớn bấm được ở trang chủ (09/12/2026) */
.hinh-lon{margin:1.2rem 0 1.8rem;border:var(--vien) solid var(--c-line);border-radius:var(--bo-lon);box-shadow:0 var(--bong) 0 var(--c-line);background:var(--m2);padding:1rem 1rem .6rem}
.hinh-lon svg{display:block;width:100%;height:auto;max-height:440px}
.hinh-lon a .k{transition:transform .2s;transform-box:fill-box;transform-origin:50% 100%}
.hinh-lon a:hover .k,.hinh-lon a:focus-visible .k{transform:translateY(-8px)}
.hinh-lon a:focus-visible{outline:none}
.hinh-lon a:focus-visible .k>*:first-child{stroke:var(--coral-500)}
.hinh-lon text{font-family:var(--f-title);font-weight:800;fill:#1f2a48;pointer-events:none}
.hinh-lon figcaption{font-size:.9rem;color:var(--c-muted);margin:.4rem .2rem 0}
'''

def _a(href, label, inner):
    return f'<a href="{href}" aria-label="{label}"><g class="k">{inner}</g></a>'

def _fig(viewbox, body, cap, label):
    return (f'<figure class="hinh-lon"><svg viewBox="{viewbox}" role="group" aria-label="{label}">{body}</svg>'
            f'<figcaption>{cap}</figcaption></figure>')

def tamhonkhoe():
    # Chồng đá thiền: đá to ở dưới là chỗ bắt đầu
    da = [('/giao-thoa/', 'Giao thoa', 300, 330, 150, 40, '#cdbfe6'),
          ('/khe/', 'Các truyền thống', 300, 252, 128, 36, '#e6dcf5'),
          ('/khoa-hoc/', 'Khóa học', 300, 180, 104, 32, '#d8cdec'),
          ('/than-the/', 'Thân thể', 300, 116, 82, 28, '#efe4fb'),
          ('/nguon-va-ban-quyen/', 'Nguồn', 300, 62, 58, 24, '#ffffff')]
    body = f'<ellipse cx="300" cy="378" rx="190" ry="12" fill="{INK}" opacity=".12"/>'
    for href, t, cx, cy, rx, ry, c in da:
        fs = 22 if rx > 70 else 18
        body += _a(href, t, f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                            f'<text x="{cx}" y="{cy+7}" text-anchor="middle" font-size="{fs}">{t}</text>')
    return _fig('0 0 600 400', body, 'Năm hòn đá, năm phần của trang. Bấm một hòn để vào. Mới đến thì bắt đầu từ hòn dưới cùng: Giao thoa.',
                'Chồng đá: Giao thoa, Các truyền thống, Khóa học, Thân thể, Nguồn')

def anuongvandong():
    # Cửa tủ lạnh với năm tờ giấy dán nam châm
    giay = [('/an-uong/dia-an/', 'Ăn uống', 'Đĩa ăn', 40, 70, -4, '#fff1c2'),
            ('/van-dong/phut-van-dong/', 'Vận động', 'Phút vận động', 230, 56, 3, '#e2f4d6'),
            ('/ngu-nghi/gio-ngu/', 'Ngủ và nghỉ', 'Giờ ngủ', 400, 72, -2, '#eef6fa'),
            ('/tho/tho-cham/', 'Thở', 'Thở chậm', 130, 230, 2, '#fde3e9'),
            ('/thien/thien-10-phut/', 'Thiền chánh niệm', 'Thiền 10 phút', 330, 236, -3, '#efe4fb')]
    body = (f'<rect x="10" y="10" width="580" height="380" rx="26" fill="#f4f7f9" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="560" y="120" width="12" height="120" rx="6" fill="{INK}"/>')
    for href, t, sub, x, y, r, c in giay:
        w = 150
        body += _a(href, t, f'<g transform="rotate({r} {x+w/2} {y+60})"><rect x="{x}" y="{y}" width="{w}" height="120" rx="6" fill="{c}" stroke="{INK}" stroke-width="3.5"/>'
                            f'<circle cx="{x+w/2}" cy="{y+6}" r="13" fill="#4c9a2a" stroke="{INK}" stroke-width="3"/>'
                            f'<text x="{x+w/2}" y="{y+62}" text-anchor="middle" font-size="{22 if len(t)<12 else 17}">{t}</text>'
                            f'<text x="{x+w/2}" y="{y+92}" text-anchor="middle" font-size="15" font-weight="600">{sub}</text></g>')
    return _fig('0 0 600 400', body, 'Cửa tủ lạnh của nhà mình: năm tờ giấy là năm trụ. Bấm một tờ để đọc bài đầu tiên của trụ đó.',
                'Năm trụ: Ăn uống, Vận động, Ngủ và nghỉ, Thở, Thiền chánh niệm')

def kynanglamviec():
    # Cầu thang nghề nghiệp bảy bậc
    bac = [('N1', 'Học sinh'), ('N2', 'Sinh viên'), ('N3', 'Mới đi làm'), ('N4', 'Chuyên gia'),
           ('N5', 'Trưởng nhóm'), ('N6', 'Lãnh đạo'), ('N7', 'Khởi nghiệp')]
    mau = ['#ffe9d3', '#ffd9b0', '#ffc98d', '#fdb86a', '#f9a64a', '#f39433', '#f08a24']
    body = f'<line x1="10" y1="392" x2="690" y2="392" stroke="{INK}" stroke-width="4"/>'
    for i, (n, t) in enumerate(bac):
        x, w = 14 + i * 96, 92; h = 116 + i * 38; y = 390 - h
        body += _a(f'lo-trinh/{n.lower()}/', f'{n}: {t}',
                   f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{mau[i]}" stroke="{INK}" stroke-width="4"/>'
                   f'<text x="{x+w/2}" y="{y+36}" text-anchor="middle" font-size="30">{n}</text>'
                   + ''.join(f'<text x="{x+w/2}" y="{y+64+j*22}" text-anchor="middle" font-size="19">{d}</text>' for j, d in enumerate(t.split(' ', 1))))
    return _fig('0 0 700 400', body, 'Bảy bậc nghề nghiệp, từ học sinh đến người khởi nghiệp. Bấm vào bậc của bạn để xem lộ trình.',
                'Cầu thang bảy bậc N1 đến N7')

def kinhdoanhnho():
    # Mặt tiền quán nhỏ, bốn biển treo
    bien = [('lo-trinh/', 'Lộ trình', '#12a08a'), ('chu-de/', 'Chủ đề', '#f5b700'),
            ('nganh-nghe/', 'Ngành nghề', '#e8506e'), ('bai/', 'Tất cả bài', '#4fa3d1')]
    soc = ''.join(f'<path d="M{30+i*60} 40h60l-8 50h-44z" fill="{"#12a08a" if i%2==0 else "#ffffff"}" stroke="{INK}" stroke-width="4"/>' for i in range(9))
    body = (f'<rect x="40" y="90" width="520" height="290" fill="#ffffff" stroke="{INK}" stroke-width="5"/>{soc}'
            f'<rect x="240" y="250" width="120" height="130" fill="#d3f2ec" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="340" cy="318" r="6" fill="{INK}"/>'
            f'<rect x="70" y="250" width="140" height="90" fill="#eef6fa" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="390" y="250" width="140" height="90" fill="#eef6fa" stroke="{INK}" stroke-width="4"/>')
    for i, (href, t, c) in enumerate(bien):
        x = 62 + i * 124
        body += _a(href, t, f'<line x1="{x+20}" y1="100" x2="{x+20}" y2="128" stroke="{INK}" stroke-width="3"/>'
                            f'<line x1="{x+92}" y1="100" x2="{x+92}" y2="128" stroke="{INK}" stroke-width="3"/>'
                            f'<rect x="{x}" y="128" width="112" height="62" rx="10" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                            f'<text x="{x+56}" y="166" text-anchor="middle" font-size="{20 if len(t)<10 else 17}" fill="#1f2a48">{t}</text>')
    return _fig('0 0 600 400', body, 'Quán nhỏ của bạn: mỗi biển treo là một lối vào. Mới bắt đầu thì chọn "Lộ trình".',
                'Mặt tiền quán với bốn biển: Lộ trình, Chủ đề, Ngành nghề, Tất cả bài')

def trachnhiemxahoi():
    # Bảng an toàn: biển tam giác vàng và ba tấm hỏi đường
    bang = [('nhom/', 'Tôi là ai?'), ('tinh-huong/', 'Tôi gặp chuyện gì?'), ('danh-ba/', 'Gọi ai?')]
    body = (f'<rect x="270" y="150" width="14" height="240" fill="{INK}"/>'
            f'<path d="M277 18 380 196H174z" fill="#f5b700" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="270" y="80" width="14" height="66" rx="6" fill="{INK}"/><circle cx="277" cy="170" r="9" fill="{INK}"/>')
    for i, (href, t) in enumerate(bang):
        y = 214 + i * 60; x = 300 if i % 2 == 0 else 34
        body += _a(href, t, f'<rect x="{x}" y="{y}" width="230" height="48" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
                            f'<text x="{x+115}" y="{y+32}" text-anchor="middle" font-size="21">{t}</text>')
    return _fig('0 0 560 400', body, 'Ba câu hỏi, ba lối vào. Đang gặp nguy hiểm thì gọi ngay số ở dải hồng đầu trang.',
                'Biển an toàn và ba bảng: Tôi là ai, Tôi gặp chuyện gì, Gọi ai')

def tienganhcanban():
    # Khối chữ cái gỗ: mỗi khối một lộ trình
    khoi = [('/kids/', 'K', 'Trẻ em', '#4fa3d1'), ('/ielts/', 'I', 'IELTS', '#12a08a'),
            ('/jess/', 'S', 'Luyện nói', '#e8506e'), ('/viet-nam/', 'V', 'Một ngày ở VN', '#f5b700')]
    body = f'<line x1="10" y1="330" x2="650" y2="330" stroke="{INK}" stroke-width="4"/>'
    for i, (href, ch, t, c) in enumerate(khoi):
        x = 22 + i * 158; y = 150 - (i % 2) * 30
        body += _a(href, t, f'<rect x="{x}" y="{y}" width="140" height="{330-y}" rx="16" fill="{c}" stroke="{INK}" stroke-width="5"/>'
                            f'<rect x="{x+22}" y="{y+20}" width="96" height="96" rx="12" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
                            f'<text x="{x+70}" y="{y+92}" text-anchor="middle" font-size="64">{ch}</text>'
                            f'<text x="{x+70}" y="{365}" text-anchor="middle" font-size="{21 if len(t)<10 else 17}">{t}</text>')
    return _fig('0 0 660 380', body, 'Bốn khối chữ, bốn lộ trình. Bấm một khối để bắt đầu.',
                'Khối chữ: Trẻ em, IELTS, Luyện nói, Một ngày ở Việt Nam')
