"""Photorealistic A4 Landscape PDF certificate generator for Energy Academy UZ.

Composites high-resolution 2K photorealistic certificate templates (featuring the
3D metallic gold shield logo, 3D embossed gold circular seal, and geometric tech
circuit-board frame) with crisp bundled Unicode typography (Caladea Bold serif +
Liberation Sans), the signature tech bracket divider, Founder attribution, and a
vector-sharp scannable QR verification code + date.

Supports:
  - 4 official specialization courses (Standart 70-89% & Imtiyozli 90-100%):
      1. Issiqlik energetikasi  (EA-2027-T...)
      2. Quyosh energetikasi    (EA-2027-S...)
      3. Elektr energetikasi    (EA-2027-E...)
      4. Energiya auditi        (EA-2027-A...)
  - 5th Master Academic Certificate (EA-2027-M..., Standart & Imtiyozli)
"""

from __future__ import annotations

import io
from datetime import datetime
from pathlib import Path

from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

_BASE_DIR = Path(__file__).resolve().parent.parent  # backend/app
_CERT_ASSETS_DIR = _BASE_DIR / "assets" / "certificates"
_FONT_ASSETS_DIR = _BASE_DIR / "assets" / "fonts"

_FONTS_REGISTERED = False


def _register_fonts() -> tuple[str, str, str]:
    """Register bundled Unicode fonts (full Uzbek o‘, g‘, •, № coverage)."""
    global _FONTS_REGISTERED

    reg_candidates = [
        _FONT_ASSETS_DIR / "LiberationSans-Regular.ttf",
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ]
    bold_candidates = [
        _FONT_ASSETS_DIR / "LiberationSans-Bold.ttf",
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ]
    serif_candidates = [
        _FONT_ASSETS_DIR / "Caladea-Bold.ttf",
        Path("/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"),
    ]

    reg_path = next((p for p in reg_candidates if p.exists()), None)
    bold_path = next((p for p in bold_candidates if p.exists()), None)
    serif_path = next((p for p in serif_candidates if p.exists()), None)

    if reg_path and bold_path and serif_path:
        if not _FONTS_REGISTERED:
            pdfmetrics.registerFont(TTFont("EA-Sans", str(reg_path)))
            pdfmetrics.registerFont(TTFont("EA-Sans-Bold", str(bold_path)))
            pdfmetrics.registerFont(TTFont("EA-Serif-Bold", str(serif_path)))
            _FONTS_REGISTERED = True
        return "EA-Sans", "EA-Sans-Bold", "EA-Serif-Bold"

    return "Helvetica", "Helvetica-Bold", "Times-Bold"


def _draw_vector_qr(
    c: canvas.Canvas,
    target_url: str,
    x: float,
    y: float,
    size: float,
    is_master: bool,
) -> None:
    """Draw a vector-sharp scannable QR code directly onto the PDF canvas."""
    c.saveState()
    pad = 4.5
    if is_master:
        c.setFillColor(colors.white)
        c.roundRect(x - pad, y - pad, size + 2 * pad, size + 2 * pad, 4.0, stroke=0, fill=1)
    else:
        c.setFillColor(colors.white)
        c.rect(x - 2.0, y - 2.0, size + 4.0, size + 4.0, stroke=0, fill=1)

    qr_widget = QrCodeWidget(
        target_url,
        barLevel="M",
        barFillColor=colors.HexColor("#0A192F"),
        barBorder=0,
    )
    bounds = qr_widget.getBounds()
    bw = bounds[2] - bounds[0]
    bh = bounds[3] - bounds[1]
    d = Drawing(
        size,
        size,
        transform=[size / bw, 0, 0, size / bh, -bounds[0] * size / bw, -bounds[1] * size / bh],
    )
    d.add(qr_widget)
    renderPDF.draw(d, c, x, y)
    c.restoreState()


def _draw_tracked_centred_string(
    c: canvas.Canvas,
    cx: float,
    y: float,
    text: str,
    font_name: str,
    font_size: float,
    char_space: float = 0.0,
) -> None:
    """Draw horizontally centered text with isolated letter-spacing (no state leak)."""
    base_width = pdfmetrics.stringWidth(text, font_name, font_size)
    total_width = base_width + max(0, len(text) - 1) * char_space
    c.saveState()
    tx = c.beginText(cx - total_width / 2.0, y)
    tx.setFont(font_name, font_size)
    tx.setCharSpace(char_space)
    tx.textOut(text)
    c.drawText(tx)
    c.restoreState()


