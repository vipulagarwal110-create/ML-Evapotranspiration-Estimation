import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation(pptx_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme colors (IEEE Madrid Theme)
    c_ieee_blue = RGBColor(0, 75, 135)
    c_dark_slate = RGBColor(15, 23, 42)
    c_light_bg = RGBColor(248, 250, 252)
    c_white = RGBColor(255, 255, 255)
    c_accent_blue = RGBColor(2, 132, 199)
    c_gray = RGBColor(100, 116, 139)
    c_card_bg = RGBColor(241, 245, 249)

    def add_header(slide, title_text, section_text=None):
        # Header banner
        header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1))
        header.fill.solid()
        header.fill.fore_color.rgb = c_ieee_blue
        header.line.fill.background()

        # Title text
        txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.15), Inches(11.7), Inches(0.8))
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Calibri'
        p.font.size = Pt(26)
        p.font.bold = True
        p.font.color.rgb = c_white

        if section_text:
            p2 = tf.add_paragraph()
            p2.text = section_text.upper()
            p2.font.name = 'Calibri'
            p2.font.size = Pt(11)
            p2.font.color.rgb = RGBColor(186, 230, 253)

        # Footer banner
        footer = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.1), Inches(13.333), Inches(0.4))
        footer.fill.solid()
        footer.fill.fore_color.rgb = c_dark_slate
        footer.line.fill.background()

        ftBox = slide.shapes.add_textbox(Inches(0.8), Inches(7.1), Inches(11.7), Inches(0.35))
        ftf = ftBox.text_frame
        fp = ftf.paragraphs[0]
        fp.text = "IEEE Conference Presentation | ML-Based Evapotranspiration Estimation | November 2026"
        fp.font.name = 'Calibri'
        fp.font.size = Pt(10)
        fp.font.color.rgb = RGBColor(203, 213, 225)

    # -------------------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = c_ieee_blue
    bg1.line.fill.background()

    card1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.2), Inches(10.933), Inches(5.1))
    card1.fill.solid()
    card1.fill.fore_color.rgb = c_white
    card1.line.color.rgb = RGBColor(226, 232, 240)

    tbox1 = s1.shapes.add_textbox(Inches(1.6), Inches(1.6), Inches(10.133), Inches(4.3))
    tf1 = tbox1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "Machine Learning-Based Evapotranspiration Estimation for Precision Irrigation"
    p.font.name = 'Calibri'
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    p_sub = tf1.add_paragraph()
    p_sub.text = "Accurate Daily ET₀ Modeling Under Limited Meteorological Data via SVR & Random Forest"
    p_sub.font.name = 'Calibri'
    p_sub.font.size = Pt(18)
    p_sub.font.color.rgb = c_accent_blue
    p_sub.space_before = Pt(10)

    p_div = tf1.add_paragraph()
    p_div.text = "―" * 45
    p_div.font.size = Pt(14)
    p_div.font.color.rgb = RGBColor(203, 213, 225)
    p_div.space_before = Pt(8)

    p_auth = tf1.add_paragraph()
    p_auth.text = "Author: Vipul Agarwal & Research Team\nDepartment of Computer Science & Engineering (AIML Specialization)\nHisar, Haryana, India | Contact: vipulagarwal110@gmail.com"
    p_auth.font.name = 'Calibri'
    p_auth.font.size = Pt(14)
    p_auth.font.color.rgb = c_dark_slate
    p_auth.space_before = Pt(12)

    # -------------------------------------------------------------------------
    # SLIDE 2: Presentation Outline
    # -------------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Presentation Outline", "Table of Contents")
    
    box2 = s2.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(10.9), Inches(5.0))
    tf2 = box2.text_frame
    tf2.word_wrap = True
    
    sections = [
        ("01", "Problem & Motivation", "Agricultural freshwater crisis, FAO-56 PM sensor barrier, and research objectives."),
        ("02", "Methodology & Target Formulation", "14-year NASA POWER dataset (Hisar), FAO-56 Penman-Monteith physical target verified with pyet."),
        ("03", "Experimental Setup & Configurations", "3 reduced sensor configurations, strict 11-yr train vs 3-yr test chronological holdout."),
        ("04", "Empirical Results & Benchmarks", "Quantitative comparisons (MAE, RMSE, R²), SVR aerodynamic leap (R² = 0.953)."),
        ("05", "Visual Analysis & Feature Importance", "Scatter plots, 3-year time-series tracking, and Random Forest Gini ranking."),
        ("06", "Hardware Deployment & Conclusion", "95% sensor cost reduction ($2,500 → $90), edge microcontroller feasibility.")
    ]
    
    for i, (num, title, desc) in enumerate(sections):
        p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
        p.text = f"{num}.  {title} — {desc}"
        p.font.name = 'Calibri'
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = c_ieee_blue if i % 2 == 0 else c_dark_slate
        p.space_before = Pt(12)

    # -------------------------------------------------------------------------
    # SLIDE 3: Problem and Motivation
    # -------------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Problem Statement & Motivation", "Section 1: Problem & Motivation")

    # Left card
    card3_l = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(7.5), Inches(5.2))
    card3_l.fill.solid()
    card3_l.fill.fore_color.rgb = c_card_bg
    card3_l.line.color.rgb = RGBColor(203, 213, 225)

    tb3_l = s3.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(7.1), Inches(4.8))
    tf3_l = tb3_l.text_frame
    tf3_l.word_wrap = True

    pts = [
        ("Global Agricultural Water Crisis:", "Over 70% of global freshwater withdrawals are consumed by agricultural irrigation. Climate change accelerates water stress, demanding precision water management."),
        ("Reference Evapotranspiration (ET₀):", "ET₀ quantifies the total evaporative loss from reference grass. It is the fundamental multiplier for crop water demand: ET_c = K_c × ET₀."),
        ("The Sensor Gap:", "The FAO-56 Penman-Monteith physical standard requires net solar radiation (R_n), relative humidity (RH), wind speed (u₂), and temperature (T)."),
        ("Economic Barrier:", "Research-grade solar pyranometers cost $1,500 to $3,500 and require frequent skilled recalibration, making standard weather stations virtually absent on smallholder farms.")
    ]
    for i, (heading, body) in enumerate(pts):
        p = tf3_l.paragraphs[0] if i == 0 else tf3_l.add_paragraph()
        p.text = f"• {heading} {body}"
        p.font.name = 'Calibri'
        p.font.size = Pt(13)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(8)

    # Right card: Callout
    card3_r = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.6), Inches(1.5), Inches(3.9), Inches(5.2))
    card3_r.fill.solid()
    card3_r.fill.fore_color.rgb = c_ieee_blue
    card3_r.line.fill.background()

    tb3_r = s3.shapes.add_textbox(Inches(8.8), Inches(1.9), Inches(3.5), Inches(4.4))
    tf3_r = tb3_r.text_frame
    tf3_r.word_wrap = True
    
    p = tf3_r.paragraphs[0]
    p.text = "CORE RESEARCH QUESTION"
    p.font.name = 'Calibri'
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RGBColor(186, 230, 253)

    p2 = tf3_r.add_paragraph()
    p2.text = "Can modern machine learning accurately estimate daily ET₀ using ONLY low-cost thermal, humidity, and anemometer sensors ($60–$120) while completely omitting expensive solar radiation instrumentation?"
    p2.font.name = 'Calibri'
    p2.font.size = Pt(14)
    p2.font.color.rgb = c_white
    p2.space_before = Pt(14)

    p3 = tf3_r.add_paragraph()
    p3.text = "Answer: YES!\nSVR achieves R² = 0.953 and RMSE = 0.478 mm/day, preserving 95.3% variance explanation without pyranometers."
    p3.font.name = 'Calibri'
    p3.font.size = Pt(13)
    p3.font.bold = True
    p3.font.color.rgb = RGBColor(254, 240, 138)
    p3.space_before = Pt(16)

    # -------------------------------------------------------------------------
    # SLIDE 4: Methodology & Target Formulation
    # -------------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Target Formulation: FAO-56 Penman-Monteith", "Section 2: Methodology")

    card4_t = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(1.6))
    card4_t.fill.solid()
    card4_t.fill.fore_color.rgb = RGBColor(238, 242, 255)
    card4_t.line.color.rgb = c_ieee_blue

    tb4_t = s4.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(1.3))
    tf4_t = tb4_t.text_frame
    tf4_t.word_wrap = True
    p = tf4_t.paragraphs[0]
    p.text = "Standard Physical Reference Equation (FAO-56 Penman-Monteith):"
    p.font.name = 'Calibri'
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    p_eq = tf4_t.add_paragraph()
    p_eq.text = "ET₀ = [ 0.408 Δ (R_n - G) + γ (900 / (T_mean + 273)) u₂ (e_s - e_a) ]  /  [ Δ + γ (1 + 0.34 u₂) ]"
    p_eq.font.name = 'Consolas'
    p_eq.font.size = Pt(15)
    p_eq.font.bold = True
    p_eq.font.color.rgb = c_dark_slate
    p_eq.space_before = Pt(6)

    # Columns below
    card4_l = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.3), Inches(5.6), Inches(3.5))
    card4_l.fill.solid()
    card4_l.fill.fore_color.rgb = c_card_bg
    card4_l.line.color.rgb = RGBColor(203, 213, 225)

    tb4_l = s4.shapes.add_textbox(Inches(1.0), Inches(3.4), Inches(5.2), Inches(3.2))
    tf4_l = tb4_l.text_frame
    tf4_l.word_wrap = True
    p = tf4_l.paragraphs[0]
    p.text = "Physical Thermodynamic Components:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    items = [
        "Δ: Slope of vapor pressure curve (kPa/°C)",
        "R_n: Net solar radiation flux at surface (MJ/m²/d)",
        "G ≈ 0: Soil heat flux density (daily time step)",
        "γ: Psychrometric constant (0.0657 kPa/°C at 215 m)",
        "u₂: 2-meter wind velocity (m/s)",
        "(e_s - e_a): Atmospheric vapor pressure deficit (kPa)"
    ]
    for it in items:
        p = tf4_l.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(4)

    card4_r = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(3.3), Inches(5.6), Inches(3.5))
    card4_r.fill.solid()
    card4_r.fill.fore_color.rgb = c_card_bg
    card4_r.line.color.rgb = RGBColor(203, 213, 225)

    tb4_r = s4.shapes.add_textbox(Inches(7.1), Inches(3.4), Inches(5.2), Inches(3.2))
    tf4_r = tb4_r.text_frame
    tf4_r.word_wrap = True
    p = tf4_r.paragraphs[0]
    p.text = "Dataset & Validation Engine:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    items_r = [
        "14 Complete Years: 2010 to 2023 (5,113 consecutive days).",
        "Location: Hisar, Haryana (29.15°N, 75.72°E, Elev. 215m).",
        "NASA POWER Agro-meteorology API (0 missing records).",
        "Numerical Verification: Benchmarked against standard Python pyet package (Max difference < 0.00012 mm/day).",
        "Chronological Partitioning: 2010–2020 Train (80%) vs 2021–2023 Out-of-Sample Test (20%)."
    ]
    for it in items_r:
        p = tf4_r.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(4)

    # -------------------------------------------------------------------------
    # SLIDE 5: Reduced Sensor Configurations & ML Models
    # -------------------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Sensor Configurations & Model Architectures", "Section 3: Experimental Setup")

    configs = [
        ("Config 1: Temp Only", "T_max, T_min", "$15 - $25", "Basic thermistor / DS18B20"),
        ("Config 2: Temp + RH", "T_max, T_min, RH", "$25 - $45", "Digital temp & humidity (DHT22/SHT31)"),
        ("Config 3: Temp+RH+Wind", "T_max, T_min, RH, u₂", "$60 - $120", "DHT22 + 3-cup pulse anemometer"),
        ("Config 4: Full (Upper Bound)", "T_max, T_min, RH, u₂, R_s", "$1,800 - $3,500", "Full station + research pyranometer")
    ]
    for i, (cname, feats, cost, sens) in enumerate(configs):
        x = 0.8 + i * 2.98
        card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.5), Inches(2.8), Inches(2.6))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg if i != 2 else RGBColor(238, 242, 255)
        card.line.color.rgb = c_ieee_blue if i == 2 else RGBColor(203, 213, 225)
        card.line.width = Pt(2) if i == 2 else Pt(1)

        tb = s5.shapes.add_textbox(Inches(x + 0.1), Inches(1.6), Inches(2.6), Inches(2.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = cname
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = c_ieee_blue if i != 2 else RGBColor(2, 132, 199)

        p2 = tf.add_paragraph()
        p2.text = f"Features:\n{feats}\n\nHardware Cost:\n{cost}\n\nHardware:\n{sens}"
        p2.font.size = Pt(11)
        p2.font.color.rgb = c_dark_slate
        p2.space_before = Pt(6)

    # Models below
    card_m = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.3), Inches(11.733), Inches(2.5))
    card_m.fill.solid()
    card_m.fill.fore_color.rgb = c_white
    card_m.line.color.rgb = RGBColor(203, 213, 225)

    tb_m = s5.shapes.add_textbox(Inches(1.0), Inches(4.4), Inches(11.3), Inches(2.3))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True
    p = tf_m.paragraphs[0]
    p.text = "Machine Learning Algorithms Benchmarked:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    models_info = [
        ("Ordinary Least Squares Linear Regression (LR):", "Standard parametric baseline for transparent interpretability."),
        ("Support Vector Regression (SVR):", "Radial Basis Function (RBF) kernel with C=10.0, ε=0.1, γ='scale'. Solves non-linear dual optimization in reproducing kernel Hilbert space."),
        ("Random Forest Regressor (RF):", "Ensemble of 150 decorrelated decision trees, maximum depth 12, minimum samples per split 4. Provides non-parametric Gini feature importances.")
    ]
    for mname, mdesc in models_info:
        p = tf_m.add_paragraph()
        p.text = f"• {mname} {mdesc}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(4)

    # -------------------------------------------------------------------------
    # SLIDE 6: Results Table
    # -------------------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Empirical Results: Full Benchmark Comparison", "Section 4: Results")

    # Add Table
    rows, cols = 13, 5
    left, top, width, height = Inches(0.8), Inches(1.4), Inches(11.733), Inches(4.8)
    table_shape = s6.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table

    headers = ["Configuration", "Model Architecture", "MAE (mm/day)", "RMSE (mm/day)", "R² Score"]
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_ieee_blue
        for p in cell.text_frame.paragraphs:
            p.font.name = 'Calibri'
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = c_white
            p.alignment = PP_ALIGN.CENTER

    results_data = [
        ("Config 1 (Temp Only)", "Linear Regression", "0.763", "0.997", "0.797"),
        ("Config 1 (Temp Only)", "SVR (RBF Kernel)", "0.647", "0.873", "0.844"),
        ("Config 1 (Temp Only)", "Random Forest", "0.705", "0.946", "0.817"),
        ("Config 2 (Temp + RH)", "Linear Regression", "0.708", "0.929", "0.823"),
        ("Config 2 (Temp + RH)", "SVR (RBF Kernel)", "0.630", "0.852", "0.852"),
        ("Config 2 (Temp + RH)", "Random Forest", "0.673", "0.907", "0.832"),
        ("Config 3 (Temp + RH + Wind)", "Linear Regression", "0.498", "0.662", "0.910"),
        ("Config 3 (Temp + RH + Wind)", "SVR (RBF Kernel) ★", "0.354", "0.478", "0.953"),
        ("Config 3 (Temp + RH + Wind)", "Random Forest", "0.384", "0.501", "0.949"),
        ("Config 4 (Full Upper Bound)", "Linear Regression", "0.342", "0.501", "0.949"),
        ("Config 4 (Full Upper Bound)", "SVR (RBF Kernel)", "0.079", "0.108", "0.998"),
        ("Config 4 (Full Upper Bound)", "Random Forest", "0.172", "0.233", "0.989"),
    ]

    for i, row in enumerate(results_data):
        is_highlight = "★" in row[1]
        for j, val in enumerate(row):
            cell = table.cell(i + 1, j)
            cell.text = val
            cell.fill.solid()
            if is_highlight:
                cell.fill.fore_color.rgb = RGBColor(254, 243, 199)
            elif (i // 3) % 2 == 0:
                cell.fill.fore_color.rgb = c_white
            else:
                cell.fill.fore_color.rgb = RGBColor(241, 245, 249)

            for p in cell.text_frame.paragraphs:
                p.font.name = 'Calibri'
                p.font.size = Pt(10)
                p.font.color.rgb = c_dark_slate if not is_highlight else c_ieee_blue
                if is_highlight:
                    p.font.bold = True
                p.alignment = PP_ALIGN.CENTER if j >= 2 else PP_ALIGN.LEFT

    callout = s6.shapes.add_textbox(Inches(0.8), Inches(6.3), Inches(11.733), Inches(0.6))
    ctf = callout.text_frame
    cp = ctf.paragraphs[0]
    cp.text = "★ Key Discovery: Config 3 SVR achieves R² = 0.953, RMSE = 0.478 mm/day. Adding Wind Speed reduces error by 43.9% over Config 2."
    cp.font.name = 'Calibri'
    cp.font.size = Pt(12)
    cp.font.bold = True
    cp.font.color.rgb = c_ieee_blue

    # -------------------------------------------------------------------------
    # SLIDE 7: Visual Benchmark Chart
    # -------------------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Model Comparison Across Sensor Configurations", "Section 4: Results")

    fig1 = 'reports/figures/model_comparison_metrics.png'
    if os.path.exists(fig1):
        s7.shapes.add_picture(fig1, Inches(0.8), Inches(1.4), width=Inches(7.2))

    card7 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.3), Inches(1.4), Inches(4.2), Inches(5.4))
    card7.fill.solid()
    card7.fill.fore_color.rgb = c_card_bg
    card7.line.color.rgb = RGBColor(203, 213, 225)

    tb7 = s7.shapes.add_textbox(Inches(8.5), Inches(1.6), Inches(3.8), Inches(5.0))
    tf7 = tb7.text_frame
    tf7.word_wrap = True
    p = tf7.paragraphs[0]
    p.text = "Performance Highlights:"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    insights = [
        ("Progressive R² Escalation:", "Config 1 (0.844) → Config 2 (0.852) → Config 3 (0.953) → Config 4 (0.998)."),
        ("SVR Supremacy:", "SVR consistently outperforms Random Forest across all reduced input sets due to continuous kernel mapping."),
        ("The Wind Factor:", "Wind speed accounts for the vast majority of aerodynamic vapor removal, driving RMSE from 0.852 down to 0.478 mm/d.")
    ]
    for h, b in insights:
        p = tf7.add_paragraph()
        p.text = f"• {h} {b}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(10)

    # -------------------------------------------------------------------------
    # SLIDE 8: Prediction Fidelity: Scatter & Time-Series
    # -------------------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Prediction Fidelity: Scatter & Time-Series Dynamics", "Section 4: Results")

    fig2 = 'reports/figures/predicted_vs_actual_scatter.png'
    fig3 = 'reports/figures/timeseries_prediction_overlay.png'
    
    if os.path.exists(fig2):
        s8.shapes.add_picture(fig2, Inches(0.8), Inches(1.4), width=Inches(5.6))
    if os.path.exists(fig3):
        s8.shapes.add_picture(fig3, Inches(6.8), Inches(1.4), width=Inches(5.7))

    tb8 = s8.shapes.add_textbox(Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.9))
    tf8 = tb8.text_frame
    tf8.word_wrap = True
    p = tf8.paragraphs[0]
    p.text = "Left: Tight scatter distribution along identity line (1:1) verifies unbiased predictions across low and peak ranges.\nRight: 3-year chronological hold-out tracking captures extreme summer peak demand (>8 mm/day) and winter troughs (<2 mm/day)."
    p.font.size = Pt(11)
    p.font.color.rgb = c_dark_slate

    # -------------------------------------------------------------------------
    # SLIDE 9: Feature Importance
    # -------------------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Feature Importance: Physical Interpretation", "Section 5: Discussion")

    fig4 = 'reports/figures/feature_importance.png'
    if os.path.exists(fig4):
        s9.shapes.add_picture(fig4, Inches(0.8), Inches(1.4), width=Inches(6.2))

    card9 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.3), Inches(1.4), Inches(5.2), Inches(5.4))
    card9.fill.solid()
    card9.fill.fore_color.rgb = c_card_bg
    card9.line.color.rgb = RGBColor(203, 213, 225)

    tb9 = s9.shapes.add_textbox(Inches(7.5), Inches(1.6), Inches(4.8), Inches(5.0))
    tf9 = tb9.text_frame
    tf9.word_wrap = True
    p = tf9.paragraphs[0]
    p.text = "Random Forest Gini Split Weights:"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    fi_items = [
        ("Max Temperature (82.43%):", "Strongest predictor. Functions as an effective thermodynamic proxy for peak solar irradiance and sensible heat."),
        ("Wind Speed (12.89%):", "Critical aerodynamic driver. Sweeps away saturated boundary layer air in arid/semi-arid regions."),
        ("Relative Humidity (3.82%):", "Governs the vapor pressure deficit gradient (e_s - e_a)."),
        ("Min Temperature (0.86%):", "Informs nocturnal cooling baseline and dew point reference.")
    ]
    for h, b in fi_items:
        p = tf9.add_paragraph()
        p.text = f"• {h} {b}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(8)

    # -------------------------------------------------------------------------
    # SLIDE 10: Hardware Feasibility & Practical Deployment
    # -------------------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Practical Deployment: Cost vs. Accuracy Trade-Off", "Section 5: Hardware Feasibility")

    # Table of cost
    rows10, cols10 = 5, 4
    t_shape10 = s10.shapes.add_table(rows10, cols10, Inches(0.8), Inches(1.5), Inches(11.733), Inches(2.2))
    table10 = t_shape10.table

    h10 = ["Configuration", "Required Sensor Hardware", "Approximate Cost ($)", "Achieved R²"]
    for j, h in enumerate(h10):
        cell = table10.cell(0, j)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_ieee_blue
        for p in cell.text_frame.paragraphs:
            p.font.name = 'Calibri'
            p.font.size = Pt(12)
            p.font.bold = True
            p.font.color.rgb = c_white
            p.alignment = PP_ALIGN.CENTER

    data10 = [
        ("Config 1 (Temp Only)", "Digital Thermistor / DS18B20", "$15 - $25", "0.844"),
        ("Config 2 (Temp + RH)", "DHT22 / SHT31 Sensor", "$25 - $45", "0.852"),
        ("Config 3 (Temp + RH + Wind) ★", "DHT22 + 3-Cup Anemometer", "$60 - $120", "0.953"),
        ("Config 4 (Full Standard)", "Full Weather Station + Pyranometer", "$1,800 - $3,500", "0.998")
    ]
    for i, row in enumerate(data10):
        is_rec = "★" in row[0]
        for j, val in enumerate(row):
            cell = table10.cell(i + 1, j)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(254, 243, 199) if is_rec else c_white
            for p in cell.text_frame.paragraphs:
                p.font.name = 'Calibri'
                p.font.size = Pt(11)
                p.font.color.rgb = c_ieee_blue if is_rec else c_dark_slate
                if is_rec:
                    p.font.bold = True
                p.alignment = PP_ALIGN.CENTER if j >= 2 else PP_ALIGN.LEFT

    # Deployment Advantages
    card10_b = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.0), Inches(11.733), Inches(2.8))
    card10_b.fill.solid()
    card10_b.fill.fore_color.rgb = c_card_bg
    card10_b.line.color.rgb = RGBColor(203, 213, 225)

    tb10_b = s10.shapes.add_textbox(Inches(1.0), Inches(4.1), Inches(11.3), Inches(2.6))
    tf10_b = tb10_b.text_frame
    tf10_b.word_wrap = True
    p = tf10_b.paragraphs[0]
    p.text = "Key Real-World Deployment Advantages:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    advs = [
        ("Over 95% Capital Cost Savings:", "Eliminating the $2,000+ pyranometer enables mass production of intelligent irrigation nodes at <$100 per unit."),
        ("Low Maintenance & High Durability:", "Optical solar radiometers suffer from dust fouling, bird droppings, and calibration drift. Cup anemometers and sealed thermistors require virtually zero ongoing maintenance."),
        ("Agronomic Precision:", "An RMSE of 0.478 mm/day equates to <0.5 Liters of water per square meter per day, well within root-zone buffering capacity for commercial crops.")
    ]
    for h, b in advs:
        p = tf10_b.add_paragraph()
        p.text = f"• {h} {b}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(6)

    # -------------------------------------------------------------------------
    # SLIDE 11: Conclusion & Future Work
    # -------------------------------------------------------------------------
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Conclusion & Future Research Directions", "Section 6: Conclusion")

    card11_l = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.2))
    card11_l.fill.solid()
    card11_l.fill.fore_color.rgb = c_card_bg
    card11_l.line.color.rgb = RGBColor(203, 213, 225)

    tb11_l = s11.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.2), Inches(4.8))
    tf11_l = tb11_l.text_frame
    tf11_l.word_wrap = True
    p = tf11_l.paragraphs[0]
    p.text = "Summary of Key Contributions:"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    c_items = [
        "Rigorous physical target calculation: 14 years (5,113 days) of FAO-56 PM reference data validated against pyet.",
        "SVR with RBF kernel excels at modeling continuous thermodynamic gradients, achieving R² = 0.953 under Config 3.",
        "Demonstrated that wind speed is non-negotiable for high-fidelity ET₀ estimation in semi-arid zones.",
        "Proved that precision smart irrigation controllers do not require expensive solar pyranometers."
    ]
    for it in c_items:
        p = tf11_l.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(10)

    card11_r = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.2))
    card11_r.fill.solid()
    card11_r.fill.fore_color.rgb = c_card_bg
    card11_r.line.color.rgb = RGBColor(203, 213, 225)

    tb11_r = s11.shapes.add_textbox(Inches(7.1), Inches(1.7), Inches(5.2), Inches(4.8))
    tf11_r = tb11_r.text_frame
    tf11_r.word_wrap = True
    p = tf11_r.paragraphs[0]
    p.text = "Future Work & Extensions:"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_ieee_blue

    f_items = [
        "Edge Microcontroller Porting: Compile the trained SVR model via TinyML (TensorFlow Lite / MicroPython) onto an ESP32 for standalone field operation.",
        "Agro-Climatic Generalization: Evaluate model transferability across coastal, humid, and mountainous Indian agro-ecological zones.",
        "Remote Sensing Integration: Couple local sensor ET₀ with Sentinel-2 NDVI imagery to compute automated, crop-specific water requirements (ET_c)."
    ]
    for it in f_items:
        p = tf11_r.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark_slate
        p.space_before = Pt(10)

    # -------------------------------------------------------------------------
    # SLIDE 12: Thank You Slide
    # -------------------------------------------------------------------------
    s12 = prs.slides.add_slide(blank_layout)
    bg12 = s12.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg12.fill.solid()
    bg12.fill.fore_color.rgb = c_ieee_blue
    bg12.line.fill.background()

    tbox12 = s12.shapes.add_textbox(Inches(1.5), Inches(2.2), Inches(10.333), Inches(3.2))
    tf12 = tbox12.text_frame
    tf12.word_wrap = True
    p = tf12.paragraphs[0]
    p.text = "Thank You!"
    p.font.name = 'Calibri'
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = c_white
    p.alignment = PP_ALIGN.CENTER

    p2 = tf12.add_paragraph()
    p2.text = "Questions & Discussion"
    p2.font.name = 'Calibri'
    p2.font.size = Pt(24)
    p2.font.color.rgb = RGBColor(186, 230, 253)
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(14)

    p3 = tf12.add_paragraph()
    p3.text = "Project Repository: github.com/vipulagarwal110-create/ML-Evapotranspiration-Estimation\nDataset: NASA POWER Agroclimatology (Hisar, Haryana, India)"
    p3.font.name = 'Calibri'
    p3.font.size = Pt(13)
    p3.font.color.rgb = RGBColor(226, 232, 240)
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(20)

    prs.save(pptx_path)
    print(f"Presentation successfully saved at: {pptx_path}")

if __name__ == '__main__':
    out_dir = 'reports'
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'IEEE_Presentation.pptx')
    create_presentation(out_path)
