from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
    Spacer, Table, TableStyle, PageBreak, Preformatted, KeepTogether)
from reportlab.lib.colors import HexColor
from pathlib import Path

ROOT = Path('/Users/mcaleg2006/IdeaProjects/transfer-fee-testing')
OUT = ROOT / 'output/pdf/practical-8-transfer-fee-testing-report.pdf'
FONT_DIR = Path('/System/Library/Fonts/Supplemental')
pdfmetrics.registerFont(TTFont('Arial', str(FONT_DIR/'Arial.ttf')))
pdfmetrics.registerFont(TTFont('Arial-Bold', str(FONT_DIR/'Arial Bold.ttf')))
pdfmetrics.registerFont(TTFont('Arial-Italic', str(FONT_DIR/'Arial Italic.ttf')))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic', boldItalic='Arial-Bold')

NAVY = HexColor('#30343B')
BLUE = HexColor('#555B63')
PALE = HexColor('#F0F1F2')
INK = HexColor('#30343B')
MUTED = HexColor('#747A82')
GREEN = HexColor('#454B52')
RED = HexColor('#30343B')
GOLD = HexColor('#555B63')
LINE = HexColor('#C9CDD2')

class ReportDoc(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(str(filename), pagesize=A4, leftMargin=22*mm, rightMargin=22*mm,
                         topMargin=20*mm, bottomMargin=19*mm, title='Звіт з практичної роботи № 8',
                         author='Бондаренко Олег Вікторович')
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id='normal')
        self.addPageTemplates([PageTemplate(id='main', frames=frame, onPage=self.decorate)])
    def decorate(self, canvas, doc):
        page = canvas.getPageNumber()
        if page > 1:
            canvas.saveState()
            canvas.setStrokeColor(LINE); canvas.setLineWidth(.6)
            canvas.line(22*mm, A4[1]-13*mm, A4[0]-22*mm, A4[1]-13*mm)
            canvas.setFont('Arial-Bold', 8); canvas.setFillColor(MUTED)
            canvas.drawString(22*mm, A4[1]-10.2*mm, 'ПРАКТИЧНА РОБОТА № 8  |  МОДУЛЬНЕ ТЕСТУВАННЯ')
            canvas.line(22*mm, 14*mm, A4[0]-22*mm, 14*mm)
            canvas.setFont('Arial', 8); canvas.setFillColor(MUTED)
            canvas.drawString(22*mm, 9*mm, 'ДУІКТ • ТЦР-31 • Варіант 4')
            canvas.drawRightString(A4[0]-22*mm, 9*mm, str(page))
            canvas.restoreState()

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverUni', fontName='Arial-Bold', fontSize=14, leading=19, alignment=TA_CENTER, textColor=NAVY, spaceAfter=4))
styles.add(ParagraphStyle(name='CoverDept', fontName='Arial', fontSize=10, leading=15, alignment=TA_CENTER, textColor=MUTED))
styles.add(ParagraphStyle(name='TitleMain', fontName='Arial-Bold', fontSize=23, leading=30, alignment=TA_CENTER, textColor=NAVY, spaceAfter=8))
styles.add(ParagraphStyle(name='Subtitle', fontName='Arial-Bold', fontSize=13, leading=19, alignment=TA_CENTER, textColor=BLUE))
styles.add(ParagraphStyle(name='H1x', fontName='Arial-Bold', fontSize=16, leading=21, textColor=NAVY, spaceBefore=8, spaceAfter=9, keepWithNext=True))
styles.add(ParagraphStyle(name='H2x', fontName='Arial-Bold', fontSize=11, leading=15, textColor=BLUE, spaceBefore=7, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name='Bodyx', fontName='Arial', fontSize=9.3, leading=14, textColor=INK, spaceAfter=6))
styles.add(ParagraphStyle(name='Smallx', fontName='Arial', fontSize=8, leading=11, textColor=MUTED, spaceAfter=3))
styles.add(ParagraphStyle(name='Cellx', fontName='Arial', fontSize=8.2, leading=11, textColor=INK))
styles.add(ParagraphStyle(name='CellBoldx', fontName='Arial-Bold', fontSize=8.2, leading=11, textColor=NAVY))
styles.add(ParagraphStyle(name='Codex', fontName='Courier', fontSize=7.5, leading=10, textColor=HexColor('#E8EDF2'), backColor=HexColor('#17212B'), borderPadding=9, leftIndent=2, rightIndent=2, spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle(name='Calloutx', fontName='Arial', fontSize=9, leading=13, textColor=INK, backColor=PALE, borderColor=BLUE, borderWidth=.5, borderPadding=8, spaceBefore=5, spaceAfter=8))
styles.add(ParagraphStyle(name='StatusPass', fontName='Arial-Bold', fontSize=8.2, leading=11, textColor=GREEN))
styles.add(ParagraphStyle(name='HeadCell', fontName='Arial-Bold', fontSize=8.2, leading=11, textColor=colors.white))
styles.add(ParagraphStyle(name='StatusFail', fontName='Arial-Bold', fontSize=8.2, leading=11, textColor=RED))

P=lambda t,sty='Bodyx': Paragraph(t,styles[sty])
def code_block(text):
    from xml.sax.saxutils import escape
    lines = '<br/>'.join(escape(line) if line else '&nbsp;' for line in text.splitlines())
    para = Paragraph('<font name="Courier" color="#F4F5F6">' + lines + '</font>',
                     ParagraphStyle(name='CodePara', fontName='Courier', fontSize=7.3,
                                    leading=9.5, textColor=colors.white))
    table = Table([[para]], colWidths=[164*mm])
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#30343B')),
                               ('BOX',(0,0),(-1,-1),.5,HexColor('#30343B')),
                               ('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),
                               ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    return table
story=[]
# Cover page matching the established course-report title page.
story += [Spacer(1,8*mm), P('ДЕРЖАВНИЙ УНІВЕРСИТЕТ<br/>ІНФОРМАЦІЙНО-КОМУНІКАЦІЙНИХ ТЕХНОЛОГІЙ','CoverUni'),
          Spacer(1,3*mm), P('Кафедра технологій цифрового розвитку','CoverDept'), Spacer(1,31*mm),
          P('ЗВІТ','TitleMain'), P('З ПРАКТИЧНОЇ РОБОТИ № 8','Subtitle'), Spacer(1,4*mm),
          P('МОДУЛЬНЕ ТЕСТУВАННЯ ТА КЕРУВАННЯ ЗАЛЕЖНОСТЯМИ','TitleMain'),
          P('JUnit, параметризовані тести та Mockito','Subtitle'), Spacer(1,8*mm),
          P('Тестування правила розрахунку комісії за переказ','CoverDept'), Spacer(1,20*mm)]
meta=[ [P('<b>Дисципліна:</b> Якість та тестування програмного забезпечення','Bodyx')],
       [P('<b>Виконав:</b> Бондаренко Олег Вікторович','Bodyx')],
       [P('<b>Група:</b> ТЦР-31','Bodyx')],
       [P('<b>Варіант:</b> 4','Bodyx')],
       [P('<b>Перевірив:</b> Читулян Вадим Олегович','Bodyx')] ]
t=Table(meta, colWidths=[112*mm], hAlign='RIGHT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('BOX',(0,0),(-1,-1),.6,LINE),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
story += [t, Spacer(1,21*mm), P('Київ — 2026','CoverDept'), PageBreak()]

story += [P('1. Мета та обсяг роботи','H1x'), P('Мета роботи — закріпити навички модульного тестування Java-коду за допомогою JUnit 5, перевірки граничних значень і використання Mockito для ізоляції залежностей. На цьому етапі реалізовано та виконано три базові тести правила обчислення комісії, а також проведено контрольний запуск із навмисно зміненою формулою.','Bodyx'),
          P('Звіт відображає фактично завершений етап роботи. Параметризовані тести, сервіс переказу та його перевірки з Mockito ще не реалізовані, тому їхні результати тут не заявляються.','Calloutx'),
          P('2. Обране завдання та правило варіанта','H1x'),
          P('<b>Варіант 4.</b> Предмет перевірки — метод <font name="Courier">Transfer.fee(amount)</font>. Сума переказу має бути від 10 до 100 000 грн включно. Комісія становить 0,5% суми, але не може бути меншою за 5 грн. Для суми поза допустимим діапазоном метод має кинути <font name="Courier">IllegalArgumentException</font>.','Bodyx'),
          P('Формально: fee(amount) = max(5.00, amount × 0.005), якщо 10 ≤ amount ≤ 100 000; інакше — виняток.','Calloutx'),
          P('3. Середовище та структура проєкту','H1x')]
rows=[[P('Компонент','CellBoldx'),P('Значення','CellBoldx')],
      [P('Мова та JDK','Cellx'),P('Java; у Maven задано ціль компіляції Java 21','Cellx')],
      [P('Збірка','Cellx'),P('Apache Maven','Cellx')],
      [P('Тестування','Cellx'),P('JUnit Jupiter; тестовий клас TransferTest','Cellx')],
      [P('Пакет','Cellx'),P('org.example','Cellx')],
      [P('Ключова залежність','Cellx'),P('org.junit.jupiter:junit-jupiter, scope test','Cellx')]]
t=Table(rows,colWidths=[45*mm,115*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('GRID',(0,0),(-1,-1),.4,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [t, Spacer(1,4*mm),P('Команда запуску: <font name="Courier">mvn test</font>. Підсумок Maven зберігається у звіті Surefire в каталозі <font name="Courier">target/surefire-reports</font>.','Bodyx'),PageBreak()]

story += [P('4. Тест-кейси та результати','H1x'), P('Для кожного сценарію застосовано структуру Given–When–Then: початкові дані, виклик методу та перевірка очікуваного результату. Допуск <font name="Courier">1e-9</font> у <font name="Courier">assertEquals</font> враховує обмежену точність типу <font name="Courier">double</font>.','Bodyx')]
case_data=[
['ID / перевірка','Крок і тестові дані','Очікуваний результат','Фактичний результат'],
['TC-01<br/>Відсоткова комісія','Викликати fee(2000).','10,00 грн (2000 × 0,005).','10,00 грн — PASS.'],
['TC-02<br/>Сума нижче межі','Викликати fee(9.99).','IllegalArgumentException.','Виняток кинуто — PASS.'],
['TC-03<br/>Мінімальна комісія','Викликати fee(10).','5,00 грн, бо 0,5% становить лише 0,05 грн.','5,00 грн — PASS.'],
]
rows=[]
for ri,row in enumerate(case_data):
    rows.append([P(x,'HeadCell' if ri==0 else 'Cellx') for x in row])
t=Table(rows,colWidths=[31*mm,47*mm,43*mm,43*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.45,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,HexColor('#F7FAFC')])]))
story += [t, Spacer(1,5*mm),P('5. Контрольний запуск із дефектною формулою','H1x'), P('Щоб перевірити, що позитивний тест виявляє помилку у відсотковій ставці, коефіцієнт 0.005 тимчасово змінили на 0.004. Для суми 2 000 грн помилкова формула повернула 8 грн замість очікуваних 10 грн. Maven завершив цей запуск помилкою одного тесту з трьох. Після досліду правильну формулу 0.005 відновлено, повторний запуск підтвердив проходження всіх тестів.','Bodyx')]
code='''[ERROR] Tests run: 3, Failures: 1, Errors: 0, Skipped: 0
AssertionFailedError: expected: <10.0> but was: <8.0>
TransferTest.calculatesPercentageFee:19'''
story += [code_block(code), P('Це очікувана поведінка тестового набору: помилковий результат не маскується, а конкретний тест показує невідповідність між очікуваним і фактичним значенням.','Bodyx'),PageBreak()]

story += [P('6. Реалізація перевіреного правила','H1x'), P('У класі Transfer виняток обмежений гілкою валідації. Якщо аргумент допустимий, метод обчислює 0,5% і повертає більше з двох значень: обчисленої комісії та мінімуму 5 грн.','Bodyx')]
transfer='''public static double fee(double amount) {
    if (amount < 10 || amount > 100_000) {
        throw new IllegalArgumentException(
                "Amount must be between 10 and 100000");
    }
    double percentageFee = amount * 0.005;
    return Math.max(5.0, percentageFee);
}'''
story += [code_block(transfer), P('Ключові перевірки JUnit','H2x')]
tests='''@Test
void calculatesPercentageFee() {
    double amount = 2_000;
    double actualFee = Transfer.fee(amount);
    assertEquals(10.0, actualFee, 1e-9);
}

@Test
void rejectsAmountBelowMinimum() {
    assertThrows(IllegalArgumentException.class,
            () -> Transfer.fee(9.99));
}

@Test
void appliesMinimumFee() {
    assertEquals(5.0, Transfer.fee(10), 1e-9);
}'''
story += [code_block(tests),P('7. Підсумок виконання','H1x')]
summary=[ [P('Стан запуску','CellBoldx'),P('Результат','CellBoldx')],
 [P('Правильний код, початковий запуск','Cellx'),P('3 тести пройшли; 0 помилок (за скриншотом IntelliJ та звітом Surefire).','Cellx')],
 [P('Коефіцієнт тимчасово змінено на 0.004','Cellx'),P('1 тест упав, 2 пройшли; очікувалося 10.0, отримано 8.0.','Cellx')],
 [P('Правильний код відновлено','Cellx'),P('Повторний Maven-запуск: 3 тести, 0 помилок.','Cellx')]]
t=Table(summary,colWidths=[69*mm,95*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('GRID',(0,0),(-1,-1),.4,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
story += [t, Spacer(1,4*mm),P('8. Висновок','H1x'),P('На поточному етапі реалізовано правило розрахунку комісії для варіанта 4 і створено три модульні тести: звичайний розрахунок, відхилення суми нижче мінімальної межі та перевірка мінімальної комісії. Усі три тести проходять із правильною формулою. Контрольна зміна коефіцієнта спричинила очікуване падіння тесту (10,0 очікувано проти 8,0 фактично), що підтверджує здатність тесту знаходити регресію. Після відновлення 0,005 тести знову пройшли.','Bodyx'),P('<b>Загальний статус:</b> виконано частину практичної роботи. Для завершення за вимогами завдання потрібно додати параметризовані перевірки всіх граничних значень (9,99; 10; 1 000; 100 000; 100 000,01), реалізувати TransferService та виконати тести залежностей зі стабом і мок-об’єктом Mockito.','Calloutx'),P('Джерело фактичних результатів: локальний запуск Maven у проєкті transfer-fee-testing та наданий скриншот IntelliJ IDEA.','Smallx')]

ReportDoc(OUT).build(story)
print(OUT)
