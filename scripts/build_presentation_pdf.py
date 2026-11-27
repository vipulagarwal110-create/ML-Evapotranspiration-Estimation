import os
import sys
from reportlab.lib.pagesizes import landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
)
from reportlab.pdfgen import canvas

# Widescreen 16:9 dimensions: 11 x 6.1875 inches (792 x 445.5 pt) or standard 792 x 500
SLIDE_W = 792
SLIDE_H = 445.5

class SlideCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(SlideCanvas, self).__init__(*args, **kwargs)
        self.pages = []

    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self.pages)
        for state in self.pages:
            self.__dict__.update(state)
            self.draw_slide_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_slide_decorations(self, total_pages):
        self.saveState()
        # Slide 1 and last slide have special dark background
        if self._pageNumber == 1 or self._pageNumber == total_pages:
            self.setFillColor(colors.HexColor('#004B87'))
            self.rect(0, 0, SLIDE_W, SLIDE_H, fill=True, stroke=False)
        else:
            # Header banner
            self.setFillColor(colors.HexColor('#004B87'))
            self.rect(0, SLIDE_H - 45, SLIDE_W, 45, fill=True, stroke=False)
            
            # Footer banner
            self.setFillColor(colors.HexColor('#0F172A'))
            self.rect(0, 0, SLIDE_W, 20, fill=True, stroke=False)
            
            # Footer text
            self.setFont("Helvetica", 7.5)
            self.setFillColor(colors.HexColor('#CBD5E1'))
            self.drawString(30, 6, "IEEE Conference Presentation | ML-Based Evapotranspiration Estimation | November 2026")
            self.drawRightString(SLIDE_W - 30, 6, f"Slide {self._pageNumber} of {total_pages}")
            
        self.restoreState()

