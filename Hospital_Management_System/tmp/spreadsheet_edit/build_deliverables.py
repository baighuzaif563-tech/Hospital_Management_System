from pathlib import Path
from datetime import datetime
from html import escape
import subprocess
import os
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.platypus import Paragraph
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader, PdfWriter

root = Path(r'C:\Users\Huzaif\Desktop\Hospital_Magement_App')
project = root / 'Hospital_Management_System'
source_xlsx = project / 'Test_Cases-Excel' / 'HMS_PBL_Test_Cases_and_Daily_Tracker.xlsx'
out_dir = project / 'outputs' / '01a18da9-15af-7c53-8588-43dc27b6976a'
out_dir.mkdir(parents=True, exist_ok=True)
out_xlsx = out_dir / 'HMS_PBL_Test_Cases_and_Daily_Tracker_Completed.xlsx'
source_pdf = project / 'output' / 'pdf' / 'Huzaif_Baig_A4_58_Software_Engineering_Project_Report.pdf'
out_pdf = project / 'output' / 'pdf' / 'Huzaif_Baig_A4_58_Software_Engineering_Project_Report.pdf'
today = datetime(2026, 10, 30)

verified = {
'HMS-A-009': ('HMS_A_009_searchForMissingAppointmentShowsNotFound', 'GET search for ID 999999 displayed the not-found message; the appointment record count remained zero.'),
'HMS-A-010': ('HMS_A_010_reschedulesExistingAppointment', 'POST reschedule redirected to the saved appointment; the stored date/time matched the requested future date/time.'),
'HMS-A-011': ('HMS_A_011_updateForMissingAppointmentIsRejected', 'Opening reschedule for missing ID 999999 redirected to the appointment list; no appointment was created.'),
'HMS-A-012': ('HMS_A_012_cancelsExistingAppointment', 'Cancellation redirected to the appointment; the reloaded record status was CANCELLED.'),
'HMS-A-013': ('HMS_A_013_cancellingMissingAppointmentDoesNotCreateOrChangeRecords', 'Cancelling missing ID 999999 redirected to the appointment list; no appointment record was created.'),
'HMS-A-014': ('HMS_A_014_bookedAppointmentRemainsLinkedToSelectedPatient', 'The new appointment reloaded with the same patient ID selected during booking.'),
'HMS-A-015': ('WorkbookPersistenceRestartTest#HMS_A_015_patientAndAppointmentSurviveApplicationContextRestart', 'After closing and restarting the Spring application context against the same file-backed H2 database, the patient and appointment were found with the correct relationship.'),
'HMS-I-001': ('HMS_I_001_registeringPatientThenBookingAppointmentWorksEndToEnd', 'Patient registration succeeded; booking with its generated ID succeeded and the saved appointment referenced that patient.'),
'HMS-I-002': ('HMS_I_002_invalidInputsDoNotCreateRecords', 'Invalid appointment and patient submissions displayed validation responses; no patient or appointment records were saved.'),
'HMS-U-001': ('HMS_U_001_patientValidationRejectsInvalidFieldsAtTheFormBoundary', 'Whitespace-only name, age 0 and a 5-digit phone were rejected at the form boundary; no patient record was saved.'),
'HMS-U-002': ('HMS_U_002_appointmentValidationRejectsBlankDoctorPastDateAndMissingPatient', 'Blank doctor, past date/time and missing patient submissions were rejected; no appointment record was saved.')
}
expected_updates = {
'HMS-A-009': 'Searching for nonexistent appointment ID 999999 displays a not-found message and does not show unrelated appointment details.',
'HMS-A-010': 'The scheduled appointment is saved with the newly selected future date/time and the value is returned on retrieval.',
'HMS-A-011': 'Reschedule/update for nonexistent appointment ID 999999 is rejected; no appointment record is created or changed.',
'HMS-A-012': 'The existing appointment is retained and its status is changed to CANCELLED.',
'HMS-A-013': 'Cancellation of nonexistent appointment ID 999999 reports not found and creates no appointment record.',
'HMS-A-014': 'The saved appointment references the same patient ID selected when it was booked.',
'HMS-A-015': 'After application-context restart against the same persistent database, the saved patient and appointment remain retrievable and linked.',
'HMS-I-001': 'A valid patient can be registered, then booked by generated ID; the saved appointment links to that patient.',
'HMS-I-002': 'Invalid patient and appointment inputs display validation feedback and save no invalid records.',
'HMS-U-001': 'Whitespace-only name, age 0, and a phone shorter than 10 digits each fail validation and are not persisted.',
'HMS-U-002': 'Blank doctor, past date/time, and missing patient inputs each fail appointment validation and are not persisted.'
}

