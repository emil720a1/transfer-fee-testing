from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Preformatted, KeepTogether
from pathlib import Path

ROOT=Path('/Users/mcaleg2006/IdeaProjects/transfer-fee-testing')
OUT=ROOT/'output/pdf/practical-8-transfer-fee-testing-report.pdf'
FONT=Path('/System/Library/Fonts/Supplemental')
pdfmetrics.registerFont(TTFont('Arial',str(FONT/'Arial.ttf')))
pdfmetrics.registerFont(TTFont('ArialBold',str(FONT/'Arial Bold.ttf')))
pdfmetrics.registerFont(TTFont('ArialItalic',str(FONT/'Arial Italic.ttf')))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='ArialBold',italic='ArialItalic',boldItalic='ArialBold')
GRAY=colors.HexColor('#555555'); LIGHT=colors.HexColor('#D0D0D0'); PALE=colors.HexColor('#F4F4F4'); BLACK=colors.HexColor('#202020')

def footer(canvas,doc):
    if canvas.getPageNumber()>1:
        canvas.saveState(); canvas.setStrokeColor(LIGHT); canvas.setLineWidth(.4)
        canvas.line(25*mm,16*mm,185*mm,16*mm)
        canvas.setFont('Arial',8); canvas.setFillColor(GRAY)
        canvas.drawString(25*mm,10*mm,'Практична робота № 8')
        canvas.drawRightString(185*mm,10*mm,str(canvas.getPageNumber()))
        canvas.restoreState()

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='uni',fontName='ArialBold',fontSize=13,leading=18,alignment=TA_CENTER,textColor=BLACK))
styles.add(ParagraphStyle(name='dept',fontName='Arial',fontSize=11,leading=16,alignment=TA_CENTER,textColor=GRAY))
styles.add(ParagraphStyle(name='cover',fontName='ArialBold',fontSize=16,leading=22,alignment=TA_CENTER,textColor=BLACK))
styles.add(ParagraphStyle(name='coverSub',fontName='ArialBold',fontSize=13,leading=18,alignment=TA_CENTER,textColor=BLACK))
styles.add(ParagraphStyle(name='h1p',fontName='ArialBold',fontSize=13,leading=17,spaceBefore=9,spaceAfter=5,textColor=BLACK,keepWithNext=True))
styles.add(ParagraphStyle(name='h2p',fontName='ArialBold',fontSize=11,leading=15,spaceBefore=6,spaceAfter=3,textColor=BLACK,keepWithNext=True))
styles.add(ParagraphStyle(name='bodyp',fontName='Arial',fontSize=10.5,leading=15,alignment=TA_JUSTIFY,spaceAfter=6,textColor=BLACK))
styles.add(ParagraphStyle(name='smallp',fontName='Arial',fontSize=9,leading=12,spaceAfter=3,textColor=GRAY))
styles.add(ParagraphStyle(name='field',fontName='Arial',fontSize=9.5,leading=13,spaceAfter=2,textColor=BLACK))
styles.add(ParagraphStyle(name='testtitle',fontName='ArialBold',fontSize=11,leading=15,spaceBefore=9,spaceAfter=3,textColor=BLACK,keepWithNext=True))
styles.add(ParagraphStyle(name='codebox',fontName='Courier',fontSize=8.5,leading=11,textColor=BLACK,backColor=PALE,borderColor=LIGHT,borderWidth=.4,borderPadding=7,leftIndent=4,rightIndent=4,spaceBefore=3,spaceAfter=7))
P=lambda txt,style='bodyp':Paragraph(txt,styles[style])
story=[]
# Title page
story += [Spacer(1,12*mm),P('ДЕРЖАВНИЙ УНІВЕРСИТЕТ','uni'),P('ІНФОРМАЦІЙНО-КОМУНІКАЦІЙНИХ ТЕХНОЛОГІЙ','uni'),Spacer(1,3*mm),P('Кафедра технологій цифрового розвитку','dept'),Spacer(1,35*mm),P('ЗВІТ','cover'),Spacer(1,3*mm),P('З ПРАКТИЧНОЇ РОБОТИ № 8','coverSub'),Spacer(1,5*mm),P('МОДУЛЬНЕ ТЕСТУВАННЯ ТА КЕРУВАННЯ ЗАЛЕЖНОСТЯМИ','coverSub'),P('JUnit, параметризовані тести та Mockito','dept'),Spacer(1,5*mm),P('Тестування правила розрахунку комісії за переказ','dept'),Spacer(1,25*mm)]
meta=[P('<b>Дисципліна:</b> Якість та тестування програмного забезпечення','field'),P('<b>Виконав:</b> Бондаренко Олег Вікторович','field'),P('<b>Група:</b> ТЦР-31','field'),P('<b>Варіант:</b> 4','field'),P('<b>Перевірив:</b> Читулян Вадим Олегович','field')]
mt=Table([[x] for x in meta],colWidths=[108*mm],hAlign='RIGHT')
mt.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
story += [mt,Spacer(1,28*mm),P('Київ — 2026','dept'),PageBreak()]