def generate_presentation_pdf(output_pdf_path):
    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=(SLIDE_W, SLIDE_H),
        leftMargin=30,
        rightMargin=30,
        topMargin=15,
        bottomMargin=25
    )

    styles = getSampleStyleSheet()

    title_slide_title = ParagraphStyle(
        'TTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        alignment=1,
        textColor=colors.white,
        spaceAfter=12
    )
    
    title_slide_sub = ParagraphStyle(
        'TSub',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=13,
        leading=16,
        alignment=1,
        textColor=colors.HexColor('#BAE6FD'),
        spaceAfter=20
    )

    title_slide_meta = ParagraphStyle(
        'TMeta',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        alignment=1,
        textColor=colors.HexColor('#E2E8F0')
    )

    slide_heading = ParagraphStyle(
        'SHead',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=16,
        textColor=colors.white,
        spaceBefore=0,
        spaceAfter=15
    )

    card_heading = ParagraphStyle(
        'CHead',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=13,
        textColor=colors.HexColor('#004B87'),
        spaceBefore=4,
        spaceAfter=4
    )

    bullet_style = ParagraphStyle(
        'SBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=3,
        spaceAfter=3
    )

    eq_style = ParagraphStyle(
        'SEq',
        parent=styles['Normal'],
        fontName='Courier-Bold',
        fontSize=9.5,
        leading=13,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=5,
        spaceAfter=5
    )

    th_style = ParagraphStyle(
        'STh',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        alignment=1,
        textColor=colors.white
    )

    td_style = ParagraphStyle(
        'STd',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        alignment=1,
        textColor=colors.HexColor('#0F172A')
    )

    td_bold = ParagraphStyle(
        'STdB',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=9.5,
        alignment=1,
        textColor=colors.HexColor('#004B87')
    )

    story = []

    # =========================================================================
    # SLIDE 1: Title
    # =========================================================================
    story.append(Spacer(1, 45))
    story.append(Paragraph("Machine Learning-Based Evapotranspiration Estimation for Precision Irrigation", title_slide_title))
    story.append(Paragraph("Estimating Daily ET<sub>0</sub> Under Limited Meteorological Data via SVR & Random Forest", title_slide_sub))
    story.append(Paragraph("<b>Author:</b> Vipul Agarwal & Research Team<br/>Department of Computer Science & Engineering (AIML Specialization)<br/>Hisar, Haryana, India &bull; vipulagarwal110@gmail.com<br/><b>Date:</b> November 2026", title_slide_meta))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 2: Presentation Outline
    # =========================================================================
    story.append(Paragraph("Presentation Outline", slide_heading))
    story.append(Spacer(1, 10))
    outline_data = [
        [Paragraph("<b>01. Problem & Motivation</b>", card_heading), Paragraph("Agricultural freshwater crisis, FAO-56 sensor barrier, and core research question.", bullet_style)],
        [Paragraph("<b>02. Methodology & Formulation</b>", card_heading), Paragraph("14-year NASA POWER dataset (5,113 days), physical FAO-56 PM target verified against pyet.", bullet_style)],
        [Paragraph("<b>03. Experimental Setup</b>", card_heading), Paragraph("3 reduced sensor configurations, strict 11-yr train vs 3-yr test chronological holdout.", bullet_style)],
        [Paragraph("<b>04. Benchmark Results</b>", card_heading), Paragraph("Quantitative comparisons (MAE, RMSE, R²), SVR aerodynamic leap (R² = 0.953).", bullet_style)],
        [Paragraph("<b>05. Visual Analysis & Features</b>", card_heading), Paragraph("Scatter plots, 3-year time-series tracking, and Random Forest Gini ranking.", bullet_style)],
        [Paragraph("<b>06. Hardware Deployment & Cost</b>", card_heading), Paragraph("95% sensor cost reduction ($2,500 → $90), edge microcontroller feasibility.", bullet_style)]
    ]
    t_outline = Table(outline_data, colWidths=[200, 500])
    t_outline.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
    ]))
    story.append(t_outline)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 3: Problem & Motivation
    # =========================================================================
    story.append(Paragraph("Problem Statement & Motivation", slide_heading))
    story.append(Spacer(1, 10))
    p_data = [
        [
            Paragraph("<b>Agricultural Water Scarcity:</b><br/>Over 70% of global freshwater withdrawals are consumed by agricultural irrigation. Precision irrigation is imperative to prevent crop water stress and water waste.<br/><br/>"
                      "<b>Reference Evapotranspiration (ET<sub>0</sub>):</b><br/>Represents evaporative water loss from reference grass. It is the fundamental input for crop irrigation scheduling (ET<sub>c</sub> = K<sub>c</sub> &times; ET<sub>0</sub>).<br/><br/>"
                      "<b>The Sensor Gap:</b><br/>The FAO-56 Penman-Monteith physical standard requires net solar radiation (R<sub>n</sub>), relative humidity (RH), wind speed (u<sub>2</sub>), and temperature (T).<br/><br/>"
                      "<b>Economic Barrier:</b><br/>Solar pyranometers cost $1,500 to $3,500 each and suffer optical fouling and calibration drift, making standard weather stations virtually absent on smallholder farms.", bullet_style),
            Paragraph("<b>CORE RESEARCH QUESTION:</b><br/><br/>"
                      "Can machine learning accurately estimate daily ET<sub>0</sub> using <b>ONLY low-cost sensors</b> (Temperature, Relative Humidity, Wind Speed) while completely eliminating expensive solar radiation instrumentation?<br/><br/>"
                      "<b>KEY ANSWER:</b><br/>"
                      "<b>YES!</b> Support Vector Regression (SVR with RBF kernel) achieves <b>R<sup>2</sup> = 0.953</b> and <b>RMSE = 0.478 mm/day</b>, capturing 95.3% of target variance without a pyranometer.", bullet_style)
        ]
    ]
    t_prob = Table(p_data, colWidths=[420, 290])
    t_prob.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BACKGROUND', (0,0), (0,0), colors.HexColor('#F8FAFC')),
        ('BACKGROUND', (1,0), (1,0), colors.HexColor('#EEF2FF')),
        ('BOX', (0,0), (0,0), 1, colors.HexColor('#CBD5E1')),
        ('BOX', (1,0), (1,0), 1.5, colors.HexColor('#004B87')),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_prob)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 4: Methodology & Formulation
    # =========================================================================
    story.append(Paragraph("Target Formulation: FAO-56 Penman-Monteith", slide_heading))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Standard Physical Reference Equation (FAO-56 Penman-Monteith):", card_heading))
    story.append(Paragraph("ET<sub>0</sub> = [ 0.408 &Delta; (R<sub>n</sub> - G) + &gamma; (900 / (T<sub>mean</sub> + 273)) u<sub>2</sub> (e<sub>s</sub> - e<sub>a</sub>) ]  /  [ &Delta; + &gamma; (1 + 0.34 u<sub>2</sub>) ]", eq_style))
    story.append(Spacer(1, 6))

    m_data = [
        [
            Paragraph("<b>Thermodynamic Parameters:</b><br/>"
                      "&bull; <b>&Delta;:</b> Vapor pressure curve slope (kPa/&deg;C)<br/>"
                      "&bull; <b>R<sub>n</sub>:</b> Net solar radiation flux (MJ/m<sup>2</sup>/d)<br/>"
                      "&bull; <b>G &approx; 0:</b> Daily soil heat flux density<br/>"
                      "&bull; <b>&gamma;:</b> Psychrometric constant (0.0657 kPa/&deg;C at 215 m)<br/>"
                      "&bull; <b>u<sub>2</sub>:</b> Horizontal wind velocity at 2 m (m/s)<br/>"
                      "&bull; <b>(e<sub>s</sub> - e<sub>a</sub>):</b> Vapor pressure deficit (kPa)", bullet_style),
            Paragraph("<b>Dataset & Rigorous Validation:</b><br/>"
                      "&bull; <b>14 Years Data:</b> 2010–2023 (5,113 consecutive days)<br/>"
                      "&bull; <b>Location:</b> Hisar, Haryana (29.15&deg;N, 75.72&deg;E, elevation 215 m)<br/>"
                      "&bull; <b>Source:</b> NASA POWER Agroclimatology API<br/>"
                      "&bull; <b>Zero Missing Values:</b> Fully audited physical bounds<br/>"
                      "&bull; <b>Verified:</b> Exact numerical convergence with Python <i>pyet</i> library (&lt;0.00012 mm/d err)<br/>"
                      "&bull; <b>Holdout:</b> 2010–2020 Train (80%) vs 2021–2023 Test (20%)", bullet_style)
        ]
    ]
    t_m = Table(m_data, colWidths=[350, 360])
    t_m.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (0,0), 1, colors.HexColor('#CBD5E1')),
        ('BOX', (1,0), (1,0), 1, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_m)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 5: Results Table
    # =========================================================================
    story.append(Paragraph("Empirical Results: Full Benchmark Comparison", slide_heading))
    story.append(Spacer(1, 6))

    res_table_data = [
        [Paragraph("<b>Configuration</b>", th_style), Paragraph("<b>Model Architecture</b>", th_style), Paragraph("<b>MAE (mm/d)</b>", th_style), Paragraph("<b>RMSE (mm/d)</b>", th_style), Paragraph("<b>R<sup>2</sup> Score</b>", th_style)],
        [Paragraph("Config 1 (Temp Only)", td_style), Paragraph("Linear Regression", td_style), Paragraph("0.763", td_style), Paragraph("0.997", td_style), Paragraph("0.797", td_style)],
        [Paragraph("Config 1 (Temp Only)", td_style), Paragraph("<b>SVR (RBF Kernel)</b>", td_bold), Paragraph("<b>0.647</b>", td_bold), Paragraph("<b>0.873</b>", td_bold), Paragraph("<b>0.844</b>", td_bold)],
        [Paragraph("Config 1 (Temp Only)", td_style), Paragraph("Random Forest", td_style), Paragraph("0.705", td_style), Paragraph("0.946", td_style), Paragraph("0.817", td_style)],
        [Paragraph("Config 2 (Temp + RH)", td_style), Paragraph("Linear Regression", td_style), Paragraph("0.708", td_style), Paragraph("0.929", td_style), Paragraph("0.823", td_style)],
        [Paragraph("Config 2 (Temp + RH)", td_style), Paragraph("<b>SVR (RBF Kernel)</b>", td_bold), Paragraph("<b>0.630</b>", td_bold), Paragraph("<b>0.852</b>", td_bold), Paragraph("<b>0.852</b>", td_bold)],
        [Paragraph("Config 2 (Temp + RH)", td_style), Paragraph("Random Forest", td_style), Paragraph("0.673", td_style), Paragraph("0.907", td_style), Paragraph("0.832", td_style)],
        [Paragraph("<b>Config 3 (T + RH + Wind) ★</b>", td_bold), Paragraph("Linear Regression", td_bold), Paragraph("0.498", td_bold), Paragraph("0.662", td_bold), Paragraph("0.910", td_bold)],
        [Paragraph("<b>Config 3 (T + RH + Wind) ★</b>", td_bold), Paragraph("<b>SVR (RBF Kernel) ★</b>", td_bold), Paragraph("<b>0.354</b>", td_bold), Paragraph("<b>0.478</b>", td_bold), Paragraph("<b>0.953</b>", td_bold)],
        [Paragraph("<b>Config 3 (T + RH + Wind) ★</b>", td_bold), Paragraph("Random Forest", td_bold), Paragraph("0.384", td_bold), Paragraph("0.501", td_bold), Paragraph("0.949", td_bold)],
        [Paragraph("Config 4 (Full Upper Bound)", td_style), Paragraph("Linear Regression", td_style), Paragraph("0.342", td_style), Paragraph("0.501", td_style), Paragraph("0.949", td_style)],
        [Paragraph("Config 4 (Full Upper Bound)", td_style), Paragraph("SVR (RBF Kernel)", td_style), Paragraph("0.079", td_style), Paragraph("0.108", td_style), Paragraph("0.998", td_style)],
        [Paragraph("Config 4 (Full Upper Bound)", td_style), Paragraph("Random Forest", td_style), Paragraph("0.172", td_style), Paragraph("0.233", td_style), Paragraph("0.989", td_style)],
    ]
    t_res = Table(res_table_data, colWidths=[170, 200, 110, 110, 120])
    t_res.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#004B87')),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('BACKGROUND', (0,8), (-1,8), colors.HexColor('#FEF3C7')), # Highlight SVR Config 3
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_res)
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>★ Major Discovery:</b> SVR on Config 3 reaches <b>R<sup>2</sup> = 0.953</b>, reducing RMSE by <b>43.9%</b> compared to Config 2. Aerodynamic wind advection is the decisive missing link.", card_heading))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 6: Visual Comparison Chart
    # =========================================================================
    story.append(Paragraph("Visual Comparison Across Configurations", slide_heading))
    story.append(Spacer(1, 8))
    fig1 = 'reports/figures/model_comparison_metrics.png'
    if os.path.exists(fig1):
        v_data = [
            [
                Image(fig1, width=440, height=270),
                Paragraph("<b>Key Empirical Findings:</b><br/><br/>"
                          "&bull; <b>Progressive R<sup>2</sup> Growth:</b><br/>"
                          "Config 1 (0.844) &rarr; Config 2 (0.852) &rarr; Config 3 (0.953) &rarr; Config 4 (0.998).<br/><br/>"
                          "&bull; <b>SVR Consistent Outperformance:</b><br/>"
                          "SVR outperforms Random Forest across all configurations due to smooth non-linear RBF kernel modeling of thermodynamic state transitions.<br/><br/>"
                          "&bull; <b>Wind Advection Significance:</b><br/>"
                          "Adding wind speed causes a 0.101 leap in R<sup>2</sup> and slashes RMSE from 0.852 to 0.478 mm/day.", bullet_style)
            ]
        ]
        t_v = Table(v_data, colWidths=[450, 270])
        t_v.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
        story.append(t_v)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 7: Scatter & Time-Series
    # =========================================================================
    story.append(Paragraph("Prediction Fidelity: Scatter & Time-Series Dynamics", slide_heading))
    story.append(Spacer(1, 8))
    fig2 = 'reports/figures/predicted_vs_actual_scatter.png'
    fig3 = 'reports/figures/timeseries_prediction_overlay.png'
    if os.path.exists(fig2) and os.path.exists(fig3):
        f_data = [
            [
                Image(fig2, width=350, height=240),
                Image(fig3, width=360, height=240)
            ],
            [
                Paragraph("<b>Predicted vs. Actual Scatter:</b> Tight distribution along 1:1 line confirms minimal residual bias.", td_style),
                Paragraph("<b>3-Year Chronological Holdout:</b> Accurately captures seasonal peaks (&gt;8 mm/d) and winter minimums.", td_style)
            ]
        ]
        t_f = Table(f_data, colWidths=[355, 365])
        t_f.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('ALIGN', (0,1), (-1,1), 'CENTER')]))
        story.append(t_f)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 8: Feature Importance
    # =========================================================================
    story.append(Paragraph("Feature Importance & Physical Interpretation", slide_heading))
    story.append(Spacer(1, 8))
    fig4 = 'reports/figures/feature_importance.png'
    if os.path.exists(fig4):
        fi_data = [
            [
                Image(fig4, width=390, height=265),
                Paragraph("<b>Random Forest Gini Split Ranking:</b><br/><br/>"
                          "&bull; <b>Max Temperature (82.43%):</b><br/>"
                          "Dominant predictor. Acts as an empirical mathematical surrogate for solar radiation and sensible heat flux.<br/><br/>"
                          "&bull; <b>Wind Speed (12.89%):</b><br/>"
                          "Decisive aerodynamic force. Drives turbulent boundary-layer water vapor dissipation in arid/semi-arid regions.<br/><br/>"
                          "&bull; <b>Relative Humidity (3.82%):</b><br/>"
                          "Dictates the vapor pressure deficit gradient (e<sub>s</sub> - e<sub>a</sub>).<br/><br/>"
                          "&bull; <b>Min Temperature (0.86%):</b><br/>"
                          "Governs nocturnal baseline and dewpoint temperature.", bullet_style)
            ]
        ]
        t_fi = Table(fi_data, colWidths=[400, 320])
        t_fi.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
        story.append(t_fi)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 9: Practical Hardware Deployment
    # =========================================================================
    story.append(Paragraph("Practical Deployment: Hardware Cost vs. Accuracy", slide_heading))
    story.append(Spacer(1, 8))

    cost_data = [
        [Paragraph("<b>Configuration</b>", th_style), Paragraph("<b>Sensor Hardware Required</b>", th_style), Paragraph("<b>Est. Cost ($)</b>", th_style), Paragraph("<b>Achieved R<sup>2</sup></b>", th_style), Paragraph("<b>RMSE (mm/d)</b>", th_style)],
        [Paragraph("Config 1 (Temp Only)", td_style), Paragraph("Digital Thermistor / DS18B20", td_style), Paragraph("$15 - $25", td_style), Paragraph("0.844", td_style), Paragraph("0.873", td_style)],
        [Paragraph("Config 2 (Temp + RH)", td_style), Paragraph("Digital Temp/RH (DHT22 / SHT31)", td_style), Paragraph("$25 - $45", td_style), Paragraph("0.852", td_style), Paragraph("0.852", td_style)],
        [Paragraph("<b>Config 3 (T + RH + Wind) ★</b>", td_bold), Paragraph("<b>DHT22 + 3-Cup Pulse Anemometer</b>", td_bold), Paragraph("<b>$60 - $120</b>", td_bold), Paragraph("<b>0.953</b>", td_bold), Paragraph("<b>0.478</b>", td_bold)],
        [Paragraph("Config 4 (Full Standard)", td_style), Paragraph("Standard Weather Station + Pyranometer", td_style), Paragraph("$1,800 - $3,500", td_style), Paragraph("0.998", td_style), Paragraph("0.108", td_style)],
    ]
    t_cost = Table(cost_data, colWidths=[150, 240, 100, 110, 110])
    t_cost.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#004B87')),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('BACKGROUND', (0,3), (-1,3), colors.HexColor('#FEF3C7')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_cost)
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>Real-World Deployment Takeaways:</b><br/>"
                           "&bull; <b>>95% Cost Reduction:</b> Eliminating the $2,000+ pyranometer allows manufacturing smart IoT irrigation nodes for &lt;$100.<br/>"
                           "&bull; <b>Robustness & Longevity:</b> Anemometers and thermistors require minimal recalibration compared to optical pyranometers which suffer severe dust fouling in farming environments.<br/>"
                           "&bull; <b>Agronomic Precision:</b> An RMSE of 0.478 mm/day corresponds to &lt;0.5 Liters of water per m<sup>2</sup> per day, well within crop soil buffering tolerances.", bullet_style))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 10: Conclusion & Future Directions
    # =========================================================================
    story.append(Paragraph("Conclusion & Future Research Directions", slide_heading))
    story.append(Spacer(1, 10))

    conc_data = [
        [
            Paragraph("<b>Summary of Contributions:</b><br/><br/>"
                      "1. <b>Rigorous Benchmark:</b> Validated 14 years of daily FAO-56 PM calculations against <i>pyet</i>.<br/><br/>"
                      "2. <b>SVR Superiority:</b> Support Vector Regression with RBF kernel excels at modeling continuous thermodynamic gradients (R<sup>2</sup> = 0.953).<br/><br/>"
                      "3. <b>Decisive Role of Wind:</b> Aerodynamic advection is essential for accurate evapotranspiration modeling in semi-arid zones.<br/><br/>"
                      "4. <b>Hardware Feasibility:</b> Precision irrigation does not require expensive solar pyranometers.", bullet_style),
            Paragraph("<b>Future Research Directions:</b><br/><br/>"
                      "1. <b>Edge Microcontroller Porting:</b> Deploy the trained SVR model onto an ESP32 or Raspberry Pi Pico via TinyML for real-time solar-powered valve actuation.<br/><br/>"
                      "2. <b>Agro-Climatic Transferability:</b> Evaluate cross-regional generalization across coastal, humid, and mountainous Indian agro-ecological zones.<br/><br/>"
                      "3. <b>Satellite Integration:</b> Combine ground sensor ET<sub>0</sub> with Sentinel-2 NDVI imagery to compute automated crop-specific irrigation water requirements (ET<sub>c</sub>).", bullet_style)
        ]
    ]
    t_conc = Table(conc_data, colWidths=[355, 365])
    t_conc.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BACKGROUND', (0,0), (0,0), colors.HexColor('#F8FAFC')),
        ('BACKGROUND', (1,0), (1,0), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_conc)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 11: Thank You
    # =========================================================================
    story.append(Spacer(1, 80))
    story.append(Paragraph("Thank You!", title_slide_title))
    story.append(Paragraph("Questions & Discussion", title_slide_sub))
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>Project Repository:</b> github.com/vipulagarwal110-create/ML-Evapotranspiration-Estimation<br/><b>Dataset:</b> NASA POWER Agroclimatology (Hisar, Haryana, India)", title_slide_meta))

    doc.build(story, canvasmaker=SlideCanvas)
    print(f"Presentation PDF successfully generated at: {output_pdf_path}")

if __name__ == '__main__':
    out_dir = 'reports'
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'IEEE_Presentation.pdf')
    generate_presentation_pdf(out_path)