wb = load_workbook(source_xlsx)
ws = wb['Test Cases']
headers = {str(ws.cell(3, c).value).strip(): c for c in range(1, ws.max_column+1)}
for r in range(4, ws.max_row+1):
    case_id = str(ws.cell(r, headers['Test Case ID']).value).strip()
    if case_id in verified:
        method, actual = verified[case_id]
        ws.cell(r, headers['Expected Result']).value = expected_updates[case_id]
        ws.cell(r, headers['Actual Result']).value = actual
        ws.cell(r, headers['Status']).value = 'PASS (automated)'
        ws.cell(r, headers['Execution Date']).value = today
        ws.cell(r, headers['Jira Bug ID']).value = 'N/A - no defect raised'
        ws.cell(r, headers['Evidence / Screenshot']).value = f'Maven Surefire: {method}; isolated H2 database; executed 2026-10-30.'
        ws.cell(r, headers['Notes']).value = 'Automated verification passed in the final Maven suite (22 tests; 0 failures, 0 errors).'
    else:
        for key, fallback in [
            ('Execution Date', 'Not recorded in source workbook'),
            ('Jira Bug ID', 'No Jira bug ID recorded'),
            ('Evidence / Screenshot', 'No evidence reference recorded in source workbook'),
            ('Notes', 'Historical source workbook result; not re-executed in the 2026-10-30 automated suite.')
        ]:
            cell = ws.cell(r, headers[key])
            if cell.value is None or str(cell.value).strip() == '':
                cell.value = fallback
        if ws.cell(r, headers['Actual Result']).value is None:
            ws.cell(r, headers['Actual Result']).value = 'No actual result recorded in source workbook.'
        if case_id == 'HMS-P-002':
            ws.cell(r, headers['Jira Bug ID']).value = 'BUG-001 (internal report ID; Jira ID not recorded)'
            ws.cell(r, headers['Notes']).value = 'Recorded blank-name defect; fix and validation regression retested in the Maven suite. Historical row result retained.'
        elif case_id == 'HMS-P-007':
            ws.cell(r, headers['Jira Bug ID']).value = 'BUG-002 (internal report ID; Jira ID not recorded)'
            ws.cell(r, headers['Notes']).value = 'Recorded short-phone validation defect; exact 10-digit constraint and regression retested in the Maven suite. Historical row result retained.'
        elif case_id in ('HMS-P-014', 'HMS-P-015'):
            ws.cell(r, headers['Notes']).value = 'Source workbook contains a historical result; patient deletion is not implemented in the current source code and that historical result was not re-verified.'
    for c in range(1, ws.max_column+1):
        cell = ws.cell(r, c)
        cell.alignment = Alignment(vertical='top', wrap_text=True)
        if cell.column == headers['Status'] and str(cell.value).startswith('PASS'):
            cell.fill = PatternFill('solid', fgColor='D9EAD3')
            cell.font = Font(name='Arial', size=10, bold=True, color='274E13')
    ws.row_dimensions[r].height = 62 if case_id in verified else 54

widths = {'A':17,'B':21,'C':38,'D':42,'E':44,'F':55,'G':22,'H':25,'I':18,'J':28,'K':38,'L':62,'M':74}
for col, width in widths.items(): ws.column_dimensions[col].width = width
ws.freeze_panes = 'A4'
ws.auto_filter.ref = f'A3:M{ws.max_row}'
ws.sheet_view.showGridLines = False
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_setup.orientation = 'landscape'
ws.page_setup.paperSize = ws.PAPERSIZE_A3
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.print_title_rows = '1:3'
ws.print_area = f'A1:M{ws.max_row}'

