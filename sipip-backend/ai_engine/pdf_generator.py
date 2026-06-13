"""
PDF Report Generation Engine
Using ReportLab to create professional performance reports
"""
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer,
    HRFlowable, KeepTogether, PageBreak
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import io
from datetime import datetime


class PerformanceReportPDF:
    """PDF Report Generator for Performance Reports"""
    
    BRAND_COLOR = colors.HexColor('#6c63ff')
    ACCENT_COLOR = colors.HexColor('#00d4aa')
    DARK_BG = colors.HexColor('#16161f')
    LIGHT_BG = colors.HexColor('#f8f9fa')
    TEXT_MUTED = colors.HexColor('#6c757d')
    
    def __init__(self, title: str, subtitle: str = ''):
        self.title = title
        self.subtitle = subtitle
        self.buffer = io.BytesIO()
        self.doc = SimpleDocTemplate(
            self.buffer,
            pagesize=A4,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=1*inch,
            bottomMargin=0.75*inch
        )
        self.styles = getSampleStyleSheet()
        self.story = []
        self._add_header()
    
    def _add_header(self):
        """Add header section"""
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Title'],
            fontSize=22,
            textColor=self.BRAND_COLOR,
            spaceAfter=4,
            fontName='Helvetica-Bold'
        )
        sub_style = ParagraphStyle(
            'Subtitle',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=self.TEXT_MUTED,
            spaceAfter=16
        )
        meta_style = ParagraphStyle(
            'Meta',
            parent=self.styles['Normal'],
            fontSize=9,
            textColor=self.TEXT_MUTED
        )
        
        self.story.append(
            Paragraph("🧠 SIPIP — Stakeholder Intelligence Portal", meta_style)
        )
        self.story.append(Spacer(1, 6))
        self.story.append(Paragraph(self.title, title_style))
        if self.subtitle:
            self.story.append(Paragraph(self.subtitle, sub_style))
        self.story.append(
            Paragraph(
                f"Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}",
                meta_style
            )
        )
        self.story.append(
            HRFlowable(
                width='100%',
                thickness=2,
                color=self.BRAND_COLOR,
                spaceAfter=16
            )
        )
    
    def add_section(self, heading: str):
        """Add section heading"""
        h_style = ParagraphStyle(
            'SectionHead',
            parent=self.styles['Heading2'],
            fontSize=13,
            textColor=self.BRAND_COLOR,
            spaceBefore=14,
            spaceAfter=8,
            fontName='Helvetica-Bold'
        )
        self.story.append(Paragraph(heading, h_style))
    
    def add_paragraph(self, text: str):
        """Add paragraph"""
        p_style = ParagraphStyle(
            'BodyText',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#333333'),
            spaceAfter=12
        )
        self.story.append(Paragraph(text, p_style))
    
    def add_table(self, headers: list, rows: list, col_widths=None):
        """Add table"""
        data = [headers] + rows
        tbl = Table(data, colWidths=col_widths, repeatRows=1)
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), self.BRAND_COLOR),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [self.LIGHT_BG, colors.white]),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dee2e6')),
            ('ROWHEIGHT', (0, 0), (-1, -1), 24),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        self.story.append(tbl)
        self.story.append(Spacer(1, 12))
    
    def add_kpi_summary(self, kpis: list):
        """Add KPI summary table"""
        self.add_section("Key Performance Indicators")
        headers = ['Employee', 'Department', 'Q1', 'Q2', 'Q3', 'Q4', 'Average', 'Grade']
        rows = []
        for k in kpis:
            grade = 'A' if k['avg'] >= 85 else 'B' if k['avg'] >= 70 else 'C'
            rows.append([
                k['name'],
                k['dept'],
                f"{k['q1']}%",
                f"{k['q2']}%",
                f"{k['q3']}%",
                f"{k['q4']}%",
                f"{k['avg']}%",
                grade
            ])
        self.add_table(headers, rows)
    
    def add_page_break(self):
        """Add page break"""
        self.story.append(PageBreak())
    
    def build(self) -> bytes:
        """Build and return PDF bytes"""
        self.doc.build(self.story)
        return self.buffer.getvalue()


def generate_performance_report(employees_data, kpi_data, period='Q4 2024') -> bytes:
    """Generate performance report PDF"""
    pdf = PerformanceReportPDF(
        title=f"Employee Performance Report — {period}",
        subtitle="AI-Powered Analytics & KPI Assessment"
    )
    pdf.add_kpi_summary(kpi_data)
    pdf.add_page_break()
    
    pdf.add_section("Executive Summary")
    pdf.add_paragraph(
        "This report presents a comprehensive analysis of employee performance metrics "
        "across the organization for the specified period. The data includes KPI scores, "
        "attendance records, task completion rates, and AI-powered performance predictions."
    )
    
    return pdf.build()