def _draw_tech_divider(
    c: canvas.Canvas,
    cx: float,
    y: float,
    is_master: bool,
    is_distinction: bool,
) -> None:
    """Draw the sleek geometric tech bracket divider matching the approved template."""
    if is_master:
        line_color = colors.HexColor("#C9A44B")
        accent_color = colors.HexColor("#E5C469")
    elif is_distinction:
        line_color = colors.HexColor("#C59B38")
        accent_color = colors.HexColor("#D4AF37")
    else:
        line_color = colors.HexColor("#B8CDE0")
        accent_color = colors.HexColor("#B8CDE0")

    half_w = 218.0
    step_x = 178.0
    drop = 5.0

    c.saveState()
    c.setStrokeColor(line_color)
    c.setLineWidth(1.0)
    c.line(cx - half_w, y, cx + half_w, y)

    p = c.beginPath()
    p.moveTo(cx - step_x - 10, y)
    p.lineTo(cx - step_x, y - drop)
    p.lineTo(cx + step_x, y - drop)
    p.lineTo(cx + step_x + 10, y)
    c.drawPath(p, stroke=1, fill=0)

    c.setFillColor(accent_color)
    trap = c.beginPath()
    trap.moveTo(cx - 28, y - drop)
    trap.lineTo(cx + 28, y - drop)
    trap.lineTo(cx + 22, y - drop - 4.2)
    trap.lineTo(cx - 22, y - drop - 4.2)
    trap.close()
    c.drawPath(trap, stroke=0, fill=1)
    c.restoreState()


def _select_background_path(is_master: bool, is_distinction: bool) -> Path | None:
    """Return the matching photorealistic 2K background template path."""
    if is_master:
        filename = "bg_master.jpg"
    elif is_distinction:
        filename = "bg_distinction.jpg"
    else:
        filename = "bg_standard.jpg"
    path = _CERT_ASSETS_DIR / filename
    return path if path.exists() else None