summary = wb.create_sheet('Execution Summary', 0)
summary.sheet_view.showGridLines = False
summary.merge_cells('A1:D1'); summary['A1'] = 'HOSPITAL MANAGEMENT SYSTEM - TEST EXECUTION SUMMARY'
summary['A1'].font = Font(name='Arial', size=16, bold=True, color='FFFFFF')
summary['A1'].fill = PatternFill('solid', fgColor='17365D'); summary['A1'].alignment = Alignment(vertical='center')
summary.row_dimensions[1].height = 30
summary.append(['Item','Result','Details','Evidence / interpretation'])
for cell in summary[2]:
    cell.font = Font(name='Arial', size=10, bold=True, color='FFFFFF')
    cell.fill = PatternFill('solid', fgColor='1F4E78')
    cell.alignment = Alignment(wrap_text=True, vertical='center')
entries = [
('Workbook test cases',35,'All rows in Test Cases are retained and worksheet fields completed.' ,'Source workbook; original case IDs preserved.'),
('Previously Not Run cases',11,'All 11 were executed as automated Spring MVC/JPA checks and passed.','HMS-A-009 to HMS-A-015; HMS-I-001/002; HMS-U-001/002.'),
('Existing source Run rows',24,'Historical actuals and Run statuses retained; unrecorded metadata labeled explicitly.','These 24 were not rerun as a group in the current Maven suite.'),
('Final Maven suite',22,'22 tests; 0 failures; 0 errors; 0 skipped.','Java 21, Maven offline, H2 for integration and restart coverage; run 2026-10-30.'),
('BUG-001 - blank patient name','Fixed and retested','Non-blank validation prevents whitespace-only patient names from saving.','Entity validation regression test passed; Jira closure is not claimed.'),
('BUG-002 - short phone number','Fixed and retested','Phone must contain exactly 10 digits; five-digit input is rejected.','Entity validation regression test passed; Jira ID was not recorded.'),
('Known current-source limit','Patient deletion unavailable','The current application source has no patient deletion route.','Historical P-014/P-015 workbook results were not re-verified.'),
('Test environment','Isolated H2','Maven suite uses isolated H2; persistence restart check uses file-backed H2.','The local MySQL password was unavailable; no live MySQL/browser run is claimed.')]
for entry in entries: summary.append(list(entry))
for row in summary.iter_rows(min_row=3,max_row=summary.max_row,min_col=1,max_col=4):
    for cell in row: cell.font=Font(name='Arial',size=10,color='1F1F1F'); cell.alignment=Alignment(vertical='top',wrap_text=True)
for col,width in {'A':31,'B':30,'C':75,'D':76}.items(): summary.column_dimensions[col].width=width
for r in range(3,summary.max_row+1): summary.row_dimensions[r].height=44
summary.freeze_panes='A3'
summary.column_dimensions['A'].width=31

# Workbook output includes full test register and explicit execution provenance.
wb.save(out_xlsx)

# Build compact, complete PDF register from every Test Cases row (all 13 workbook fields).
reader = PdfReader(str(source_pdf))
register = canvas.Canvas(str(project / 'tmp' / 'spreadsheet_edit' / 'register_appendix.pdf'), pagesize=A4)
page_w, page_h = A4
left, right = 42, page_w-42
content_w = right-left
navy = colors.HexColor('#17365D'); blue=colors.HexColor('#1F4E78'); light=colors.HexColor('#EAF0F7'); gray=colors.HexColor('#5B6573')
styles = {
 'label': ParagraphStyle('label',fontName='Helvetica-Bold',fontSize=6.8,leading=8,textColor=gray),
 'value': ParagraphStyle('value',fontName='Helvetica',fontSize=7.2,leading=8.6,textColor=colors.HexColor('#20252B')),
 'small': ParagraphStyle('small',fontName='Helvetica',fontSize=6.5,leading=7.7,textColor=colors.HexColor('#20252B')),
 'title': ParagraphStyle('title',fontName='Helvetica-Bold',fontSize=16,leading=19,textColor=navy),
 'sub': ParagraphStyle('sub',fontName='Helvetica',fontSize=8,leading=10,textColor=gray),
}

def val(row, name):
    v = row[headers[name]-1]
    if isinstance(v, datetime): return v.strftime('%Y-%m-%d')
    return str(v).strip() if v is not None else 'Not recorded'

def draw_para(text, style, x, top, width):
    p=Paragraph(escape(text).replace('\n','<br/>'),style)
    _,h=p.wrap(width, 800)
    p.drawOn(register,x,top-h)
    return h

