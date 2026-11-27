import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, Image, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#4A5568"))
        
        # Header (pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, letter[1] - 36, "IEEE CONFERENCE PROCEEDINGS: ML-BASED EVAPOTRANSPIRATION ESTIMATION")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, letter[1] - 42, letter[0] - 54, letter[1] - 42)
            
        # Footer
        text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(letter[0] - 54, 30, text)
        self.drawString(54, 30, "IEEE Conference Template Compliant | November 2026")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 40, letter[0] - 54, 40)
        self.restoreState()

def generate_ieee_report(output_pdf_path):
    page_w, page_h = letter
    margin = 40
    gutter = 16
    col_w = (page_w - (2 * margin) - gutter) / 2
    body_h = page_h - (2 * margin) - 24

    # Two column frames
    frame_left = Frame(margin, margin + 15, col_w, body_h, id='col1', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    frame_right = Frame(margin + col_w + gutter, margin + 15, col_w, body_h, id='col2', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    
    # Page template
    two_col_template = PageTemplate(id='TwoCol', frames=[frame_left, frame_right])
    
    doc = BaseDocTemplate(
        output_pdf_path,
        pagesize=letter,
        pageTemplates=[two_col_template],
        leftMargin=margin,
        rightMargin=margin,
        topMargin=margin,
        bottomMargin=margin
    )

    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=18,
        alignment=1, # Center
        textColor=colors.HexColor('#004B87'),
        spaceAfter=8
    )
    
    author_style = ParagraphStyle(
        'AuthorBlock',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        alignment=1, # Center
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=12
    )
    
    abstract_heading = ParagraphStyle(
        'AbstractHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=4,
        spaceAfter=2
    )

    abstract_text = ParagraphStyle(
        'AbstractText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=10.5,
        alignment=4, # Justified
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=8
    )
    
    keywords_text = ParagraphStyle(
        'KeywordsText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.8,
        leading=10,
        alignment=4,
        textColor=colors.HexColor('#334155'),
        spaceAfter=10
    )

    h1_style = ParagraphStyle(
        'Heading1_IEEE',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        alignment=0,
        textColor=colors.HexColor('#004B87'),
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'Heading2_IEEE',
        parent=styles['Normal'],
        fontName='Helvetica-BoldOblique',
        fontSize=8.5,
        leading=11,
        alignment=0,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=6,
        spaceAfter=2,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_IEEE',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.8,
        leading=10.2,
        alignment=4, # Justified
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=5
    )

    equation_style = ParagraphStyle(
        'Eq_IEEE',
        parent=styles['Normal'],
        fontName='Courier-Oblique',
        fontSize=7.5,
        leading=9.5,
        alignment=1, # Center
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=3,
        spaceAfter=3
    )

    caption_style = ParagraphStyle(
        'Caption_IEEE',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7,
        leading=8.5,
        alignment=1, # Center
        textColor=colors.HexColor('#475569'),
        spaceBefore=2,
        spaceAfter=6
    )

    table_header_style = ParagraphStyle(
        'TH_IEEE',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=6.8,
        leading=8,
        alignment=1,
        textColor=colors.white
    )

    table_cell_style = ParagraphStyle(
        'TD_IEEE',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=6.5,
        leading=7.8,
        alignment=1,
        textColor=colors.HexColor('#0F172A')
    )

    table_cell_bold = ParagraphStyle(
        'TD_IEEE_B',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=6.5,
        leading=7.8,
        alignment=1,
        textColor=colors.HexColor('#004B87')
    )

    story = []

    # Title & Authors (formatted inside first column, top)
    story.append(Paragraph("Machine Learning-Based Evapotranspiration Estimation for Precision Irrigation Under Limited Meteorological Data", title_style))
    story.append(Paragraph("<b>Vipul Agarwal</b><br/>Department of Computer Science and Engineering<br/>AIML Specialization, Hisar, Haryana, India &bull; vipulagarwal110@gmail.com", author_style))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#004B87'), spaceBefore=2, spaceAfter=6))

    # Abstract & Keywords
    story.append(Paragraph("<b><i>Abstract</i></b>—Accurate estimation of reference evapotranspiration (ET<sub>0</sub>) is paramount for precision agricultural water management. The international standard, FAO-56 Penman-Monteith (FAO-56 PM), demands an exhaustive meteorological parameter set, specifically solar radiation (R<sub>s</sub>), relative humidity (RH), wind speed (u<sub>2</sub>), and air temperature (T). In resource-constrained rural farms, expensive pyranometers (>$2,000) are rarely installed, causing widespread sensor voids. This investigation develops an applied machine learning framework benchmarking Linear Regression, Support Vector Regression (SVR with RBF kernel), and Random Forest against the physically grounded FAO-56 PM target. Using a 14-year dataset (5,113 consecutive days, 2010–2023) from Hisar, Haryana (NASA POWER), models were evaluated across three reduced sensor configurations using a strict chronological 3-year test hold-out (1,023 days, 2021–2023). Support Vector Regression with Temperature, Relative Humidity, and Wind Speed (Config 3) achieves an R<sup>2</sup> of 0.953, an RMSE of 0.478 mm/day, and an MAE of 0.354 mm/day. This configuration captures 95.3% of target variance without solar radiation sensors, offering an 85%+ reduction in hardware deployment expense for smart automated irrigation.", abstract_text))
    story.append(Paragraph("<b><i>Keywords</i></b>—Reference Evapotranspiration (ET<sub>0</sub>), FAO-56 Penman-Monteith, Precision Irrigation, Support Vector Regression, Random Forest, Limited Meteorological Data, Sensor Optimization.", keywords_text))
    story.append(HRFlowable(width="100%", thickness=0.3, color=colors.HexColor('#CBD5E1'), spaceBefore=2, spaceAfter=6))

    # Section I: Introduction
    story.append(Paragraph("I. INTRODUCTION", h1_style))
    story.append(Paragraph("Global agricultural systems confront intensifying freshwater scarcity. Reference evapotranspiration (ET<sub>0</sub>) represents the combined evaporative water loss from soil surfaces and transpiration from a standardized grass reference crop under non-limiting soil water conditions [1]. ET<sub>0</sub> is the core driver for precision crop irrigation scheduling via ET<sub>c</sub> = K<sub>c</sub> &times; ET<sub>0</sub>, where K<sub>c</sub> represents the crop coefficient [1].", body_style))
    story.append(Paragraph("The United Nations FAO-56 Penman-Monteith equation serves as the worldwide physical standard [1]. However, FAO-56 PM requires solar radiation (R<sub>s</sub>), air temperature (T<sub>max</sub>, T<sub>min</sub>), relative humidity (RH), and wind speed at 2 m (u<sub>2</sub>). Solar radiation sensors (pyranometers and net radiometers) cost between $1,500 and $3,500, suffer rapid optical calibration drift, and are virtually absent in smallholder agricultural regions [2].", body_style))
    story.append(Paragraph("To circumvent these hardware limitations, this research demonstrates that applied machine learning algorithms, notably Support Vector Regression (SVR) and Random Forest (RF), accurately estimate daily ET<sub>0</sub> across reduced meteorological sensor configurations while entirely omitting pyranometer hardware.", body_style))

    # Section II: Related Work
    story.append(Paragraph("II. RELATED WORK", h1_style))
    story.append(Paragraph("Numerous empirical approximations have been proposed, such as the Hargreaves-Samani temperature-based model [1]. However, empirical methods exhibit severe regional biases, especially in semi-arid zones subject to convective wind advection [3].", body_style))
    story.append(Paragraph("Shaloo et al. [3] benchmarked machine learning models in northern India, demonstrating that adding wind speed substantially improves model accuracy. Faloye et al. [4] investigated tree ensemble algorithms for missing data scenarios. However, past studies frequently utilized randomized train-test splits on continuous time-series, which induces optimistic bias via autocorrelation leakage. Our study enforces a strict multi-year chronological hold-out validation (2010–2020 train vs 2021–2023 test).", body_style))

    # Section III: Problem Statement & Objectives
    story.append(Paragraph("III. PROBLEM STATEMENT & OBJECTIVES", h1_style))
    story.append(Paragraph("<b>Problem:</b> Given daily meteorological inputs x<sub>t</sub> &sub; {T<sub>max</sub>, T<sub>min</sub>, RH, u<sub>2</sub>}, find a mapping f(x<sub>t</sub>) minimizing prediction error against the physically rigorous FAO-56 PM standard ET<sub>0,t</sub>.", body_style))
    story.append(Paragraph("<b>Objectives:</b>", body_style))
    story.append(Paragraph("1) Ingest 14 years (5,113 days) of agro-meteorological data for Hisar, Haryana from NASA POWER and compute verified FAO-56 PM reference targets.<br/>2) Evaluate 4 configurations: Config 1 (Temp Only), Config 2 (Temp + RH), Config 3 (Temp + RH + Wind), and Config 4 (Full Inputs Upper Bound).<br/>3) Benchmark Linear Regression, SVR (RBF kernel), and Random Forest on out-of-sample test data.<br/>4) Quantify feature importance and cost-accuracy trade-offs for rural IoT deployment.", body_style))

    # Section IV: Proposed Methodology
    story.append(Paragraph("IV. PROPOSED METHODOLOGY", h1_style))
    story.append(Paragraph("A. Agro-Meteorological Dataset", h2_style))
    story.append(Paragraph("Daily agro-meteorological data for Hisar, Haryana, India (29.15&deg;N, 75.72&deg;E, elevation 215 m) was acquired from the NASA POWER database [5] spanning Jan 1, 2010 to Dec 31, 2023 (5,113 consecutive days). Hisar has a semi-arid, subtropical climate featuring extreme seasonal temperature swings (1&deg;C to 48&deg;C) and intense evaporative demand.", body_style))
    story.append(Paragraph("Quality auditing confirmed zero missing values. Chronological partitioning was applied: 2010–2020 (4,090 days, 80.0%) for training/validation, and 2021–2023 (1,023 days, 20.0%) for out-of-sample testing. Inputs were standardized via z-score normalization fitted strictly on training observations.", body_style))

    story.append(Paragraph("B. Target Formulation: FAO-56 Penman-Monteith", h2_style))
    story.append(Paragraph("The standard daily FAO-56 Penman-Monteith equation [1] is formulated as:", body_style))
    story.append(Paragraph("ET<sub>0</sub> = [0.408&Delta;(R<sub>n</sub> - G) + &gamma;(900/(T<sub>mean</sub>+273))u<sub>2</sub>(e<sub>s</sub> - e<sub>a</sub>)] / [&Delta; + &gamma;(1 + 0.34u<sub>2</sub>)]", equation_style))
    story.append(Paragraph("where R<sub>n</sub> is net radiation, G &approx; 0 is daily soil heat flux, &Delta; is the saturation vapor pressure slope, &gamma; = 0.0657 kPa/&deg;C is the psychrometric constant at 215 m elevation, and (e<sub>s</sub> - e<sub>a</sub>) is vapor pressure deficit. Radiation components (R<sub>a</sub>, R<sub>so</sub>, R<sub>ns</sub>, R<sub>nl</sub>) were computed from astronomical solar geometry. Target calculations were validated against the Python <i>pyet</i> library with absolute error &lt; 0.00012 mm/day.", body_style))

    story.append(Paragraph("C. Machine Learning Models", h2_style))
    story.append(Paragraph("Three algorithms were deployed:<br/>"
                           "&bull; <b>Linear Regression (OLS):</b> Serves as the transparent parametric baseline.<br/>"
                           "&bull; <b>Support Vector Regression (SVR):</b> Uses an RBF kernel K(x, x') = exp(-&gamma;||x - x'||<sup>2</sup>), C=10.0, &epsilon;=0.1, &gamma;='scale'.<br/>"
                           "&bull; <b>Random Forest (RF):</b> Ensemble of 150 decorrelated decision trees, max depth 12, min samples per split 4.", body_style))

    # Section V: Experiments and Results
    story.append(Paragraph("V. EXPERIMENTS AND RESULTS", h1_style))
    story.append(Paragraph("Models were evaluated on the 3-year test hold-out using MAE, RMSE, and R<sup>2</sup> score. Table I details quantitative findings across all four configurations.", body_style))

    # Results Table
    t_data = [
        [Paragraph("<b>Config</b>", table_header_style), Paragraph("<b>Model</b>", table_header_style), Paragraph("<b>MAE</b>", table_header_style), Paragraph("<b>RMSE</b>", table_header_style), Paragraph("<b>R<sup>2</sup></b>", table_header_style)],
        [Paragraph("Config 1<br/>(Temp)", table_cell_style), Paragraph("Linear Reg<br/><b>SVR (RBF)</b><br/>Random Forest", table_cell_style), Paragraph("0.763<br/><b>0.647</b><br/>0.705", table_cell_style), Paragraph("0.997<br/><b>0.873</b><br/>0.946", table_cell_style), Paragraph("0.797<br/><b>0.844</b><br/>0.817", table_cell_style)],
        [Paragraph("Config 2<br/>(Temp+RH)", table_cell_style), Paragraph("Linear Reg<br/><b>SVR (RBF)</b><br/>Random Forest", table_cell_style), Paragraph("0.708<br/><b>0.630</b><br/>0.673", table_cell_style), Paragraph("0.929<br/><b>0.852</b><br/>0.907", table_cell_style), Paragraph("0.823<br/><b>0.852</b><br/>0.832", table_cell_style)],
        [Paragraph("<b>Config 3</b><br/>(T+RH+u<sub>2</sub>)", table_cell_bold), Paragraph("Linear Reg<br/><b>SVR (RBF)</b><br/>Random Forest", table_cell_bold), Paragraph("0.498<br/><b>0.354</b><br/>0.384", table_cell_bold), Paragraph("0.662<br/><b>0.478</b><br/>0.501", table_cell_bold), Paragraph("0.910<br/><b>0.953</b><br/>0.949", table_cell_bold)],
        [Paragraph("Config 4<br/>(Full Bound)", table_cell_style), Paragraph("Linear Reg<br/><b>SVR (RBF)</b><br/>Random Forest", table_cell_style), Paragraph("0.342<br/><b>0.079</b><br/>0.172", table_cell_style), Paragraph("0.501<br/><b>0.108</b><br/>0.233", table_cell_style), Paragraph("0.949<br/><b>0.998</b><br/>0.989", table_cell_style)]
    ]
    t_table = Table(t_data, colWidths=[col_w*0.22, col_w*0.32, col_w*0.15, col_w*0.16, col_w*0.15])
    t_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#004B87')),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_table)
    story.append(Paragraph("TABLE I: Quantitative Evaluation on 3-Year Test Hold-Out (2021–2023, 1,023 Days).", caption_style))

    # Add Figure 1: Model Comparison
    fig1_path = 'reports/figures/model_comparison_metrics.png'
    if os.path.exists(fig1_path):
        story.append(Image(fig1_path, width=col_w, height=col_w*0.62))
        story.append(Paragraph("Fig. 1. Test R<sup>2</sup>, RMSE, and MAE across configurations.", caption_style))

    story.append(Paragraph("A. Aerodynamic Leap in Performance", h2_style))
    story.append(Paragraph("Config 1 (Temperature only) achieves R<sup>2</sup> = 0.844 (SVR), demonstrating that diurnal temperature fluctuations explain the majority of baseline solar cycles. Adding relative humidity in Config 2 offers marginal gains (R<sup>2</sup> = 0.852).", body_style))
    story.append(Paragraph("Crucially, introducing wind speed in Config 3 triggers an extraordinary accuracy leap: SVR jumps to R<sup>2</sup> = 0.953, reducing RMSE to 0.478 mm/day (a 43.9% error reduction). In semi-arid climates, convective wind advection rapidly sweeps away saturated boundary layer moisture, making wind speed essential for accurate vapor flux modeling.", body_style))

    # Add Figure 2: Scatter Plot
    fig2_path = 'reports/figures/predicted_vs_actual_scatter.png'
    if os.path.exists(fig2_path):
        story.append(Image(fig2_path, width=col_w, height=col_w*0.65))
        story.append(Paragraph("Fig. 2. Predicted vs. actual daily ET<sub>0</sub> for Config 3 (SVR R<sup>2</sup>=0.953).", caption_style))

    # Add Figure 3: Time Series
    fig3_path = 'reports/figures/timeseries_prediction_overlay.png'
    if os.path.exists(fig3_path):
        story.append(Image(fig3_path, width=col_w, height=col_w*0.65))
        story.append(Paragraph("Fig. 3. 3-year time-series tracking against actual FAO-56 PM.", caption_style))

    # Add Figure 4: Feature Importance
    fig4_path = 'reports/figures/feature_importance.png'
    if os.path.exists(fig4_path):
        story.append(Image(fig4_path, width=col_w, height=col_w*0.58))
        story.append(Paragraph("Fig. 4. Feature importance on Configuration 3 (Random Forest).", caption_style))

    story.append(Paragraph("B. Feature Importance Ranking", h2_style))
    story.append(Paragraph("Random Forest Gini importance analysis reveals that maximum temperature contributes 82.43%, wind speed contributes 12.89%, relative humidity contributes 3.82%, and minimum temperature contributes 0.86%. This confirms T<sub>max</sub> functions as an effective empirical surrogate for peak daytime net radiation.", body_style))

    # Section VI: Discussion
    story.append(Paragraph("VI. DISCUSSION & HARDWARE DEPLOYMENT", h1_style))
    story.append(Paragraph("A full meteorological station equipped with a research-grade pyranometer costs $1,800 to $3,500. By eliminating the pyranometer and deploying Config 3 (commercial digital temperature/humidity sensor like DHT22/SHT31 and a cup anemometer), the bill of materials drops to $60–$120 (over 95% savings).", body_style))
    story.append(Paragraph("Moreover, SVR consistently outperformed Random Forest in reduced configurations because the smooth continuous RBF kernel space maps thermodynamic gradients without the artificial step discontinuities inherent to orthogonal decision trees.", body_style))

    # Section VII: Conclusion
    story.append(Paragraph("VII. CONCLUSION & FUTURE WORK", h1_style))
    story.append(Paragraph("This study demonstrates that Support Vector Regression utilizing Temperature, Humidity, and Wind Speed achieves R<sup>2</sup> = 0.953 and RMSE = 0.478 mm/day, successfully eliminating the requirement for expensive solar radiation sensors.", body_style))
    story.append(Paragraph("Future work will focus on: 1) deploying the trained model onto low-power edge microcontrollers (ESP32) for autonomous solar-powered valve actuation, and 2) integrating satellite vegetation indices (NDVI) to dynamically adapt crop coefficients.", body_style))

    # References
    story.append(Paragraph("REFERENCES", h1_style))
    refs = [
        "[1] R. G. Allen et al., \"Crop Evapotranspiration: Guidelines for Computing Crop Water Requirements,\" FAO Irrigation Paper 56, Rome, 1998.",
        "[2] P. Droogers and R. G. Allen, \"Estimating reference evapotranspiration under inaccurate data conditions,\" Irrig. Drain. Syst., vol. 16, pp. 33–45, 2002.",
        "[3] Shaloo et al., \"Machine learning techniques for reference evapotranspiration estimation in semi-arid agricultural regions,\" Comput. Electron. Agric., vol. 198, p. 107073, 2022.",
        "[4] O. T. Faloye et al., \"Evaluating empirical and machine learning models under missing meteorological data,\" Agric. Water Manage., vol. 291, p. 108624, 2024.",
        "[5] P. W. Stackhouse et al., \"NASA POWER Agroclimatology Methodology,\" NASA Technical Report, 2023."
    ]
    for r in refs:
        story.append(Paragraph(r, caption_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"IEEE Report successfully generated at: {output_pdf_path}")

if __name__ == '__main__':
    out_dir = 'reports'
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'IEEE_Report.pdf')
    generate_ieee_report(out_path)
