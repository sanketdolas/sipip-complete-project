"""
Excel Report Generation Engine
Using OpenPyXL to create professional Excel reports with charts
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.utils import get_column_letter
import io
from datetime import datetime


class PerformanceExcelReport:
    """Excel Report Generator for KPI and Performance Data"""
    
    BRAND_COLOR = '6C63FF'
    ACCENT_COLOR = '00D4AA'
    HEADER_FILL = PatternFill(start_color=BRAND_COLOR, end_color=BRAND_COLOR, fill_type='solid')
    HEADER_FONT = Font(bold=True, color='FFFFFF', size=11)
    
    def __init__(self, title: str = 'Performance Report'):
        self.title = title
        self.wb = Workbook()
        self.ws = self.wb.active
        self.ws.title = 'Summary'
        self.row = 1
    
    def add_title(self, title: str):
        """Add report title"""
        cell = self.ws.cell(row=self.row, column=1)
        cell.value = title
        cell.font = Font(bold=True, size=14, color=self.BRAND_COLOR)
        self.ws.merge_cells(f'A{self.row}:D{self.row}')
        self.row += 1
        
        # Add metadata
        meta_cell = self.ws.cell(row=self.row, column=1)
        meta_cell.value = f"Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}"
        meta_cell.font = Font(italic=True, size=9)
        self.row += 2
    
    def add_kpi_table(self, headers: list, rows: list):
        """Add KPI table"""
        # Headers
        for col_idx, header in enumerate(headers, 1):
            cell = self.ws.cell(row=self.row, column=col_idx)
            cell.value = header
            cell.fill = self.HEADER_FILL
            cell.font = self.HEADER_FONT
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        self.row += 1
        
        # Data rows
        for row_data in rows:
            for col_idx, value in enumerate(row_data, 1):
                cell = self.ws.cell(row=self.row, column=col_idx)
                cell.value = value
                cell.alignment = Alignment(horizontal='center')
                cell.border = Border(
                    bottom=Side(style='thin', color='CCCCCC')
                )
            self.row += 1
        
        self.row += 1
    
    def add_chart(self, chart_type: str, data_range: str, title: str):
        """Add chart"""
        if chart_type == 'bar':
            chart = BarChart()
            chart.type = 'col'
        elif chart_type == 'line':
            chart = LineChart()
        elif chart_type == 'pie':
            chart = PieChart()
        else:
            return
        
        chart.title = title
        chart.style = 10
        
        data = Reference(self.ws, min_col=2, min_row=1, max_row=len(data_range))
        chart.add_data(data, titles_from_data=True)
        self.ws.add_chart(chart, f'A{self.row}')
        self.row += 15
    
    def adjust_columns(self):
        """Auto-adjust column widths"""
        for column in self.ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            self.ws.column_dimensions[column_letter].width = adjusted_width
    
    def save(self) -> bytes:
        """Save to bytes"""
        self.adjust_columns()
        output = io.BytesIO()
        self.wb.save(output)
        output.seek(0)
        return output.getvalue()


def generate_kpi_excel(title: str = None, kpi_data: list = None) -> bytes:
    """Generate KPI Excel report"""
    report = PerformanceExcelReport(title or 'KPI Performance Report')
    report.add_title(title or 'KPI Performance Report')
    
    headers = [
        'Employee', 'Department', 'Q1', 'Q2', 'Q3', 'Q4',
        'Average', 'Targets Met', 'Targets', 'Performance Grade'
    ]
    
    rows = []
    if kpi_data:
        for k in kpi_data:
            grade = 'A' if k['avg'] >= 85 else 'B' if k['avg'] >= 70 else 'C'
            rows.append([
                k['name'],
                k['dept'],
                k['q1'],
                k['q2'],
                k['q3'],
                k['q4'],
                k['avg'],
                k['targets_met'],
                k['targets'],
                grade
            ])
    
    report.add_kpi_table(headers, rows)
    return report.save()


def generate_attendance_excel(attendance_data: list) -> bytes:
    """Generate attendance Excel report"""
    report = PerformanceExcelReport('Attendance Report')
    report.add_title('Attendance Summary Report')
    
    headers = ['Employee', 'Department', 'Total Days', 'Present Days', 'Attendance Rate %']
    rows = []
    
    if attendance_data:
        for att in attendance_data:
            rows.append([
                att['employee'],
                att['department'],
                att['total_days'],
                att['present_days'],
                f"{att['attendance_rate']:.1f}%"
            ])
    
    report.add_kpi_table(headers, rows)
    return report.save()