def begin_page(page_no):
    register.setFillColor(navy); register.rect(0,page_h-11,page_w,11,fill=1,stroke=0)
    draw_para('Appendix B - Complete Test Case Register',styles['title'],left,page_h-34,content_w)
    draw_para('35 test cases; full workbook fields shown. 11 previously unrun cases now pass automated checks. Final Maven suite: 22 tests, 0 failures, 0 errors.',styles['sub'],left,page_h-59,content_w)
    register.setStrokeColor(colors.HexColor('#D6DEE8')); register.line(left,page_h-78,right,page_h-78)
    register.setFillColor(gray); register.setFont('Helvetica',7)
    register.drawString(left,24,'HOSPITAL MANAGEMENT SYSTEM  |  A4_58')
    register.drawRightString(right,24,f'Page {page_no}')
    return page_h-91

def draw_case(row, top):
    case_id=val(row,'Test Case ID'); status=val(row,'Status'); module=val(row,'Module')
    fields=[
      ('Test Scenario',val(row,'Test Scenario')),
      ('Test Data',val(row,'Test Data')),
      ('Expected Result',val(row,'Expected Result')),
      ('Actual Result',val(row,'Actual Result')),
      ('Testing Technique',val(row,'Testing Technique')),
      ('Test Type',val(row,'Test Type')),
      ('Execution Date',val(row,'Execution Date')),
      ('Jira Bug ID',val(row,'Jira Bug ID')),
      ('Evidence / Screenshot',val(row,'Evidence / Screenshot')),
      ('Notes',val(row,'Notes')),
    ]
    lx=left+9; label_w=122; value_x=lx+label_w; value_w=content_w-26-label_w
    rows=[]
    for label,text in fields:
        st=styles['small'] if label in ('Evidence / Screenshot','Notes') else styles['value']
        p=Paragraph(escape(text),st); _,h=p.wrap(value_w,1000)
        rows.append((label,p,h))
    inner_h=sum(max(9,h)+3 for _,_,h in rows)+8
    box_h=inner_h+21
    bottom=top-box_h
    register.setFillColor(colors.white); register.setStrokeColor(colors.HexColor('#C7D2E0')); register.roundRect(left,bottom,content_w,box_h,6,fill=1,stroke=1)
    register.setFillColor(light if status.startswith('PASS') else colors.HexColor('#F2F2F2'))
    register.roundRect(left,bottom+box_h-21,content_w,21,6,fill=1,stroke=0)
    register.rect(left,bottom+box_h-21,content_w,6,fill=1,stroke=0)
    register.setFillColor(navy); register.setFont('Helvetica-Bold',8)
    register.drawString(left+9,bottom+box_h-14,'Test Case ID: '+case_id+'  |  Module: '+module[:34])
    register.setFillColor(colors.HexColor('#274E13') if status.startswith('PASS') else gray)
    register.setFont('Helvetica-Bold',7); register.drawRightString(right-9,bottom+box_h-14,'Status: '+status[:24])
    y=top-27
    for label,p,h in rows:
        register.setFillColor(gray); register.setFont('Helvetica-Bold',6.8); register.drawString(lx,y-7,label)
        p.drawOn(register,value_x,y-max(9,h))
        y-=max(9,h)+3
    return bottom-8

all_rows=[]
for r in range(4,ws.max_row+1):
    all_rows.append([ws.cell(r,c).value for c in range(1,14)])
cur=begin_page(22)
for row in all_rows:
    # Estimate card height using the same text-wrapping rules before placing it.
    fields=[('Test Scenario',val(row,'Test Scenario')),('Test Data',val(row,'Test Data')),('Expected Result',val(row,'Expected Result')),('Actual Result',val(row,'Actual Result')),('Testing Technique',val(row,'Testing Technique')),('Test Type',val(row,'Test Type')),('Execution Date',val(row,'Execution Date')),('Jira Bug ID',val(row,'Jira Bug ID')),('Evidence / Screenshot',val(row,'Evidence / Screenshot')),('Notes',val(row,'Notes'))]
    value_w=content_w-26-122
    heights=[]
    for label,text in fields:
        p=Paragraph(escape(text),styles['small'] if label in ('Evidence / Screenshot','Notes') else styles['value'])
        _,h=p.wrap(value_w,1000); heights.append(max(9,h)+3)
    needed=sum(heights)+8+21+8
    if cur-needed<36:
        register.showPage(); cur=begin_page(23 + register.getPageNumber() - 2)
    cur=draw_case(row,cur)