story += [P('Мета роботи','h1p'),P('Мета роботи — закріпити навички модульного тестування Java-програм, перевірки граничних умов і роботи з тестовими залежностями JUnit та Mockito. У межах виконаного етапу перевірено правило розрахунку комісії за переказ для варіанта 4.','bodyp'),
P('Варіант завдання','h1p'),P('Метод <font name="Courier">Transfer.fee(amount)</font> приймає суму переказу від 10 до 100 000 грн включно. Комісія дорівнює 0,5% суми, але становить не менше 5 грн. Якщо сума не належить допустимому діапазону, метод має кинути <font name="Courier">IllegalArgumentException</font>.','bodyp'),P('Середовище розроблення','h1p')]
env=[['Параметр','Значення'],['Мова','Java'],['Керування збіркою','Apache Maven'],['Модульне тестування','JUnit Jupiter'],['Ціль компіляції','Java 21'],['Пакет проєкту','org.example']]
t=Table([[P(c,'field') for c in row] for row in env],colWidths=[55*mm,105*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('LINEBELOW',(0,0),(-1,0),.7,GRAY),('LINEBELOW',(0,1),(-1,-1),.35,LIGHT),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [t,P('Тести запускалися командою <font name="Courier">mvn test</font>. Результат Maven також записує у файл звіту Surefire в каталозі <font name="Courier">target/surefire-reports</font>.','bodyp'),P('Реалізація правила','h1p')]
code='''public static double fee(double amount) {
    if (amount < 10 || amount > 100_000) {
        throw new IllegalArgumentException(
                "Amount must be between 10 and 100000");
    }
    double percentageFee = amount * 0.005;
    return Math.max(5.0, percentageFee);
}'''
story += [Preformatted(code,styles['codebox']),P('Спочатку метод перевіряє межі суми. Для коректного значення обчислюється відсоткова частина, після чого <font name="Courier">Math.max</font> повертає більше з двох значень: 5 грн або 0,5% суми.','bodyp'),PageBreak()]

story += [P('Тест-кейси та результати виконання','h1p'),P('Для перевірок використано JUnit 5. У тесті з десятковим результатом задано малий допуск <font name="Courier">1e-9</font>, оскільки тип <font name="Courier">double</font> зберігає числа з обмеженою точністю.','bodyp')]
def case(title,steps,data,expected,actual,status):
    return [P(title,'testtitle'),P('<b>ID:</b> '+title.split('.')[0]+'<br/><b>Module:</b> Розрахунок комісії<br/><b>Submodule:</b> '+title.split('. ',1)[1]+'<br/><b>Test Case Description:</b> Перевірити '+title.split('. ',1)[1].lower()+'<br/><b>Test Steps:</b> '+steps+'<br/><b>Attachments:</b> Для PASS окремий скриншот не додавався.<br/><b>Links:</b> Внутрішній метод Transfer.fee(amount).<br/><b>Test Data:</b> '+data+'<br/><b>Expected Results:</b> '+expected+'<br/><b>Actual Results:</b> '+actual+'<br/><b>Pass/Fail:</b> '+status,'field')]
story += case('TC-01. Відсоткова комісія','Передати суму до методу fee.','amount = 2 000 грн.','Комісія дорівнює 10,00 грн.','Повернуто 10,00 грн.','PASS')
story += case('TC-02. Сума нижче мінімуму','Передати суму, меншу за 10 грн.','amount = 9,99 грн.','Метод кидає IllegalArgumentException.','Виняток кинуто.','PASS')
story += case('TC-03. Мінімальна комісія','Передати мінімально допустиму суму.','amount = 10 грн.','Комісія дорівнює 5,00 грн.','Повернуто 5,00 грн.','PASS')
story += [P('Під час запуску з правильною формулою усі три тести пройшли.','bodyp'),PageBreak(),P('Контрольна перевірка','h1p'),P('Для перевірки здатності тесту знаходити помилку коефіцієнт 0,005 тимчасово замінили на 0,004. Для суми 2 000 грн метод у такому разі повертає 8 грн. Тест очікував 10 грн і завершився невдало; два інші тести пройшли. Після перевірки початковий коефіцієнт 0,005 було відновлено. Повторний запуск успішний.','bodyp')]
fail='''Tests run: 3, Failures: 1, Errors: 0, Skipped: 0
AssertionFailedError: expected: <10.0> but was: <8.0>
TransferTest.calculatesPercentageFee:19'''
story += [Preformatted(fail,styles['codebox']),P('Результати запусків','h1p')]
results=[['Запуск','Результат'],['Правильна формула, перший запуск','3 тести пройшли, помилок немає.'],['Тимчасовий коефіцієнт 0,004','1 тест упав, 2 пройшли; очікувалося 10,0, отримано 8,0.'],['Формулу 0,005 відновлено','3 тести пройшли, помилок немає.']]
t=Table([[P(c,'field') for c in row] for row in results],colWidths=[68*mm,92*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('LINEBELOW',(0,0),(-1,0),.7,GRAY),('LINEBELOW',(0,1),(-1,-1),.35,LIGHT),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [t,Spacer(1,7*mm),P('Висновок','h1p'),P('У ході виконаного етапу практичної роботи реалізовано правило розрахунку комісії для варіанта 4 та створено три модульні тести. Перевірено звичайний розрахунок, відхилення суми нижче дозволеної межі й застосування мінімальної комісії. За правильної реалізації всі три тести завершилися успішно. Тимчасова помилка у відсотковому коефіцієнті була виявлена тестом: очікуване значення становило 10 грн, фактичне — 8 грн. Після відновлення правильної формули всі тести пройшли повторно.','bodyp'),P('Наведені результати стосуються реалізованої частини роботи. Для повного виконання завдання необхідно додати параметризовані тести граничних значень, а також реалізувати та протестувати TransferService із використанням стабу й мок-об’єкта Mockito.','bodyp'),Spacer(1,4*mm),P('Фактичні результати підтверджені запуском Maven та скриншотами IntelliJ IDEA, наданими для цієї роботи.','smallp')]

doc=SimpleDocTemplate(str(OUT),pagesize=A4,leftMargin=25*mm,rightMargin=25*mm,topMargin=23*mm,bottomMargin=22*mm,title='Звіт з практичної роботи № 8',author='Бондаренко Олег Вікторович')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