def generate_certificate_pdf_bytes(
    *,
    serial_number: str,
    recipient_name: str,
    course_title_uz: str,
    score_pct: float,
    is_distinction: bool,
    is_master: bool,
    issued_at: datetime,
    qr_target_url: str,
) -> bytes:
    """Render an official A4 landscape photorealistic PDF certificate."""
    font_reg, font_bold, font_serif = _register_fonts()
    page_w, page_h = landscape(A4)  # 841.89 x 595.28 pt
    cx = page_w / 2.0

    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(page_w, page_h))
    c.setTitle(f"Energy Academy UZ — {serial_number}")
    c.setAuthor("Bekmurodov Nurmuhammad • Energy Academy UZ")

    # 1. Full-bleed photorealistic 2K template background (with logo, seal & circuit frame)
    bg_path = _select_background_path(is_master=is_master, is_distinction=is_distinction)
    if bg_path is not None:
        c.drawImage(
            ImageReader(str(bg_path)),
            0,
            0,
            width=page_w,
            height=page_h,
            preserveAspectRatio=False,
        )
    else:
        c.setFillColor(colors.HexColor("#08162C") if is_master else colors.HexColor("#F5F9FD"))
        c.rect(0, 0, page_w, page_h, stroke=0, fill=1)

    # 2. Palette matched strictly to the approved template
    navy = colors.HexColor("#0C2340")
    royal = colors.HexColor("#1C4E8E")
    slate = colors.HexColor("#3D4E63")
    body_dark = colors.HexColor("#162436")
    gold_rich = colors.HexColor("#A97A18")
    gold_bright = colors.HexColor("#F2D27A")
    gold_soft = colors.HexColor("#D8B868")
    ivory = colors.HexColor("#EEF3F9")

    # 3. Main Heading & Subtitle
    if is_master:
        c.setFillColor(gold_bright)
        _draw_tracked_centred_string(
            c, cx, page_h - 202, "AKADEMIK SERTIFIKAT", font_bold, 34, char_space=1.1
        )
        sub_en = (
            "MASTER CERTIFICATE OF EXCELLENCE"
            if is_distinction
            else "MASTER CERTIFICATE OF COMPLETION"
        )
        c.setFillColor(gold_soft)
        _draw_tracked_centred_string(
            c, cx, page_h - 226, sub_en, font_reg, 12.8, char_space=1.4
        )
    else:
        c.setFillColor(navy)
        _draw_tracked_centred_string(
            c, cx, page_h - 204, "SERTIFIKAT", font_bold, 44, char_space=1.5
        )
        if is_distinction:
            c.setFillColor(gold_rich)
            _draw_tracked_centred_string(
                c,
                cx,
                page_h - 229,
                "CERTIFICATE OF EXCELLENCE",
                font_bold,
                13.5,
                char_space=1.3,
            )
        else:
            c.setFillColor(slate)
            _draw_tracked_centred_string(
                c,
                cx,
                page_h - 229,
                "CERTIFICATE OF COMPLETION",
                font_reg,
                13.5,
                char_space=1.1,
            )

    # 4. Recipient Intro & Serif Bold Name
    c.setFillColor(ivory if is_master else body_dark)
    c.setFont(font_reg, 13.8)
    c.drawCentredString(
        cx,
        page_h - 266,
        "Ushbu sertifikat quyidagi ishtirokchiga taqdim etiladi:",
    )

    c.setFillColor(gold_bright if is_master else navy)
    if len(recipient_name) <= 22:
        name_size = 44
    elif len(recipient_name) <= 30:
        name_size = 36
    else:
        name_size = 28
    c.setFont(font_serif, name_size)
    c.drawCentredString(cx, page_h - 322, recipient_name)

    # 5. Sleek Geometric Tech Horizontal Divider
    _draw_tech_divider(
        c,
        cx,
        page_h - 344,
        is_master=is_master,
        is_distinction=is_distinction,
    )

    # 6. Course Title, Completion Text & Score/Serial Line
    score_rounded = (
        int(round(score_pct))
        if abs(score_pct - round(score_pct)) < 0.05
        else round(score_pct, 1)
    )
    distinction_suffix = " (Imtiyozli)" if is_distinction else ""

    if is_master:
        c.setFillColor(gold_bright)
        c.setFont(font_bold, 20.0)
        c.drawCentredString(
            cx,
            page_h - 384,
            "Energetika muhandisligi — To‘liq Akademik Dastur",
        )

        c.setFillColor(ivory)
        c.setFont(font_reg, 12.2)
        c.drawCentredString(
            cx,
            page_h - 409,
            "Issiqlik energetikasi, Quyosh energetikasi, Elektr energetikasi va Energiya auditi",
        )
        second_line = (
            "kurslarini a’lo darajada o‘zlashtirgani va yakuniy sinovlardan muvaffaqiyatli o‘tgani uchun"
            if is_distinction
            else "kurslarini to‘liq o‘zlashtirgani va yakuniy sinovlardan muvaffaqiyatli o‘tgani uchun"
        )
        c.drawCentredString(cx, page_h - 427, second_line)

        c.setFillColor(gold_bright)
        c.setFont(font_bold, 14.2)
        c.drawCentredString(
            cx,
            page_h - 456,
            f"O‘rtacha natija: {score_rounded}%{distinction_suffix}  •  № {serial_number}",
        )
    else:
        c.setFillColor(royal)
        c.setFont(font_bold, 22.5)
        c.drawCentredString(cx, page_h - 386, course_title_uz)

        c.setFillColor(body_dark)
        c.setFont(font_reg, 13.0)
        body_line = (
            "mutaxassislik kursini a’lo darajada o‘zlashtirgani va yakuniy sinovdan muvaffaqiyatli o‘tgani uchun"
            if is_distinction
            else "mutaxassislik kursini o‘zlashtirgani va yakuniy sinovdan muvaffaqiyatli o‘tgani uchun"
        )
        c.drawCentredString(cx, page_h - 413, body_line)

        c.setFillColor(gold_rich if is_distinction else navy)
        c.setFont(font_bold, 14.5)
        c.drawCentredString(
            cx,
            page_h - 441,
            f"Natija: {score_rounded}%{distinction_suffix}  •  № {serial_number}",
        )

    # 7. Bottom-left: Founder block (NO signature)
    c.setFillColor(ivory if is_master else navy)
    c.setFont(font_bold, 13.5)
    c.drawString(82, 92, "Bekmurodov Nurmuhammad")
    c.setFillColor(gold_soft if is_master else body_dark)
    c.setFont(font_reg, 12.2)
    c.drawString(82, 72, "Asoschi • Energy Academy UZ")

    # 8. Bottom-right: ONLY vector-sharp square QR code + ONLY date directly beneath
    qr_size = 76.0
    qr_x = page_w - 86.0 - qr_size
    qr_y = 82.0
    _draw_vector_qr(c, qr_target_url, qr_x, qr_y, qr_size, is_master=is_master)

    date_str = issued_at.strftime("%d.%m.%Y")
    c.setFillColor(ivory if is_master else body_dark)
    c.setFont(font_reg, 10.8)
    c.drawCentredString(qr_x + qr_size / 2.0, qr_y - 17.0, date_str)

    c.showPage()
    c.save()
    buf.seek(0)
    return buf.read()


def generate_certificate_png_bytes(
    *,
    serial_number: str,
    recipient_name: str,
    course_title_uz: str,
    score_pct: float,
    is_distinction: bool,
    is_master: bool,
    issued_at: datetime,
    qr_target_url: str,
    dpi: int = 200,
) -> bytes:
    """Render the exact official certificate directly to a crisp PNG image (for QR scan viewing)."""
    import fitz  # PyMuPDF

    pdf_bytes = generate_certificate_pdf_bytes(
        serial_number=serial_number,
        recipient_name=recipient_name,
        course_title_uz=course_title_uz,
        score_pct=score_pct,
        is_distinction=is_distinction,
        is_master=is_master,
        issued_at=issued_at,
        qr_target_url=qr_target_url,
    )
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    try:
        pix = doc[0].get_pixmap(dpi=dpi, alpha=False)
        return pix.tobytes("png")
    finally:
        doc.close()