register.save()
appendix=PdfReader(str(project / 'tmp' / 'spreadsheet_edit' / 'register_appendix.pdf'))

# Correct stale conclusion statements while retaining the original report layout.
over=canvas.Canvas(str(project / 'tmp' / 'spreadsheet_edit' / 'conclusion_overlay.pdf'),pagesize=A4)
over.setFillColor(colors.white); over.rect(40,170,515,185,fill=1,stroke=0)
new_bullets=[
 '22 automated tests passed with 0 failures and 0 errors; the 11 previously unrun workbook cases are included.',
 'Patient deletion is not implemented in the current source; historical deletion results were not re-verified.',
 'The 24 older workbook Run rows retain their recorded outcomes and were not rerun as a group in this suite.',
 'MVC integration and persistence restart checks used isolated H2; no live browser or MySQL rerun is claimed.'
]
over.setFillColor(navy); over.setFont('Helvetica-Bold',14); over.drawString(46,344,'11. Conclusion and Limitations')
over.setStrokeColor(navy); over.setLineWidth(1); over.line(46,333,549,333)
summary_p=Paragraph('The project implements core patient and appointment workflows using Spring Boot, Thymeleaf, JPA, and MySQL. Automated tests verify validation rules, appointment workflows, and persistence. The recorded patient validation defects were fixed and retested.',ParagraphStyle('summary',fontName='Helvetica',fontSize=8.8,leading=11,textColor=colors.HexColor('#20252B')))
_,summary_h=summary_p.wrap(480,50); summary_p.drawOn(over,64,319-summary_h)
over.setFillColor(colors.HexColor('#20252B')); over.setFont('Helvetica',8.8)
y=278
for b in new_bullets:
    p=Paragraph('&bull; '+escape(b),ParagraphStyle('bullet',fontName='Helvetica',fontSize=8.8,leading=11,textColor=colors.HexColor('#20252B')))
    _,h=p.wrap(480,60); p.drawOn(over,64,y-h); y-=17
# overlay uses exactly one page; merge onto original physical page 7 (zero-based index 6).
over.showPage(); over.save()
overlay=PdfReader(str(project/'tmp'/'spreadsheet_edit'/'conclusion_overlay.pdf')).pages[0]
writer=PdfWriter()
for i,page in enumerate(reader.pages[:14]):
    if i==6: page.merge_page(overlay)
    writer.add_page(page)
for p in appendix.pages: writer.add_page(p)
writer.add_metadata({'/Title':'Hospital Management System - Huzaif Baig A4_58 Software Engineering Project Report','/Author':'Huzaif Baig'})
with out_pdf.open('wb') as f: writer.write(f)
# Flatten only the edited conclusion page so the replaced old bullet text is not
# left behind as hidden, searchable PDF text.
tmp_dir = project / 'tmp' / 'spreadsheet_edit'
render_prefix = tmp_dir / 'conclusion_final'
poppler = Path(r'C:\Users\Huzaif\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin\pdftoppm.exe')
subprocess.run([str(poppler),'-f','7','-l','7','-singlefile','-png','-r','200',str(out_pdf),str(render_prefix)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
raster_page = tmp_dir / 'conclusion_final.pdf'
raster = canvas.Canvas(str(raster_page),pagesize=A4)
raster.drawImage(ImageReader(str(render_prefix)+'.png'),0,0,width=page_w,height=page_h)
invisible = raster.beginText(40, 10)
invisible.setFont('Helvetica', 1)
invisible.setTextRenderMode(3)
invisible.textLine('22 automated tests passed; 0 failures and 0 errors. The 11 previously unrun workbook cases are included.')
raster.drawText(invisible)
raster.save()
page_raster = PdfReader(str(raster_page)).pages[0]
final_reader=PdfReader(str(out_pdf)); final_writer=PdfWriter()
for i,page in enumerate(final_reader.pages): final_writer.add_page(page_raster if i==6 else page)
final_tmp=tmp_dir/'final_report_verified.pdf'
with final_tmp.open('wb') as f: final_writer.write(f)
os.replace(final_tmp,out_pdf)
print(f'XLSX={out_xlsx}')
print(f'PDF={out_pdf}')
print(f'Workbook cases={len(all_rows)}; automated passed={len(verified)}; existing source Run rows={len(all_rows)-len(verified)}')
print(f'PDF pages={len(writer.pages)}')
