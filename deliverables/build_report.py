#!/usr/bin/env python3
"""Build the team report for the distributed Java Spark lab."""

from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, KeepTogether, PageBreak, PageTemplate,
    Paragraph, Preformatted, Spacer, Table, TableStyle,
)


PROJECT = Path(__file__).resolve().parents[1]
DELIVERABLES = Path(__file__).resolve().parent
EVIDENCE = PROJECT / "evidence"
ASSETS = DELIVERABLES / "assets"
OUTPUT = DELIVERABLES / "Java_Spark_Cluster_Team_Report.pdf"

LOGO_ENSET = ASSETS / "logo.png"
LOGO_UH2C = ASSETS / "Logo_UHIIC.png"

# Focused excerpts keep the key console values legible while the untouched
# original captures remain in the project's evidence folder.
with PILImage.open(EVIDENCE / "06-spark-application-success.png") as source:
    source.crop((0, 525, 300, 680)).save(ASSETS / "count-result-focus.png")
with PILImage.open(EVIDENCE / "07-sales-analysis-success.png") as source:
    source.crop((0, 772, 300, 910)).save(ASSETS / "sales-result-focus.png")

SCREEN_CROPS = {
    "transfer-master-focus.png": ("01-transfer-master.png", (0, 0, 1854, 175)),
    "transfer-worker1-focus.png": ("02-transfer-worker1.png", (0, 0, 1854, 150)),
    "transfer-worker2-focus.png": ("03-transfer-worker2.png", (0, 0, 1854, 150)),
    "jar-classes-focus.png": ("04-jar-verified-on-master.png", (0, 0, 1200, 190)),
    "jps-master-focus.png": ("09-jps-master.png", (0, 0, 800, 230)),
    "jps-worker1-focus.png": ("10-jps-worker1.png", (0, 0, 700, 230)),
    "jps-worker2-focus.png": ("11-jps-worker2.png", (0, 0, 700, 210)),
    "master-executor-log-focus.png": ("16-master-spark-log.png", (0, 210, 1854, 330)),
    "worker1-executor-log-focus.png": ("17-worker1-spark-log.png", (0, 135, 1500, 170)),
    "worker2-executor-log-focus.png": ("18-worker2-spark-log.png", (0, 180, 1500, 215)),
    "tcp-worker1-focus.png": ("19-tcp-worker1-to-master.png", (0, 0, 1150, 120)),
    "tcp-worker2-focus.png": ("20-tcp-worker2-to-master.png", (0, 0, 1150, 120)),
    "tcp-master-focus.png": ("21-tcp-master-to-workers.png", (0, 0, 1250, 150)),
    "zero-workers-focus.png": ("24-master-zero-workers.png", (0, 0, 1150, 160)),
    "master-stopped-focus.png": ("26-master-stopped.png", (0, 0, 1050, 330)),
    "master-started-focus.png": ("27-master-restarted.png", (0, 0, 1854, 270)),
    "master-two-workers-focus.png": ("28-cluster-restarted-master-check.png", (0, 0, 1250, 230)),
    "worker2-started-focus.png": ("29-cluster-restarted-worker2.png", (0, 0, 1854, 200)),
    "worker1-started-focus.png": ("30-cluster-restarted-worker1.png", (0, 0, 1854, 200)),
}
for output_name, (source_name, crop_box) in SCREEN_CROPS.items():
    with PILImage.open(EVIDENCE / source_name) as source:
        source.crop(crop_box).save(ASSETS / output_name)

PAGE_W, PAGE_H = A4
NAVY = colors.HexColor("#123047")
INK = colors.HexColor("#253746")
MUTED = colors.HexColor("#687985")
TEAL = colors.HexColor("#168B8C")
SKY = colors.HexColor("#DCECEF")
PALE = colors.HexColor("#F3F7F8")
LINE = colors.HexColor("#D4E0E4")
WHITE = colors.white


FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
pdfmetrics.registerFont(TTFont("DejaVu", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DejaVuMono", str(FONT_DIR / "DejaVuSansMono.ttf")))
pdfmetrics.registerFont(TTFont("DejaVuMono-Bold", str(FONT_DIR / "DejaVuSansMono-Bold.ttf")))
pdfmetrics.registerFontFamily("DejaVu", normal="DejaVu", bold="DejaVu-Bold")

sheet = getSampleStyleSheet()
sheet.add(ParagraphStyle(
    name="Body", fontName="DejaVu", fontSize=9, leading=13.4,
    textColor=INK, spaceAfter=7,
))
sheet.add(ParagraphStyle(
    name="Lead", fontName="DejaVu", fontSize=10.2, leading=15.2,
    textColor=INK, spaceAfter=10,
))
sheet.add(ParagraphStyle(
    name="Section", fontName="DejaVu-Bold", fontSize=17, leading=21,
    textColor=NAVY, spaceBefore=2, spaceAfter=10,
))
sheet.add(ParagraphStyle(
    name="Sub", fontName="DejaVu-Bold", fontSize=10.6, leading=14,
    textColor=TEAL, spaceBefore=7, spaceAfter=5,
))
sheet.add(ParagraphStyle(
    name="Caption", fontName="DejaVu", fontSize=7.6, leading=10.2,
    textColor=MUTED, alignment=TA_CENTER, spaceBefore=4, spaceAfter=9,
))
sheet.add(ParagraphStyle(
    name="Small", fontName="DejaVu", fontSize=7.8, leading=10.7,
    textColor=INK, spaceAfter=4,
))
sheet.add(ParagraphStyle(
    name="TableHead", fontName="DejaVu-Bold", fontSize=7.8, leading=10.2,
    textColor=WHITE,
))
sheet.add(ParagraphStyle(
    name="TableCell", fontName="DejaVu", fontSize=7.8, leading=10.6,
    textColor=INK,
))
sheet.add(ParagraphStyle(
    name="CodeBlock", fontName="DejaVuMono", fontSize=7.1, leading=10,
    textColor=INK, leftIndent=0, rightIndent=0,
))
sheet.add(ParagraphStyle(
    name="CodeSmallBlock", fontName="DejaVuMono", fontSize=6.45, leading=8.65,
    textColor=INK, leftIndent=0, rightIndent=0,
))


def p(text, style="Body"):
    return Paragraph(text, sheet[style])


def section(number, title):
    return p(f"{number}  {title}", "Section")


def sub(title):
    return p(title, "Sub")


def note(label, text):
    box = Table([[p(f"<b>{label}</b> &nbsp; {text}", "Small")]], colWidths=[505])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return box


def data_table(headers, rows, widths):
    content = [[p(str(v), "TableHead") for v in headers]]
    content.extend([[p(str(v), "TableCell") for v in row] for row in rows])
    table = Table(content, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, PALE]),
        ("LINEBELOW", (0, 0), (-1, 0), 1.2, TEAL),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return table


def code_block(text, small=False):
    style = sheet["CodeSmallBlock" if small else "CodeBlock"]
    block = Preformatted(text.strip("\n"), style, maxLineLength=100)
    box = Table([[block]], colWidths=[505])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE),
        ("BOX", (0, 0), (-1, -1), 0.45, LINE),
        ("LINEBEFORE", (0, 0), (0, -1), 2, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return box


figure_index = 0


def figure(filename, caption, max_w=505, max_h=255):
    global figure_index
    figure_index += 1
    path = ASSETS / filename if (ASSETS / filename).exists() else EVIDENCE / filename
    # Give figures one shared target width. Only reduce that width when the
    # image's natural height would exceed the vertical space reserved for it.
    with PILImage.open(path) as source:
        source_w, source_h = source.size
    scale = max_w / source_w
    if source_h * scale > max_h:
        scale = max_h / source_h
    image = Image(str(path), width=source_w * scale, height=source_h * scale)
    image.hAlign = "CENTER"
    cap = p(f"Figure {figure_index}  |  {caption}", "Caption")
    return KeepTogether([image, cap])


class TeamReport(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename, pagesize=A4, leftMargin=45, rightMargin=45,
            topMargin=54, bottomMargin=46,
            title="Distributed Java Spark Application Lab",
            author="Group 3 - Master SDIA, ENSET Mohammedia",
            subject="Apache Spark Standalone cluster and Java DataFrame applications",
        )
        frame = Frame(
            self.leftMargin, self.bottomMargin, self.width, self.height,
            id="main", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
        )
        self.addPageTemplates(PageTemplate(id="all", frames=frame, onPage=self.decorate))

    def decorate(self, canvas, doc):
        canvas.saveState()
        if doc.page == 1:
            self.cover(canvas)
        else:
            canvas.setFillColor(NAVY)
            canvas.rect(0, PAGE_H - 43, PAGE_W, 43, stroke=0, fill=1)
            canvas.setFillColor(WHITE)
            canvas.setFont("DejaVu-Bold", 7.8)
            canvas.drawString(45, PAGE_H - 27, "MASTER SDIA  /  BIG DATA")
            canvas.setFont("DejaVu", 7.6)
            canvas.drawRightString(PAGE_W - 45, PAGE_H - 27, "DISTRIBUTED JAVA SPARK LAB")
            canvas.setStrokeColor(LINE)
            canvas.setLineWidth(0.6)
            canvas.line(45, 35, PAGE_W - 45, 35)
            canvas.setFillColor(MUTED)
            canvas.setFont("DejaVu", 7.2)
            canvas.drawString(45, 22, "ENSET Mohammedia  ·  Université Hassan II de Casablanca  ·  Group 3")
            canvas.drawRightString(PAGE_W - 45, 22, str(doc.page))
        canvas.restoreState()

    def cover(self, c):
        c.setFillColor(WHITE)
        c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        c.setFillColor(TEAL)
        c.rect(0, PAGE_H - 7, PAGE_W, 7, stroke=0, fill=1)

        # Institutional logos are the supplied school marks, kept at their proportions.
        c.drawImage(ImageReader(str(LOGO_ENSET)), 43, PAGE_H - 101, width=124, height=54,
                    preserveAspectRatio=True, anchor="c", mask="auto")
        c.drawImage(ImageReader(str(LOGO_UH2C)), PAGE_W - 101, PAGE_H - 101, width=55, height=58,
                    preserveAspectRatio=True, anchor="c", mask="auto")
        c.setFillColor(NAVY)
        c.setFont("DejaVu-Bold", 9.2)
        c.drawCentredString(PAGE_W / 2, PAGE_H - 52, "UNIVERSITÉ HASSAN II DE CASABLANCA")
        c.setFont("DejaVu", 8.1)
        c.drawCentredString(PAGE_W / 2, PAGE_H - 70, "École Normale Supérieure de l’Enseignement Technique")
        c.drawCentredString(PAGE_W / 2, PAGE_H - 85, "ENSET Mohammedia  ·  Master SDIA")
        c.setStrokeColor(LINE)
        c.setLineWidth(0.7)
        c.line(47, PAGE_H - 119, PAGE_W - 47, PAGE_H - 119)

        # Open, editorial title block with no background panel.
        c.setFillColor(TEAL)
        c.setFont("DejaVu-Bold", 8.2)
        c.drawString(54, 671, "MASTER SDIA  /  BIG DATA PRACTICAL WORK")
        c.setFillColor(NAVY)
        c.setFont("DejaVu-Bold", 27)
        c.drawString(54, 625, "Distributed Java Spark")
        c.drawString(54, 590, "Application Lab")
        c.setFillColor(MUTED)
        c.setFont("DejaVu", 10.6)
        c.drawString(54, 559, "Build, deploy and observe a Spark job across three virtual machines")

        # A compact topology sketch uses the actual private addresses.
        line_y = 437
        x_worker1, x_master, x_worker2 = 151, PAGE_W / 2, PAGE_W - 151
        c.setStrokeColor(colors.HexColor("#9FB5BE"))
        c.setLineWidth(1.1)
        c.line(x_worker1 + 9, line_y, x_master - 10, line_y)
        c.line(x_master + 10, line_y, x_worker2 - 9, line_y)
        for x, role, ip, is_master in [
            (x_worker1, "WORKER 1", "10.0.0.222", False),
            (x_master, "MASTER", "10.0.0.41", True),
            (x_worker2, "WORKER 2", "10.0.0.99", False),
        ]:
            c.setFillColor(TEAL if is_master else WHITE)
            c.setStrokeColor(TEAL if is_master else colors.HexColor("#8FA8B3"))
            c.setLineWidth(1.2)
            c.circle(x, line_y, 8 if is_master else 6, stroke=1, fill=1)
            c.setFillColor(NAVY)
            c.setFont("DejaVu-Bold", 7.5)
            c.drawCentredString(x, line_y - 23, role)
            c.setFillColor(MUTED)
            c.setFont("DejaVu", 7.5)
            c.drawCentredString(x, line_y - 38, ip)
        c.setFillColor(MUTED)
        c.setFont("DejaVu", 7.2)
        c.drawCentredString(PAGE_W / 2, 378, "PRIVATE NETWORK  ·  SPARK STANDALONE  ·  MASTER PORT 7077")

        c.setFillColor(TEAL)
        c.setFont("DejaVu-Bold", 8.2)
        c.drawString(54, 335, "MODULE")
        c.drawString(54, 314, "PLATFORM")
        c.setFillColor(INK)
        c.setFont("DejaVu-Bold", 9)
        c.drawString(135, 335, "Big Data and Data Engineering")
        c.setFont("DejaVu", 8.3)
        c.drawString(135, 314, "Ubuntu 24.04  ·  Java 17  ·  Spark 4.3.0  ·  Maven")

        c.setStrokeColor(LINE)
        c.setLineWidth(0.75)
        c.line(54, 287, PAGE_W - 54, 287)
        c.setFillColor(NAVY)
        c.setFont("DejaVu-Bold", 10.3)
        c.drawString(54, 266, "Prepared by Group 3")
        c.setFillColor(MUTED)
        c.setFont("DejaVu", 8.6)
        c.drawString(54, 245, "Soukaina Ait Ali")
        c.drawString(54, 228, "Fatima Zahra Lasfar")
        c.drawString(54, 211, "Aboubaker Id Hamide")

        c.setFillColor(NAVY)
        c.setFont("DejaVu-Bold", 8.2)
        c.drawRightString(PAGE_W - 54, 245, "ACADEMIC YEAR 2026-2027")
        c.setFillColor(MUTED)
        c.setFont("DejaVu", 8.2)
        c.drawRightString(PAGE_W - 54, 228, "Mohammedia  ·  27 November 2026")
        c.drawRightString(PAGE_W - 54, 211, "Team lab report")


def read_source(relative):
    return (PROJECT / relative).read_text(encoding="utf-8").rstrip()


story = [PageBreak()]

story += [
    section("01", "Lab objective and cluster layout"),
    p("This workshop builds and runs Java applications on an Apache Spark Standalone cluster. "
      "The Master schedules work; two Worker nodes provide executor capacity. We packaged the code with Maven, "
      "copied the JAR and input file to the cloud machines, and ran both a generated-data count and a CSV sales aggregation.", "Lead"),
    data_table(
        ["Node", "Private address", "Spark role", "Configured capacity"],
        [
            ["spark-master", "10.0.0.41", "Master / submit host", "Web UI 8080"],
            ["spark-worker1", "10.0.0.222", "Worker 1", "1 core · 2 GiB"],
            ["spark-worker2", "10.0.0.99", "Worker 2", "1 core · 2 GiB"],
        ], [117, 105, 163, 120],
    ),
    Spacer(1, 9),
    note("Version choice", "The workshop handout names Spark 3.5.9. The shared VMs already ran Spark 4.3.0, "
         "so this Maven project was matched to the installed version and Scala 2.13 dependencies. We left the "
         "shared cluster software unchanged."),
    sub("What happens when a job is submitted"),
    p("The driver opens a Spark session and builds a DataFrame plan. Spark schedules actions such as "
      "<font name='DejaVuMono'>count()</font> or <font name='DejaVuMono'>show()</font>; executors run tasks on the Workers. "
      "The Master Web UI and worker logs provide separate evidence of cluster membership and task placement."),
    figure("05-cluster-two-workers-alive.png", "Before submission, both workers were registered with the Master.", max_h=220),
    PageBreak(),
]

story += [
    section("02", "Checking the three machines"),
    p("Before submitting a job, we checked the Java and Spark versions, available memory and CPU count, and the Spark processes on each VM. "
      "The Master already hosted the Spark Master process; each worker VM was expected to show a Worker process. These checks establish "
      "that the cluster is ready before an application is sent to it."),
    sub("Master process check"),
    figure("jps-master-focus.png", "JPS on spark-master: the Master runs alongside the Hadoop daemons.", max_h=170),
    sub("Worker process checks"),
    figure("jps-worker1-focus.png", "JPS on spark-worker1: the Spark Worker process is present.", max_h=170),
    figure("jps-worker2-focus.png", "JPS on spark-worker2: the Spark Worker process is present.", max_h=170),
    note("Capacity recorded", "Each Worker was configured with one core and 2 GiB of Spark worker memory. Together they expose two cores and 4 GiB to this standalone cluster."),
    PageBreak(),
]

story += [
    section("03", "Maven project and application design"),
    p("The Maven project contains two Java entry points. Spark Core and Spark SQL are declared with "
      "<font name='DejaVuMono'>provided</font> scope because the cluster supplies Spark at runtime; the JAR contains "
      "our application classes rather than a second copy of the Spark runtime."),
    data_table(
        ["Project file", "Purpose"],
        [
            ["pom.xml", "Java 17 build settings and Spark Core / Spark SQL dependencies"],
            ["SparkApplication.java", "Create one million generated rows and count them"],
            ["SalesAnalysis.java", "Read sales.csv and sum PRICE by CITY"],
            ["sales.csv", "Five sample sales records used as the input dataset"],
        ], [167, 338],
    ),
    Spacer(1, 8),
    sub("The count job"),
    p("<font name='DejaVuMono'>spark.range(0, 1_000_000)</font> generates a distributed DataFrame with IDs "
      "from 0 through 999,999. The action <font name='DejaVuMono'>data.count()</font> triggers execution and returns "
      "the row count. A second aggregation with an empty grouping key demonstrates a global count."),
    code_block('''Dataset<Row> data = spark.range(0, 1_000_000).toDF("id");
System.out.println("Number of records: " + data.count());
data.groupBy().count().show();'''),
    Spacer(1, 8),
    sub("The sales job"),
    p("The CSV reader uses the first row as column names and infers numeric types. The aggregation groups rows by "
      "<font name='DejaVuMono'>CITY</font> and computes <font name='DejaVuMono'>sum(PRICE)</font>, named "
      "<font name='DejaVuMono'>TOTAL_SALES</font>."),
    code_block('''Dataset<Row> sales = spark.read()
    .option("header", true)
    .option("inferSchema", true)
    .csv(input);

Dataset<Row> totalsByCity = sales.groupBy("CITY")
    .agg(sum("PRICE").alias("TOTAL_SALES"));
totalsByCity.show(false);'''),
    PageBreak(),
]

story += [
    section("04", "Build and submit the applications"),
    p("Maven compiled the project locally into <font name='DejaVuMono'>target/spark-java-app-1.0.jar</font>. "
      "We verified that the JAR contained both Java classes, then copied the JAR to the Master and copied "
      "<font name='DejaVuMono'>sales.csv</font> to the machines used for the run."),
    code_block('''mvn -q -DskipTests package

# On the local computer: copy the application JAR to the Master
scp -i ./ssh-key-2026-10-16.key target/spark-java-app-1.0.jar \\
  ubuntu@84.8.219.161:/home/ubuntu/

# On the Master: submit the generated-data job
/opt/spark/bin/spark-submit \\
  --class com.example.SparkApplication \\
  --master spark://10.0.0.41:7077 \\
  --deploy-mode client \\
  --total-executor-cores 2 \\
  /home/ubuntu/spark-java-app-1.0.jar''', small=True),
    Spacer(1, 8),
    note("Driver networking", "For the CSV run, the client-mode driver advertised the Master’s private address "
         "10.0.0.41 and used fixed driver and block-manager ports 37000 and 37001. The workers could therefore "
         "connect back to the driver over the VCN private network."),
    sub("SalesAnalysis submission"),
    code_block('''/opt/spark/bin/spark-submit \\
  --class com.example.SalesAnalysis \\
  --master spark://10.0.0.41:7077 \\
  --deploy-mode client \\
  --executor-cores 1 --total-executor-cores 2 \\
  --executor-memory 1g --driver-memory 1g \\
  --conf spark.driver.host=10.0.0.41 \\
  --conf spark.driver.bindAddress=10.0.0.41 \\
  --conf spark.driver.port=37000 \\
  --conf spark.blockManager.port=37001 \\
  /home/ubuntu/spark-java-app-1.0.jar \\
  file:///home/ubuntu/sales.csv''', small=True),
    Spacer(1, 8),
    p("The commands above show the essential submission settings. The local project README and source files remain "
      "the canonical build inputs; the appendix reproduces the relevant files for teammates."),
    PageBreak(),
]

story += [
    section("05", "Package verification and file transfer"),
    p("After the Maven package step, we checked the archive contents on the Master. The listing confirmed both "
      "<font name='DejaVuMono'>SparkApplication.class</font> and <font name='DejaVuMono'>SalesAnalysis.class</font> "
      "were present. We then transferred the CSV to the Master and both Workers so the input was available on the cluster machines."),
    sub("Copy the application and data"),
    figure("transfer-master-focus.png", "SCP copied the application JAR and sales.csv to the Master.", max_h=70),
    figure("transfer-worker1-focus.png", "SCP copied the CSV input to spark-worker1.", max_h=60),
    figure("transfer-worker2-focus.png", "SCP copied the CSV input to spark-worker2.", max_h=60),
    sub("Verify the JAR on the Master"),
    figure("jar-classes-focus.png", "The archive listing confirms both application entry points are packaged.", max_h=85),
    PageBreak(),
]

story += [
    section("06", "Execution results: generated data"),
    sub("Generated-data count"),
    p("The first application completed with exit code 0. Its console output reported "
      "<b>1,000,000</b> records. Spark task output in the saved run log includes tasks executed on a Worker node."),
    figure("count-result-focus.png", "SparkApplication completed; the global count is one million.", max_h=270),
    PageBreak(),
    section("06.1", "Execution results: sales by city"),
    sub("Sales totals by city"),
    p("The five-row input produced the following totals. The values can also be checked directly from the CSV rows."),
    data_table(
        ["City", "Calculation", "Total sales"],
        [
            ["Casablanca", "4,500 + 120", "4,620"],
            ["Rabat", "1,800", "1,800"],
            ["Fes", "250", "250"],
            ["Tanger", "2,200", "2,200"],
        ], [150, 190, 165],
    ),
    Spacer(1, 5),
    p("Across the four cities, the sample dataset sums to <b>8,870</b>. Casablanca is the largest total in this small input; "
      "the result is a simple demonstration of grouping and summing rather than a claim about real market activity.", "Small"),
    Spacer(1, 7),
    figure("sales-result-focus.png", "SalesAnalysis printed the grouped totals and shut down successfully.", max_h=240),
    PageBreak(),
]

story += [
    section("07", "Cluster monitoring and task placement"),
    p("Before submission, the Master JSON endpoint reported two alive workers. The completed application record "
      "for <font name='DejaVuMono'>SalesAnalysis</font> shows state <b>FINISHED</b>, two allocated cores and a "
      "nine-second duration. Worker logs show executors launched on both private addresses: "
      "10.0.0.222 and 10.0.0.99."),
    figure("08-sales-analysis-monitoring.png", "Master status record for the completed SalesAnalysis application.", max_h=210),
    figure("12-spark-master-web-ui.png", "Spark Master UI with completed application history and two active workers.", max_h=285),
    note("Reading the UI", "The UI may retain older worker registrations as DEAD after a service restart. "
         "The live worker count and each row’s state identify current capacity; historical rows are not extra active nodes."),
    PageBreak(),
]

story += [
    section("08", "Following the job through the cluster"),
    p("The Master log records the application registration and the two executor launches. It assigned executor 0 to "
      "10.0.0.222 and executor 1 to 10.0.0.99. The corresponding worker logs confirm that each machine received a launch request."),
    sub("Master schedules both executors"),
    figure("master-executor-log-focus.png", "Master log: SalesAnalysis registered and executors launched on both worker hosts.", max_h=125),
    sub("Each Worker receives its executor"),
    figure("worker1-executor-log-focus.png", "spark-worker1 log: launch request for executor 0.", max_h=35),
    figure("worker2-executor-log-focus.png", "spark-worker2 log: launch request for executor 1.", max_h=35),
    note("Why executors stop", "The job used client deploy mode. When the driver finished and stopped its Spark session, Spark asked the executors to shut down and the workers cleaned up their local application directories. This is normal completion behavior; the application record is FINISHED and spark-submit returned exit code 0."),
    PageBreak(),
]

story += [
    section("09", "Checking private-network connectivity"),
    p("Spark uses the Master’s cluster port for worker registration, and workers also need a route back to the client-mode driver. "
      "We checked both directions with short TCP connection probes. The Master-to-Worker probes used the RPC ports shown by the Master "
      "because those ports are dynamically assigned at worker startup."),
    sub("Workers can reach the Master on port 7077"),
    figure("tcp-worker1-focus.png", "spark-worker1 connected successfully to 10.0.0.41:7077.", max_h=65),
    figure("tcp-worker2-focus.png", "spark-worker2 connected successfully to 10.0.0.41:7077.", max_h=65),
    sub("Master can reach each advertised Worker RPC port"),
    figure("tcp-master-focus.png", "Connections to the current worker RPC ports both succeeded.", max_h=85),
    note("What this confirms", "These checks confirm the tested TCP paths at the time of capture. They complement the UI and worker logs, which show that the services registered and ran the application."),
    PageBreak(),
]

story += [
    section("10", "Controlled shutdown"),
    p("To observe the cluster lifecycle, we stopped both Worker services. The Master remained healthy but had no active workers. "
      "The Web UI reflected the same state: zero alive workers and the earlier application history still available."),
    figure("zero-workers-focus.png", "Master JSON: zero alive workers while the Master status remains ALIVE.", max_h=105),
    figure("25-web-ui-workers-stopped.png", "Master Web UI after the workers were stopped.", max_h=280),
    sub("Stop and restart the Master service"),
    figure("master-stopped-focus.png", "Spark Master stopped; Hadoop daemons remain listed by JPS.", max_h=170),
    PageBreak(),
]

story += [
    section("10.1", "Restart and recovery"),
    p("We started the Master and then started each Worker with the Master URL. JPS showed a Worker process on both worker VMs, "
      "and the Master endpoint returned two alive workers with no active applications. The final Web UI provides a visual check of the recovered cluster."),
    sub("Master and Worker services return"),
    figure("master-started-focus.png", "Spark Master started on spark-master.", max_h=75),
    figure("worker1-started-focus.png", "Spark Worker started on spark-worker1.", max_h=65),
    figure("worker2-started-focus.png", "Spark Worker started on spark-worker2.", max_h=65),
    sub("Confirm the recovered cluster"),
    figure("master-two-workers-focus.png", "Master JSON reports both worker addresses as ALIVE.", max_h=95),
    PageBreak(),
]

story += [
    section("10.2", "Final Web UI confirmation"),
    p("The last screenshot is the visual sign-off after recovery. It shows the Master as ALIVE, both workers as ALIVE, "
      "two total cores and 4.0 GiB of worker memory. No application is running, so the cluster is idle and ready for the next team run."),
    figure("31-spark-master-web-ui-after-restart.png", "Final recovered cluster: both workers are alive and available.", max_h=300),
    PageBreak(),
]

story += [
    section("11", "What the team verified"),
    data_table(
        ["Check", "Observed result"],
        [
            ["Runtime", "Java 17 and Spark 4.3.0 on the shared cluster"],
            ["Cluster membership", "One Master and two Workers; each Worker contributes 1 core and 2 GiB"],
            ["Generated-data app", "Completed with exit code 0; count = 1,000,000"],
            ["CSV app", "Completed with exit code 0; grouped totals match the five input rows"],
            ["Distribution", "Sales application executors were started on both Worker private IPs"],
            ["Lifecycle", "Workers were stopped and restarted; final UI showed 2 Workers ALIVE"],
        ], [145, 360],
    ),
    Spacer(1, 11),
    sub("Takeaway"),
    p("The two applications make the cluster behavior concrete: the count job exercises a generated DataFrame, "
      "while SalesAnalysis reads a real CSV and performs a distributed aggregation. The Master UI confirms resource "
      "registration, and worker logs confirm where executors ran. Together, the code output and cluster evidence "
      "show a complete build, deploy, run and recovery cycle."),
    sub("Files included with this report"),
    code_block('''java_spark_app/
  pom.xml
  sales.csv
  src/main/java/com/example/SparkApplication.java
  src/main/java/com/example/SalesAnalysis.java
  target/spark-java-app-1.0.jar
  evidence/       # terminal, UI, log and connectivity captures
  deliverables/
    build_report.py
    assets/        # ENSET and Université Hassan II logos
    Java_Spark_Cluster_Team_Report.pdf''', small=True),
    Spacer(1, 8),
    note("Reproduction", "Build from the project root with <font name='DejaVuMono'>mvn -q -DskipTests package</font>. "
         "Then submit either class using the Master URL <font name='DejaVuMono'>spark://10.0.0.41:7077</font>."),
    PageBreak(),
]

story += [
    section("Appendix A", "SparkApplication code capture"),
    p("This Carbon capture presents the generated-data application used in the first run. "
      "The complete source listing follows in Appendix C."),
    figure("carbon_spark_application.png", "SparkApplication snippet prepared in Carbon.", max_h=300),
    PageBreak(),
]

story += [
    section("Appendix B", "SalesAnalysis code capture"),
    p("This Carbon capture shows the CSV reader and city-level aggregation. The complete source listing is "
      "reproduced in Appendix D."),
    figure("carbon_sales_analysis.png", "SalesAnalysis snippet prepared in Carbon.", max_h=560),
    PageBreak(),
]

story += [
    section("Appendix C", "SparkApplication.java source"),
    p("The complete source from the project is included below. The Carbon screenshot in Appendix A is a visual "
      "code excerpt; this listing preserves the full file text."),
    code_block(read_source("src/main/java/com/example/SparkApplication.java")),
    PageBreak(),
]

story += [
    section("Appendix D", "SalesAnalysis.java source"),
    p("The optional first command-line argument overrides the default CSV URI, allowing the same JAR to read "
      "another path. This is the complete project source."),
    code_block(read_source("src/main/java/com/example/SalesAnalysis.java")),
    PageBreak(),
]

story += [
    section("Appendix E", "Input and Maven configuration examples"),
    sub("sales.csv"),
    code_block(read_source("sales.csv")),
    Spacer(1, 10),
    sub("pom.xml build and dependency excerpt"),
    code_block('''<properties>
    <maven.compiler.release>17</maven.compiler.release>
    <spark.version>4.3.0</spark.version>
    <scala.binary.version>2.13</scala.binary.version>
</properties>

<dependency>
    <groupId>org.apache.spark</groupId>
    <artifactId>spark-sql_${scala.binary.version}</artifactId>
    <version>${spark.version}</version>
    <scope>provided</scope>
</dependency>''', small=True),
    Spacer(1, 9),
    p("The complete Maven file also includes the Spark Core dependency and Java compiler plugin. "
      "Spark dependencies use <font name='DejaVuMono'>provided</font> scope because Spark is installed on the cluster."),
    sub("Source files in the project"),
    data_table(
        ["Path", "Role in the lab"],
        [
            ["src/main/java/com/example/SparkApplication.java", "Generated range and count"],
            ["src/main/java/com/example/SalesAnalysis.java", "CSV read and city-level sum"],
            ["sales.csv", "Five rows; CITY and PRICE are the aggregation fields"],
            ["pom.xml", "Build identity, Java release and Spark dependencies"],
        ], [315, 190],
    ),
    Spacer(1, 11),
    p("Report prepared for Group 3 · Master SDIA · ENSET Mohammedia", "Small"),
]


if __name__ == "__main__":
    TeamReport(str(OUTPUT)).build(story)
    print(OUTPUT)
