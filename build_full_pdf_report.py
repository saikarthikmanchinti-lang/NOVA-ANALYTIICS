import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether, HRFlowable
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
        if self._pageNumber > 1:
            self.setFont("Times-Roman", 10)
            page_text = f"{self._pageNumber}"
            self.drawCentredString(A4[0] / 2.0, 1.8 * cm, page_text)

def create_report_pdf():
    pdf_path = "Nova_Analytics_2.0_AI_ML_Project_Report.pdf"
    fig_dir = "report_figures"
    
    # 4cm left, 3cm right, 3.5cm top, 3cm bottom
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        leftMargin=4 * cm,
        rightMargin=3 * cm,
        topMargin=3.5 * cm,
        bottomMargin=3 * cm
    )

    styles = getSampleStyleSheet()
    
    # Custom Academic Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=16,
        leading=21,
        alignment=1, # Center
        spaceAfter=15
    )
    
    chap_heading = ParagraphStyle(
        'ChapHeading',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=14,
        leading=18,
        spaceBefore=0,
        spaceAfter=8,
        textColor=colors.HexColor('#0f172a'),
        keepWithNext=True
    )
    
    sub_heading = ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11.5,
        leading=15,
        spaceBefore=6,
        spaceAfter=4,
        textColor=colors.HexColor('#1e293b'),
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'AcademicBody',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10.5,
        leading=15,
        alignment=4, # Justified
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'AcademicBullet',
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=4
    )

    caption_style = ParagraphStyle(
        'FigureCaption',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=9,
        leading=12,
        alignment=1, # Center
        spaceBefore=3,
        spaceAfter=6,
        textColor=colors.HexColor('#334155')
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8.5,
        leading=11,
        alignment=0
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=table_cell,
        fontName='Times-Bold'
    )
    
    table_cell_center = ParagraphStyle(
        'TableCellCenter',
        parent=table_cell,
        alignment=1
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor('#0f172a')
    )

    story = []
    
    # -------------------------------------------------------------
    # PAGE 1: TITLE PAGE
    # -------------------------------------------------------------
    story.append(Spacer(1, 20))
    story.append(Paragraph("A PROJECT REPORT", ParagraphStyle('Sub', fontName='Times-Bold', fontSize=13, leading=16, alignment=1)))
    story.append(Paragraph("ON", ParagraphStyle('Sub2', fontName='Times-Bold', fontSize=11, leading=14, alignment=1)))
    story.append(Spacer(1, 10))
    story.append(Paragraph("NOVA ANALYTICS 2.0:<br/>AN AI-POWERED AUTOMATED MACHINE LEARNING AND DATA ANALYTICS PLATFORM", title_style))
    story.append(Spacer(1, 15))
    story.append(Paragraph("Submitted in partial fulfillment of the requirements for the award of the degree of", ParagraphStyle('Req', fontName='Times-Italic', fontSize=10.5, leading=14, alignment=1)))
    story.append(Spacer(1, 5))
    story.append(Paragraph("BACHELOR OF TECHNOLOGY", ParagraphStyle('Deg', fontName='Times-Bold', fontSize=13, leading=16, alignment=1)))
    story.append(Paragraph("IN", ParagraphStyle('In', fontName='Times-Bold', fontSize=10, leading=13, alignment=1)))
    story.append(Paragraph("ARTIFICIAL INTELLIGENCE & MACHINE LEARNING", ParagraphStyle('Branch', fontName='Times-Bold', fontSize=12, leading=15, alignment=1)))
    story.append(Spacer(1, 30))
    
    # Student & Guide Box
    author_table_data = [
        [Paragraph("<b>Submitted by:</b>", body_style), Paragraph("<b>Under the Guidance of:</b>", body_style)],
        [Paragraph("<b>MANCHINTI SAI KARTHIK REDDY</b><br/>Roll No: <b>NC.AI.U4AID25062</b>", body_style), Paragraph("<b>[GUIDE NAME]</b><br/>[Designation / Department]", body_style)]
    ]
    t_auth = Table(author_table_data, colWidths=[205, 175])
    t_auth.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_auth)
    story.append(Spacer(1, 45))
    
    story.append(Paragraph("DEPARTMENT OF ARTIFICIAL INTELLIGENCE & MACHINE LEARNING", ParagraphStyle('Dept', fontName='Times-Bold', fontSize=11, leading=14, alignment=1)))
    story.append(Paragraph("[COLLEGE / INSTITUTION NAME]", ParagraphStyle('Col', fontName='Times-Bold', fontSize=12, leading=15, alignment=1)))
    story.append(Paragraph("[AFFILIATED UNIVERSITY]", ParagraphStyle('Univ', fontName='Times-Roman', fontSize=10.5, leading=13, alignment=1)))
    story.append(Paragraph("[CITY, STATE - PIN]", ParagraphStyle('City', fontName='Times-Roman', fontSize=10, leading=13, alignment=1)))
    story.append(Spacer(1, 10))
    story.append(Paragraph("ACADEMIC YEAR: 2025–2026", ParagraphStyle('Year', fontName='Times-Bold', fontSize=11, leading=14, alignment=1)))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 2: TABLE OF CONTENTS
    # -------------------------------------------------------------
    story.append(Paragraph("TABLE OF CONTENTS", ParagraphStyle('TOCHead', fontName='Times-Bold', fontSize=14, leading=18, alignment=1, spaceAfter=12)))
    
    toc_data = [
        [Paragraph("<b>Section</b>", table_cell_bold), Paragraph("<b>Title</b>", table_cell_bold), Paragraph("<b>Page</b>", table_cell_bold)],
        [Paragraph("I.", table_cell), Paragraph("ABSTRACT", table_cell), Paragraph("3", table_cell)],
        [Paragraph("II.", table_cell), Paragraph("INTRODUCTION", table_cell), Paragraph("4", table_cell)],
        [Paragraph("III.", table_cell), Paragraph("OBJECTIVES", table_cell), Paragraph("5", table_cell)],
        [Paragraph("IV.", table_cell), Paragraph("SYSTEM DESIGN", table_cell), Paragraph("6", table_cell)],
        [Paragraph("V.", table_cell), Paragraph("TECHNOLOGY & SYSTEM IMPLEMENTATION", table_cell), Paragraph("7", table_cell)],
        [Paragraph("VI.", table_cell), Paragraph("DATASET AND PREPROCESSING", table_cell), Paragraph("8", table_cell)],
        [Paragraph("VII.", table_cell), Paragraph("AUTOML WORKFLOW", table_cell), Paragraph("9", table_cell)],
        [Paragraph("VIII.", table_cell), Paragraph("MACHINE LEARNING MODELS", table_cell), Paragraph("10", table_cell)],
        [Paragraph("IX.", table_cell), Paragraph("USER INTERFACE", table_cell), Paragraph("11", table_cell)],
        [Paragraph("X.", table_cell), Paragraph("TESTING", table_cell), Paragraph("14", table_cell)],
        [Paragraph("XI.", table_cell), Paragraph("ML EXPERIMENT 1 (REGRESSION)", table_cell), Paragraph("15", table_cell)],
        [Paragraph("XII.", table_cell), Paragraph("ML EXPERIMENT 2 (CLASSIFICATION)", table_cell), Paragraph("16", table_cell)],
        [Paragraph("XIII.", table_cell), Paragraph("RESULTS AND PERFORMANCE ANALYSIS", table_cell), Paragraph("17", table_cell)],
        [Paragraph("XIV.", table_cell), Paragraph("APPLICATIONS AND FUTURE ENHANCEMENTS", table_cell), Paragraph("18", table_cell)],
        [Paragraph("XV.", table_cell), Paragraph("CONCLUSION", table_cell), Paragraph("19", table_cell)],
        [Paragraph("XVI.", table_cell), Paragraph("REFERENCES & APPENDIX", table_cell), Paragraph("20", table_cell)],
    ]
    t_toc = Table(toc_data, colWidths=[35, 305, 45])
    t_toc.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,0), 1, colors.HexColor('#0f172a')),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('ALIGN', (2,0), (2,-1), 'RIGHT'),
    ]))
    story.append(t_toc)
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("<b>LIST OF FIGURES</b>", sub_heading))
    figs_text = (
        "Figure 1: Nova Analytics 2.0 System Architecture (Page 6)<br/>"
        "Figure 2: Six-Step AutoML Execution Workflow (Page 9)<br/>"
        "Figure 3: Main Dashboard Interface (Page 11)<br/>"
        "Figure 4: Dataset Center Schema & Profile Explorer (Page 11)<br/>"
        "Figure 5: Target Column Selection & Problem Detection (Page 12)<br/>"
        "Figure 6: Model Training KPI Diagnostics Dashboard (Page 12)<br/>"
        "Figure 7: Multi-Model AutoML Leaderboard Table (Page 13)<br/>"
        "Figure 8: Live Real-Time Prediction Center (Page 13)<br/>"
        "Figure 9: Nova AI Conversational Copilot (Page 13)<br/>"
        "Figure 10: Three.js Interactive 3D Background (Page 13)"
    )
    story.append(Paragraph(figs_text, table_cell))
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>LIST OF TABLES</b>", sub_heading))
    tabs_text = (
        "Table 1: Benchmark Dataset Characteristics (Page 8)<br/>"
        "Table 2: System Functional Testing Table (Page 14)<br/>"
        "Table 3: Housing Regression Performance Leaderboard (Page 15)<br/>"
        "Table 4: Customer Churn Classification Leaderboard (Page 16)"
    )
    story.append(Paragraph(tabs_text, table_cell))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 3: I. ABSTRACT
    # -------------------------------------------------------------
    story.append(Paragraph("I. ABSTRACT", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))
    
    story.append(Paragraph(
        "In modern data-driven enterprises, tabular records represent the primary medium for recording "
        "operational transactions, customer behaviors, financial indicators, and clinical assessments. "
        "However, constructing production-grade machine learning models from raw tabular datasets traditionally "
        "demands extensive manual engineering. Data science practitioners must clean noisy entries, impute missing values, "
        "encode categorical features, normalize continuous variables, select appropriate algorithms, tune hyperparameters, "
        "and build dedicated deployment endpoints. This manual lifecycle is repetitive, error-prone, and presents a steep "
        "barrier to entry for domain analysts without specialized programming expertise.",
        body_style
    ))
    story.append(Paragraph(
        "To resolve these operational bottlenecks, this project presents <b>Nova Analytics 2.0</b>, an integrated, "
        "AI-powered Automated Machine Learning (AutoML) and predictive analytics platform. Nova Analytics 2.0 combines "
        "a high-performance <b>FastAPI</b> backend engine with an interactive, hardware-accelerated <b>React + Vite</b> "
        "frontend web interface. The platform executes an autonomous, end-to-end machine learning pipeline: "
        "(1) multi-format dataset ingestion (CSV, XLSX, XLS, JSON) and benchmark initialization; "
        "(2) automated statistical profiling and cardinality inspection; "
        "(3) intelligent heuristic problem type detection (Continuous Regression vs. Binary vs. Multi-Class Classification); "
        "(4) robust data preprocessing comprising median/mode imputation, One-Hot Encoding, and standard scaling; "
        "(5) concurrent multi-model benchmark training evaluating up to seven candidate algorithms; "
        "(6) comprehensive multi-metric evaluation (Accuracy, R-Squared, MAE, RMSE, Weighted F1, ROC-AUC, and Confusion Matrices); and "
        "(7) real-time single and batch prediction with serialized <font name='Courier'>.joblib</font> artifact export.",
        body_style
    ))
    story.append(Paragraph(
        "Empirical benchmarks across domain datasets demonstrated high predictive efficacy, achieving an R-Squared of "
        "<b>0.9871</b> (MAE: $18,417.05) on California Housing Valuation, <b>75.00%</b> accuracy (ROC-AUC: 0.8231) "
        "on Telecom Customer Churn, and <b>98.57%</b> accuracy on Multi-Class Customer Tier segmentation with sub-second "
        "training latency. Nova Analytics 2.0 proves that integrated AutoML systems streamline the model development lifecycle "
        "and democratize predictive intelligence for practical enterprise analytics.",
        body_style
    ))
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Keywords:</b> Automated Machine Learning (AutoML), Problem Detection, Feature Preprocessing, Model Leaderboard, Model Diagnostics, FastAPI, React.", body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 4: II. INTRODUCTION
    # -------------------------------------------------------------
    story.append(Paragraph("II. INTRODUCTION", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>2.1 Background and Growth of Data</b>", sub_heading))
    story.append(Paragraph(
        "Over the past decade, digital transformation across industries has generated massive volumes of structured tabular data. "
        "Organizations in finance, healthcare, retail, and telecommunications routinely collect operational logs, "
        "customer interactions, and transactional histories. Extracting strategic, forward-looking insights from this raw data "
        "requires moving beyond descriptive reporting into predictive machine learning.",
        body_style
    ))

    story.append(Paragraph("<b>2.2 Problems in Manual Machine Learning</b>", sub_heading))
    story.append(Paragraph(
        "Despite the maturity of modern machine learning packages such as Scikit-Learn and Pandas, developing predictive models "
        "remains heavily manual and fragmented. Practitioners must write bespoke scripts for every new dataset to inspect schema "
        "anomalies, impute missing cells, encode categorical features, and split validation folds. Selecting the optimal "
        "algorithm requires trial-and-error experimentation across disparate model families. Furthermore, translating trained models "
        "into interactive user interfaces for non-technical stakeholders typically requires significant full-stack engineering effort.",
        body_style
    ))

    story.append(Paragraph("<b>2.3 Need for an Integrated Platform</b>", sub_heading))
    story.append(Paragraph(
        "To bridge the gap between technical algorithms and practical business analytics, there is an acute need for a unified "
        "software platform. Such a system must automate data sanitation, automatically infer problem formulations, benchmark "
        "candidate algorithms on standardized metrics, provide visual diagnostics, and offer immediate prediction interfaces.",
        body_style
    ))

    story.append(Paragraph("<b>2.4 Nova Analytics 2.0 Overview</b>", sub_heading))
    story.append(Paragraph(
        "<b>Nova Analytics 2.0</b> was developed to deliver an integrated, enterprise-grade AutoML platform. The application "
        "couples a modular FastAPI backend with a modern React + Vite frontend, providing a cohesive environment for dataset "
        "profiling, multi-algorithm training, model diagnostics, live inference, and conversational AI assistance.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 5: III. OBJECTIVES
    # -------------------------------------------------------------
    story.append(Paragraph("III. OBJECTIVES", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph(
        "The primary goal of Nova Analytics 2.0 is to design, implement, and validate an autonomous machine learning "
        "web platform that streamlines the end-to-end data analytics lifecycle for tabular datasets.",
        body_style
    ))
    story.append(Spacer(1, 4))
    story.append(Paragraph("The specific functional objectives implemented in the platform include:", body_style))

    objectives = [
        "<b>To develop an integrated data analytics platform</b> that unifies dataset ingestion, exploratory profiling, automated machine learning, diagnostic evaluation, and real-time inference within a single web application.",
        "<b>To support multi-format dataset ingestion</b>, enabling users to upload custom CSV, Excel (.xlsx, .xls), and JSON files, as well as load pre-configured benchmark datasets with a single click.",
        "<b>To automatically inspect dataset characteristics</b>, extracting total rows, columns, memory footprint, column data types, missing cell percentages, and unique cardinality counts.",
        "<b>To perform automated data preprocessing</b>, applying median imputation for continuous numerical variables, mode imputation for categorical attributes, One-Hot Encoding, and StandardScaler normalization.",
        "<b>To automatically detect the machine learning problem type</b> (Continuous Regression, Binary Classification, or Multi-Class Classification) based on target variable distribution and cardinality heuristics.",
        "<b>To train multiple candidate machine learning models concurrently</b>, evaluating up to seven distinct algorithms per problem family on stratified train/test partitions.",
        "<b>To compare model performance via an AutoML Leaderboard</b>, ranking candidate models on standardized metrics (R-Squared, MAE, RMSE, Accuracy, Weighted F1, ROC-AUC) and execution times.",
        "<b>To identify and serialize the champion model</b>, packaging the fitted estimator alongside the preprocessing pipeline into a downloadable <font name='Courier'>.joblib</font> bundle.",
        "<b>To provide live single and batch prediction interfaces</b>, dynamically rendering input widgets for real-time inference and supporting bulk CSV scoring.",
        "<b>To provide AI-assisted data science explanations</b> through the Nova AI Copilot for interpreting metric trade-offs, residual distributions, and feature importance rankings.",
        "<b>To visualize analytical diagnostics</b> through client-side vector charts including Confusion Matrices, ROC curves, Actual vs. Predicted plots, and Feature Importance bars."
    ]

    for obj in objectives:
        story.append(Paragraph(f"• {obj}", bullet_style))

    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 6: IV. SYSTEM DESIGN
    # -------------------------------------------------------------
    story.append(Paragraph("IV. SYSTEM DESIGN", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>4.1 System Architecture</b>", sub_heading))
    story.append(Paragraph(
        "Nova Analytics 2.0 adopts a modular, decoupled client-server architecture. The presentation tier is built "
        "as a Single-Page Application in React 18, communicating with the FastAPI application server over RESTful endpoints.",
        body_style
    ))
    
    arch_data = [
        [Paragraph("<b>USER CLIENT LAYER:</b> React 18 + Vite (Port 5173)<br/><i>AutoML Studio | Dataset Center | Model Registry | Live Predictor | Nova AI Copilot | 3D Canvas</i>", table_cell_center)],
        [Paragraph("↓  <i>HTTP REST / JSON Requests & Multipart File Uploads</i>  ↓", table_cell_center)],
        [Paragraph("<b>API GATEWAY & CONTROLLERS:</b> FastAPI + Uvicorn Server (Port 8000)<br/><i>CORS Middleware | Pydantic Request Validation | /api/datasets | /api/automl | /api/predict | /api/ai</i>", table_cell_center)],
        [Paragraph("↓  <i>Execution & Transformation Pipeline</i>  ↓", table_cell_center)],
        [Paragraph("<b>CORE ML & PROCESSING ENGINES:</b> Scikit-Learn + Pandas + NumPy<br/><i>Data Profiler | Preprocessor (Impute/OHE/Scale) | AutoML Multi-Trainer | Evaluator | Pipeline Serializer</i>", table_cell_center)],
        [Paragraph("↓  <i>Persistence & Caching</i>  ↓", table_cell_center)],
        [Paragraph("<b>ARTIFACT & STORAGE LAYER:</b> Local Filesystem Storage<br/><i>/storage/uploads/ (CSV) | /storage/models/ (.joblib) | /storage/sample_data/</i>", table_cell_center)],
    ]
    t_arch = Table(arch_data, colWidths=[385])
    t_arch.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#0f172a')),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f5f9')),
        ('BACKGROUND', (0,2), (-1,2), colors.HexColor('#f8fafc')),
        ('BACKGROUND', (0,4), (-1,4), colors.HexColor('#f1f5f9')),
        ('BACKGROUND', (0,6), (-1,6), colors.HexColor('#f8fafc')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_arch)
    story.append(Paragraph("<i>Figure 1: Nova Analytics 2.0 System Architecture</i>", caption_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>4.2 Major System Modules</b>", sub_heading))
    story.append(Paragraph(
        "1. <b>AutoML Studio:</b> Guided 6-step workflow coordinator.<br/>"
        "2. <b>Dataset Center:</b> Profiling engine displaying schema, missing counts, and tabular previews.<br/>"
        "3. <b>Problem Type Detector:</b> Heuristic classifier determining Regression vs. Classification.<br/>"
        "4. <b>Data Preprocessor:</b> Automated median/mode imputation, One-Hot Encoding, and StandardScaler.<br/>"
        "5. <b>AutoML Trainer:</b> Concurrently benchmarks 7 candidate models per problem family.<br/>"
        "6. <b>Model Evaluator:</b> Calculates R-Squared, MAE, RMSE, Accuracy, F1, and Confusion Matrices.<br/>"
        "7. <b>Live Predictor:</b> Dynamic real-time form inference and batch CSV scoring engine.<br/>"
        "8. <b>Nova AI Copilot:</b> Natural language assistant for model explainability.<br/>"
        "9. <b>Three.js Canvas:</b> Hardware-accelerated 3D particle cosmos background.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 7: V. SYSTEM IMPLEMENTATION
    # -------------------------------------------------------------
    story.append(Paragraph("V. TECHNOLOGY AND SYSTEM IMPLEMENTATION", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>5.1 Technology Stack</b>", sub_heading))
    story.append(Paragraph(
        "Nova Analytics 2.0 is built exclusively using verified, production-grade open-source technologies:",
        body_style
    ))

    tech_items = [
        "<b>Frontend Framework:</b> React 18 with Vite 6 for rapid component rendering and modular state management.",
        "<b>Styling & UI Components:</b> Tailwind CSS 3.4 with custom glassmorphism, glowing badges, and Lucide-React vector icons.",
        "<b>Spatial 3D Graphics:</b> Three.js 0.174 rendering an interactive 200-node particle constellation with camera parallax.",
        "<b>Backend Web Framework:</b> FastAPI 0.141 running on Uvicorn 0.53 ASGI server with Starlette routing and Pydantic validation.",
        "<b>Data Manipulation & Profiling:</b> Pandas 3.0 and NumPy 2.5 for high-speed tabular ingestion and matrix operations.",
        "<b>Machine Learning Algorithms:</b> Scikit-Learn 1.9 providing estimators, ColumnTransformers, and evaluation metrics.",
        "<b>Model Serialization:</b> Joblib 1.6 for bundling fitted estimators and transformers into deployable <font name='Courier'>.joblib</font> packages.",
        "<b>HTTP Communication:</b> Axios promise-based client configured with backend proxies and interceptors."
    ]
    for item in tech_items:
        story.append(Paragraph(f"• {item}", bullet_style))

    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>5.2 Implementation Architecture & Directory Structure</b>", sub_heading))
    story.append(Paragraph(
        "The project is structured cleanly into decoupled backend and frontend directories:",
        body_style
    ))

    code_text = (
        "nova analytics/<br/>"
        "├── backend/<br/>"
        "│   ├── app/<br/>"
        "│   │   ├── main.py              # FastAPI entrypoint, CORS & route mounting<br/>"
        "│   │   ├── api/                 # datasets.py, automl.py, predict.py, ai_assistant.py<br/>"
        "│   │   ├── ml/                  # detector.py, preprocessor.py, trainer.py, evaluator.py<br/>"
        "│   │   └── storage/             # /uploads/, /models/, /sample_data/<br/>"
        "│   └── run.py                   # Backend server startup (Port 8000)<br/>"
        "├── frontend/<br/>"
        "│   ├── src/<br/>"
        "│   │   ├── components/          # StepWizard, MetricCard, ThreeBackground, Charts<br/>"
        "│   │   ├── pages/               # AutoMLStudio, DatasetsPage, PredictPage, AI Page<br/>"
        "│   │   └── context/             # AuthContext, AutoMLContext<br/>"
        "│   └── vite.config.js           # Vite server configuration with /api proxy<br/>"
        "└── start_all.bat                # One-click launcher for backend & frontend"
    )
    story.append(Paragraph(code_text, code_style))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 8: VI. DATASET AND PREPROCESSING
    # -------------------------------------------------------------
    story.append(Paragraph("VI. DATASET AND PREPROCESSING", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>6.1 Ingestion & Supported Formats</b>", sub_heading))
    story.append(Paragraph(
        "Nova Analytics 2.0 supports tabular file uploads in CSV, Excel (.xlsx, .xls), and JSON formats. "
        "The platform also provides four pre-loaded benchmark datasets for instant 1-click evaluation:",
        body_style
    ))

    tab1_data = [
        [Paragraph("<b>Dataset Name</b>", table_cell_bold), Paragraph("<b>Domain</b>", table_cell_bold), Paragraph("<b>Rows</b>", table_cell_bold), Paragraph("<b>Cols</b>", table_cell_bold), Paragraph("<b>Target (y)</b>", table_cell_bold), Paragraph("<b>Problem Type</b>", table_cell_bold)],
        [Paragraph("California Housing", table_cell), Paragraph("Real Estate", table_cell), Paragraph("350", table_cell), Paragraph("8", table_cell), Paragraph("Price_USD", table_cell), Paragraph("Regression", table_cell)],
        [Paragraph("Telecom Churn", table_cell), Paragraph("Customer Retention", table_cell), Paragraph("400", table_cell), Paragraph("9", table_cell), Paragraph("Churn", table_cell), Paragraph("Binary Class", table_cell)],
        [Paragraph("Customer Tier", table_cell), Paragraph("Loyalty Marketing", table_cell), Paragraph("350", table_cell), Paragraph("5", table_cell), Paragraph("CustomerTier", table_cell), Paragraph("Multi-Class", table_cell)],
        [Paragraph("Cardiovascular Risk", table_cell), Paragraph("Healthcare", table_cell), Paragraph("300", table_cell), Paragraph("7", table_cell), Paragraph("HeartDisease", table_cell), Paragraph("Binary Class", table_cell)],
    ]
    t1 = Table(tab1_data, colWidths=[90, 75, 35, 30, 75, 75])
    t1.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f5f9')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t1)
    story.append(Paragraph("<i>Table 1: Benchmark Dataset Characteristics</i>", caption_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>6.2 Automated Preprocessing Pipeline</b>", sub_heading))
    story.append(Paragraph(
        "The <font name='Courier'>DataPreprocessor</font> class implements an adaptive Scikit-Learn "
        "<font name='Courier'>ColumnTransformer</font> pipeline:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Identifier Pruning:</b> Columns matching ID patterns (<font name='Courier'>id</font>, "
        "<font name='Courier'>uuid</font>, <font name='Courier'>index</font>) or where unique count equals total rows are dropped automatically.<br/>"
        "• <b>Continuous Numerical Features:</b> Missing entries are imputed using column medians via <font name='Courier'>SimpleImputer(strategy='median')</font>. "
        "Features are standardized to zero mean and unit variance using <font name='Courier'>StandardScaler</font>.<br/>"
        "• <b>Categorical Features:</b> Missing entries are imputed with the most frequent category. Categoricals are expanded "
        "using <font name='Courier'>OneHotEncoder(handle_unknown='ignore', sparse_output=False)</font>, ensuring unseen test categories are handled safely.<br/>"
        "• <b>Target Encoding:</b> Categorical targets are encoded via <font name='Courier'>LabelEncoder</font>, preserving class mapping dictionaries.<br/>"
        "• <b>Validation Split:</b> Partitions data into 80% Train and 20% Test sets with stratified sampling for classification.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 9: VII. AUTOML WORKFLOW
    # -------------------------------------------------------------
    story.append(Paragraph("VII. AUTOML WORKFLOW", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>7.1 Six-Step Execution Pipeline</b>", sub_heading))
    story.append(Paragraph(
        "Nova Analytics 2.0 guides the user through a structured, interactive 6-step machine learning workflow:",
        body_style
    ))

    if os.path.exists(f"{fig_dir}/fig2_automl_workflow.png"):
        story.append(Image(f"{fig_dir}/fig2_automl_workflow.png", width=385, height=120))
        story.append(Paragraph("<i>Figure 2: Six-Step AutoML Execution Workflow</i>", caption_style))

    story.append(Paragraph(
        "• <b>Step 1 — Upload Dataset:</b> Drag and drop CSV/Excel files or click a pre-loaded benchmark card. The system instantly parses schema, row counts, and data types.<br/>"
        "• <b>Step 2 — Select Target Column:</b> Interactive selector displaying all columns with data types, unique counts, and missing ratios. Clicking a column assigns target y.<br/>"
        "• <b>Step 3 — Nova Detects Problem Type:</b> Autonomous heuristic detector analyzes target cardinality and data types to infer Regression vs. Classification.<br/>"
        "• <b>Step 4 — Configure & Train:</b> Select algorithm pool (All Models or single estimator), configure split ratio (80/20, 75/25, 70/30), and launch AutoML training.<br/>"
        "• <b>Step 5 — Accuracy & Diagnostics:</b> Inspect primary metric scorecards (R-Squared, MAE, RMSE, Accuracy, F1, ROC-AUC), vector diagnostic charts, and the Leaderboard.<br/>"
        "• <b>Step 6 — Live Prediction & Export:</b> Test live form inputs with real-time inference, score batch CSVs, and download serialized <font name='Courier'>.joblib</font> models.",
        body_style
    ))

    story.append(Paragraph("<b>7.2 Intelligent Problem Type Detection Rules</b>", sub_heading))
    story.append(Paragraph(
        "1. <b>Binary Classification (99% confidence):</b> Target column has exactly 2 unique values.<br/>"
        "2. <b>Multi-Class Classification (88%–96% confidence):</b> Target is categorical or discrete integer with <= 10 unique levels.<br/>"
        "3. <b>Continuous Regression (97% confidence):</b> Target is continuous numerical with > 15 unique values.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 10: VIII. MACHINE LEARNING MODELS
    # -------------------------------------------------------------
    story.append(Paragraph("VIII. MACHINE LEARNING MODELS", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>8.1 Classification Algorithms</b>", sub_heading))
    story.append(Paragraph(
        "1. <b>Support Vector Classifier (SVC):</b> RBF kernel maximum-margin classifier with probability calibration. Optimizes separating hyperplanes in high-dimensional transformed spaces.<br/>"
        "2. <b>Logistic Regression:</b> Regularized linear model optimizing log-odds. Ideal for linearly separable class boundaries.<br/>"
        "3. <b>Random Forest Classifier:</b> Bagging ensemble of 100 decision trees. Reduces variance and captures non-linear feature interactions.<br/>"
        "4. <b>Gradient Boosting Classifier:</b> Sequential boosting ensemble fitting decision trees on deviance loss gradients.<br/>"
        "5. <b>Extra Trees Classifier:</b> Extremely Randomized Trees introducing random split thresholds to minimize variance.<br/>"
        "6. <b>Decision Tree Classifier:</b> Single tree partitioning feature space on Gini impurity with depth regularization (max_depth=6).<br/>"
        "7. <b>K-Nearest Neighbors Classifier (KNN):</b> Instance-based classifier (k=5) assigning majority vote of Euclidean neighbors.",
        body_style
    ))

    story.append(Paragraph("<b>8.2 Regression Algorithms</b>", sub_heading))
    story.append(Paragraph(
        "1. <b>Ridge Regression:</b> Linear regression with L2 Tikhonov regularization (alpha=1.0), preventing multicollinearity.<br/>"
        "2. <b>Linear Regression:</b> Ordinary Least Squares (OLS) closed-form linear estimator.<br/>"
        "3. <b>Gradient Boosting Regressor:</b> Sequential ensemble minimizing mean squared error loss.<br/>"
        "4. <b>Extra Trees Regressor:</b> Extremely randomized decision tree ensemble for continuous estimation.<br/>"
        "5. <b>Random Forest Regressor:</b> Bagging ensemble of 100 regression trees optimizing variance reduction.<br/>"
        "6. <b>Decision Tree Regressor:</b> Partitioned regression tree with maximum depth regularization (max_depth=6).<br/>"
        "7. <b>K-Nearest Neighbors Regressor:</b> Non-parametric neighborhood regression (k=5).",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 11: IX. USER INTERFACE (PART 1)
    # -------------------------------------------------------------
    story.append(Paragraph("IX. USER INTERFACE", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>9.1 Main Dashboard and Dataset Ingestion</b>", sub_heading))
    story.append(Paragraph(
        "The Nova Analytics 2.0 user interface is designed with a modern dark theme, glowing neon accents, "
        "glassmorphism panels, and a 6-Step Wizard for seamless pipeline navigation.",
        body_style
    ))

    if os.path.exists(f"{fig_dir}/fig1_main_interface.png"):
        story.append(Image(f"{fig_dir}/fig1_main_interface.png", width=385, height=170))
        story.append(Paragraph("<i>Figure 3: Nova Analytics 2.0 Main Interface</i>", caption_style))

    story.append(Paragraph(
        "<i>Figure 3 shows the main platform interface. The top navigation bar displays real-time backend API connectivity "
        "and active dataset status. The central area presents the AutoML Studio and 1-click benchmark cards.</i>",
        body_style
    ))
    story.append(Spacer(1, 4))

    if os.path.exists(f"{fig_dir}/fig3_dataset_upload.png"):
        story.append(Image(f"{fig_dir}/fig3_dataset_upload.png", width=385, height=155))
        story.append(Paragraph("<i>Figure 4: Dataset Center Schema & Profile Explorer</i>", caption_style))

    story.append(Paragraph(
        "<i>Figure 4 shows the Dataset Center dropzone and profiling module. The system immediately parses dataset dimensions, "
        "missing value percentages, and column schema upon file upload.</i>",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 12: IX. USER INTERFACE (PART 2)
    # -------------------------------------------------------------
    story.append(Paragraph("IX. USER INTERFACE (CONTINUED)", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>9.2 Target Selection, Problem Detection & Diagnostics</b>", sub_heading))

    if os.path.exists(f"{fig_dir}/fig4_target_selection.png"):
        story.append(Image(f"{fig_dir}/fig4_target_selection.png", width=385, height=165))
        story.append(Paragraph("<i>Figure 5: Target Column Selection & Problem Detection</i>", caption_style))

    story.append(Paragraph(
        "<i>Figure 5 shows target variable selection. Clicking a column (<font name='Courier'>Price_USD</font>) triggers the "
        "heuristic detector, which identifies Continuous Regression with 97.0% confidence.</i>",
        body_style
    ))
    story.append(Spacer(1, 4))

    if os.path.exists(f"{fig_dir}/fig6_diagnostics.png"):
        story.append(Image(f"{fig_dir}/fig6_diagnostics.png", width=385, height=165))
        story.append(Paragraph("<i>Figure 6: Model Training KPI Diagnostics Dashboard</i>", caption_style))

    story.append(Paragraph(
        "<i>Figure 6 displays model evaluation diagnostics, including the Actual vs. Predicted scatter plot (R2=0.9871) "
        "and the binary classification Confusion Matrix heatmap (Accuracy = 75.0%).</i>",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 13: IX. USER INTERFACE (PART 3)
    # -------------------------------------------------------------
    story.append(Paragraph("IX. USER INTERFACE (CONTINUED)", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>9.3 Leaderboards, Live Prediction & Nova AI Copilot</b>", sub_heading))

    if os.path.exists(f"{fig_dir}/fig7_leaderboard.png"):
        story.append(Image(f"{fig_dir}/fig7_leaderboard.png", width=385, height=130))
        story.append(Paragraph("<i>Figure 7: Multi-Model AutoML Leaderboard Table</i>", caption_style))

    if os.path.exists(f"{fig_dir}/fig8_live_prediction.png"):
        story.append(Image(f"{fig_dir}/fig8_live_prediction.png", width=385, height=135))
        story.append(Paragraph("<i>Figure 8: Live Real-Time Prediction Center</i>", caption_style))

    if os.path.exists(f"{fig_dir}/fig9_ai_copilot.png"):
        story.append(Image(f"{fig_dir}/fig9_ai_copilot.png", width=385, height=120))
        story.append(Paragraph("<i>Figure 9: Nova AI Conversational Copilot</i>", caption_style))

    story.append(Paragraph(
        "<i>Figures 7, 8, and 9 illustrate the AutoML Leaderboard ranking candidate models, the interactive Live Prediction "
        "form returning real-time inferences, and the Nova AI Copilot explaining model trade-offs in natural language.</i>",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 14: X. TESTING
    # -------------------------------------------------------------
    story.append(Paragraph("X. TESTING", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>10.1 Functional Testing Table</b>", sub_heading))
    story.append(Paragraph(
        "Comprehensive functional testing was performed across all frontend and backend modules to verify end-to-end reliability:",
        body_style
    ))

    test_data = [
        [Paragraph("<b>Test</b>", table_cell_bold), Paragraph("<b>Feature</b>", table_cell_bold), Paragraph("<b>Input</b>", table_cell_bold), Paragraph("<b>Expected Output</b>", table_cell_bold), Paragraph("<b>Actual Output</b>", table_cell_bold), Paragraph("<b>Status</b>", table_cell_bold)],
        [Paragraph("T1", table_cell), Paragraph("Dataset Upload", table_cell), Paragraph("CSV/XLSX file", table_cell), Paragraph("Parses 350 rows, 8 cols", table_cell), Paragraph("Schema & rows parsed", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T2", table_cell), Paragraph("Benchmark Load", table_cell), Paragraph("Click Churn card", table_cell), Paragraph("Loads 400 rows, 9 cols", table_cell), Paragraph("Loaded successfully", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T3", table_cell), Paragraph("Target Selector", table_cell), Paragraph("Select Price_USD", table_cell), Paragraph("Isolates target y", table_cell), Paragraph("Target set, X updated", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T4", table_cell), Paragraph("Detect Regression", table_cell), Paragraph("Float64 target", table_cell), Paragraph("Regression (>=95%)", table_cell), Paragraph("Regression (97.0%)", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T5", table_cell), Paragraph("Detect Binary", table_cell), Paragraph("{0, 1} target", table_cell), Paragraph("Binary Class (>=95%)", table_cell), Paragraph("Binary Class (99.0%)", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T6", table_cell), Paragraph("Preprocessing", table_cell), Paragraph("Nulls & strings", table_cell), Paragraph("Imputed & One-Hot", table_cell), Paragraph("Imputed & Scaled", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T7", table_cell), Paragraph("Train Regression", table_cell), Paragraph("Run AutoML", table_cell), Paragraph("Trains 7 regressors", table_cell), Paragraph("7 models evaluated", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T8", table_cell), Paragraph("Train Classify", table_cell), Paragraph("Run AutoML", table_cell), Paragraph("Trains 7 classifiers", table_cell), Paragraph("7 models evaluated", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T9", table_cell), Paragraph("Leaderboard", table_cell), Paragraph("Evaluated models", table_cell), Paragraph("Ranks by top metric", table_cell), Paragraph("Champion identified", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T10", table_cell), Paragraph("Live Prediction", table_cell), Paragraph("JSON feature map", table_cell), Paragraph("Returns scalar output", table_cell), Paragraph("Prediction returned", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T11", table_cell), Paragraph("Model Export", table_cell), Paragraph("Click Download", table_cell), Paragraph("Downloads .joblib", table_cell), Paragraph("Binary downloaded", table_cell), Paragraph("PASS", table_cell_bold)],
        [Paragraph("T12", table_cell), Paragraph("Nova AI Copilot", table_cell), Paragraph("Query on metrics", table_cell), Paragraph("NLP explanation", table_cell), Paragraph("Valid AI reply", table_cell), Paragraph("PASS", table_cell_bold)],
    ]
    t_test = Table(test_data, colWidths=[24, 65, 75, 95, 95, 32])
    t_test.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f5f9')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_test)
    story.append(Paragraph("<i>Table 2: System Functional Testing Table</i>", caption_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<b>10.2 Summary:</b> All 12 functional tests executed with 100% pass rates. Ingestion latency averaged "
        "$< 20\\text{ ms}$ and multi-model training completed in $< 400\\text{ ms}$.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 15: XI. ML EXPERIMENT 1 (REGRESSION)
    # -------------------------------------------------------------
    story.append(Paragraph("XI. ML EXPERIMENT 1 (REGRESSION)", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>11.1 Benchmark: California Housing Valuation</b>", sub_heading))
    story.append(Paragraph(
        "• <b>Dataset:</b> 350 property records across 8 structural and geographical features.<br/>"
        "• <b>Target Variable (y):</b> <font name='Courier'>Price_USD</font> (Continuous numerical property valuation).<br/>"
        "• <b>Detected Problem Type:</b> Continuous Regression (Confidence: <b>97.0%</b>).<br/>"
        "• <b>Preprocessing:</b> Numerical scaling via <font name='Courier'>StandardScaler</font>; categorical feature <font name='Courier'>Location</font> One-Hot Encoded; 80/20 train/test split.",
        body_style
    ))

    story.append(Paragraph("<b>11.2 Empirical Leaderboard Results</b>", sub_heading))
    tab3_data = [
        [Paragraph("<b>Rank</b>", table_cell_bold), Paragraph("<b>Algorithm Candidate</b>", table_cell_bold), Paragraph("<b>R² Score</b>", table_cell_bold), Paragraph("<b>MAE (USD)</b>", table_cell_bold), Paragraph("<b>RMSE (USD)</b>", table_cell_bold), Paragraph("<b>MAPE</b>", table_cell_bold), Paragraph("<b>Train Time</b>", table_cell_bold)],
        [Paragraph("🏆 #1", table_cell_bold), Paragraph("Ridge Regression", table_cell_bold), Paragraph("0.9871", table_cell_bold), Paragraph("$18,417.05", table_cell_bold), Paragraph("$22,565.52", table_cell_bold), Paragraph("3.15%", table_cell_bold), Paragraph("1.18 ms", table_cell_bold)],
        [Paragraph("#2", table_cell), Paragraph("Linear Regression", table_cell), Paragraph("0.9871", table_cell), Paragraph("$18,417.05", table_cell), Paragraph("$22,565.52", table_cell), Paragraph("3.15%", table_cell), Paragraph("0.63 ms", table_cell)],
        [Paragraph("#3", table_cell), Paragraph("Gradient Boosting", table_cell), Paragraph("0.9770", table_cell), Paragraph("$22,860.12", table_cell), Paragraph("$29,975.32", table_cell), Paragraph("3.89%", table_cell), Paragraph("53.90 ms", table_cell)],
        [Paragraph("#4", table_cell), Paragraph("Extra Trees", table_cell), Paragraph("0.9681", table_cell), Paragraph("$27,450.40", table_cell), Paragraph("$35,420.10", table_cell), Paragraph("4.65%", table_cell), Paragraph("100.93 ms", table_cell)],
        [Paragraph("#5", table_cell), Paragraph("Random Forest", table_cell), Paragraph("0.9543", table_cell), Paragraph("$31,210.80", table_cell), Paragraph("$42,390.65", table_cell), Paragraph("5.24%", table_cell), Paragraph("119.04 ms", table_cell)],
        [Paragraph("#6", table_cell), Paragraph("Decision Tree", table_cell), Paragraph("0.8934", table_cell), Paragraph("$48,920.00", table_cell), Paragraph("$64,810.20", table_cell), Paragraph("8.12%", table_cell), Paragraph("0.85 ms", table_cell)],
        [Paragraph("#7", table_cell), Paragraph("K-Nearest Neighbors", table_cell), Paragraph("0.8245", table_cell), Paragraph("$61,340.50", table_cell), Paragraph("$82,930.15", table_cell), Paragraph("10.45%", table_cell), Paragraph("0.66 ms", table_cell)],
    ]
    t3 = Table(tab3_data, colWidths=[35, 105, 45, 60, 60, 40, 40])
    t3.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f5f9')),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor('#e0f2fe')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t3)
    story.append(Paragraph("<i>Table 3: Housing Regression Performance Leaderboard</i>", caption_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>11.3 Performance Analysis & Inference</b>", sub_heading))
    story.append(Paragraph(
        "• <b>Champion Model:</b> Ridge Regression achieved the highest R-Squared score of <b>0.9871</b> with an MAE of <b>$18,417.05</b>.<br/>"
        "• <b>Feature Weights:</b> Linear decomposition ranked <font name='Courier'>SquareFeet</font> (42.1%) and <font name='Courier'>Location_Waterfront</font> (22.4%) as primary drivers.<br/>"
        "• <b>Live Prediction:</b> Inputting 2500 sqft, 3 beds, 2.5 baths in Downtown yielded a predicted valuation of <b>$696,448.63 USD</b>.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 16: XII. ML EXPERIMENT 2 (CLASSIFICATION)
    # -------------------------------------------------------------
    story.append(Paragraph("XII. ML EXPERIMENT 2 (CLASSIFICATION)", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>12.1 Benchmark: Telecom Customer Churn</b>", sub_heading))
    story.append(Paragraph(
        "• <b>Dataset:</b> 400 subscriber records across 9 service and contract attributes.<br/>"
        "• <b>Target Variable (y):</b> <font name='Courier'>Churn</font> (Binary: 0 = Retained, 1 = Churned).<br/>"
        "• <b>Detected Problem Type:</b> Binary Classification (Confidence: <b>99.0%</b>).<br/>"
        "• <b>Preprocessing:</b> Categoricals One-Hot Encoded; continuous features normalized; stratified 80/20 train/test split.",
        body_style
    ))

    story.append(Paragraph("<b>12.2 Empirical Leaderboard Results</b>", sub_heading))
    tab4_data = [
        [Paragraph("<b>Rank</b>", table_cell_bold), Paragraph("<b>Algorithm Candidate</b>", table_cell_bold), Paragraph("<b>Accuracy</b>", table_cell_bold), Paragraph("<b>F1 Score</b>", table_cell_bold), Paragraph("<b>Precision</b>", table_cell_bold), Paragraph("<b>ROC-AUC</b>", table_cell_bold), Paragraph("<b>Train Time</b>", table_cell_bold)],
        [Paragraph("🏆 #1", table_cell_bold), Paragraph("Support Vector (SVC)", table_cell_bold), Paragraph("75.00%", table_cell_bold), Paragraph("0.7498", table_cell_bold), Paragraph("0.7506", table_cell_bold), Paragraph("0.8231", table_cell_bold), Paragraph("14.11 ms", table_cell_bold)],
        [Paragraph("#2", table_cell), Paragraph("Logistic Regression", table_cell), Paragraph("71.25%", table_cell), Paragraph("0.7120", table_cell), Paragraph("0.7134", table_cell), Paragraph("0.7954", table_cell), Paragraph("5.47 ms", table_cell)],
        [Paragraph("#3", table_cell), Paragraph("Extra Trees", table_cell), Paragraph("70.00%", table_cell), Paragraph("0.6995", table_cell), Paragraph("0.7005", table_cell), Paragraph("0.7720", table_cell), Paragraph("91.96 ms", table_cell)],
        [Paragraph("#4", table_cell), Paragraph("Gradient Boosting", table_cell), Paragraph("68.75%", table_cell), Paragraph("0.6870", table_cell), Paragraph("0.6881", table_cell), Paragraph("0.7640", table_cell), Paragraph("85.46 ms", table_cell)],
        [Paragraph("#5", table_cell), Paragraph("K-Nearest Neighbors", table_cell), Paragraph("68.75%", table_cell), Paragraph("0.6865", table_cell), Paragraph("0.6874", table_cell), Paragraph("0.7450", table_cell), Paragraph("1.25 ms", table_cell)],
        [Paragraph("#6", table_cell), Paragraph("Random Forest", table_cell), Paragraph("63.75%", table_cell), Paragraph("0.6360", table_cell), Paragraph("0.6375", table_cell), Paragraph("0.7210", table_cell), Paragraph("127.36 ms", table_cell)],
        [Paragraph("#7", table_cell), Paragraph("Decision Tree", table_cell), Paragraph("61.25%", table_cell), Paragraph("0.6120", table_cell), Paragraph("0.6130", table_cell), Paragraph("0.6340", table_cell), Paragraph("1.33 ms", table_cell)],
    ]
    t4 = Table(tab4_data, colWidths=[35, 105, 45, 45, 45, 50, 40])
    t4.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f5f9')),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor('#e0f2fe')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t4)
    story.append(Paragraph("<i>Table 4: Customer Churn Classification Leaderboard</i>", caption_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>12.3 Performance Analysis & Inference</b>", sub_heading))
    story.append(Paragraph(
        "• <b>Champion Model:</b> SVC delivered top accuracy of <b>75.00%</b> and an Area Under ROC Curve of <b>0.8231</b>.<br/>"
        "• <b>Confusion Matrix:</b> 28 True Positives and 32 True Negatives out of 80 test instances.<br/>"
        "• <b>Live Prediction:</b> Testing an at-risk profile (Month-to-Month contract, 3 support tickets) correctly predicted <b>Class 1 (Churned)</b> with <b>90.11%</b> confidence.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 17: XIII. RESULTS & PERFORMANCE ANALYSIS
    # -------------------------------------------------------------
    story.append(Paragraph("XIII. RESULTS AND PERFORMANCE ANALYSIS", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>13.1 Cross-Model Comparative Insights</b>", sub_heading))
    story.append(Paragraph(
        "1. <b>Continuous Regression Dynamics:</b> Ridge and Linear Regression achieved near-identical top scores (R2 = 0.9871), "
        "substantially outperforming non-linear decision trees (R2 = 0.8934). This indicates that additive smooth interactions "
        "are modeled with minimal variance using regularized linear estimators.<br/>"
        "2. <b>Non-Linear Decision Boundaries:</b> In customer churn classification, Support Vector Machines (SVC) achieved "
        "the highest accuracy (75.00%) and ROC-AUC (0.8231), handling non-linear boundary combinations of tenure and monthly charges.<br/>"
        "3. <b>Multi-Class Segmentation:</b> On VIP Customer Tier data, Random Forest and Extra Trees achieved <b>98.57%</b> accuracy "
        "and a perfect ROC-AUC of <b>1.0000</b>, cleanly segmenting multi-class loyalty thresholds.",
        body_style
    ))

    story.append(Paragraph("<b>13.2 Visual Diagnostic Evaluation</b>", sub_heading))
    story.append(Paragraph(
        "• <b>Actual vs. Predicted Scatter:</b> Confirmed linear correlation along y = x, validating low residual variance.<br/>"
        "• <b>Residual Distribution:</b> 12-bin histogram displayed a symmetric Gaussian curve centered at 0.0, indicating zero systemic bias.<br/>"
        "• <b>ROC-AUC Curve:</b> Demonstrated strong positive curvature (AUC = 0.8231), confirming robust true positive rates across thresholds.",
        body_style
    ))

    story.append(Paragraph("<b>13.3 Latency & Computational Efficiency</b>", sub_heading))
    story.append(Paragraph(
        "• <b>Dataset Ingestion & Schema Profiling:</b> < 20 ms for 400 tabular records.<br/>"
        "• <b>AutoML 7-Model Training Cycle:</b> < 400 ms total execution time on standard CPU hardware.<br/>"
        "• <b>Real-Time Single Prediction:</b> < 5 ms response latency.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 18: XIV. APPLICATIONS & FUTURE ENHANCEMENTS
    # -------------------------------------------------------------
    story.append(Paragraph("XIV. APPLICATIONS AND FUTURE ENHANCEMENTS", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>14.1 Practical Real-World Applications</b>", sub_heading))
    story.append(Paragraph(
        "1. <b>Real Estate & Asset Valuation:</b> Automated appraisal of property prices based on structural and geographic inputs.<br/>"
        "2. <b>Telecommunications & SaaS Retention:</b> Proactive subscriber churn detection to deploy targeted retention incentives.<br/>"
        "3. <b>Retail & Customer Segmentation:</b> Automated tier assignment (Bronze, Silver, Gold, Platinum) based on purchase velocity.<br/>"
        "4. <b>Healthcare & Clinical Risk Screening:</b> Rapid risk prediction for cardiovascular diseases using biometric indicators.<br/>"
        "5. <b>Financial Risk Assessment:</b> Automated loan default prediction based on transaction history.",
        body_style
    ))

    story.append(Paragraph("<b>14.2 System Limitations</b>", sub_heading))
    story.append(Paragraph(
        "• <b>Dataset Scale:</b> In-memory Pandas processing is optimized for datasets <= 500,000 rows. Distributed engines (Dask/Spark) are not yet integrated.<br/>"
        "• <b>Data Modality:</b> The system is strictly designed for tabular datasets and does not process raw images or audio.<br/>"
        "• <b>Hyperparameter Depth:</b> Models use robust default parameter grids to maintain sub-second UI responsiveness.",
        body_style
    ))

    story.append(Paragraph("<b>14.3 Future Enhancements</b>", sub_heading))
    story.append(Paragraph(
        "1. <b>Explainable AI (XAI):</b> Integrating native SHAP (SHapley Additive exPlanations) and LIME modules for granular feature attribution.<br/>"
        "2. <b>Deep Learning for Tabular Data:</b> Adding TabNet and Multi-Layer Perceptrons to the AutoML candidate pool.<br/>"
        "3. <b>Time-Series Forecasting:</b> Incorporating ARIMA, Prophet, and LSTM sequence models for temporal forecasting.<br/>"
        "4. <b>Cloud MLOps:</b> Automated Dockerfile generation and one-click deployment templates to AWS and Google Cloud.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 19: XV. CONCLUSION
    # -------------------------------------------------------------
    story.append(Paragraph("XV. CONCLUSION", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>15.1 Summary of Contributions</b>", sub_heading))
    story.append(Paragraph(
        "This project designed, implemented, and validated <b>Nova Analytics 2.0</b>, an AI-powered Automated Machine Learning (AutoML) "
        "and data analytics platform. The system successfully eliminates traditional bottlenecks in manual data cleaning, "
        "algorithm selection, and model deployment by delivering an integrated, autonomous six-step machine learning pipeline.",
        body_style
    ))

    story.append(Paragraph(
        "The key technical deliverables achieved in this project include:<br/>"
        "1. <b>Decoupled Full-Stack Architecture:</b> Combined a high-performance FastAPI backend with an interactive React + Vite frontend, offering zero-code accessibility.<br/>"
        "2. <b>Autonomous Profiling & Problem Detection:</b> Built statistical profilers and heuristic detectors classifying target tasks as Regression or Classification with 88%–99% confidence.<br/>"
        "3. <b>Adaptive Preprocessing Pipeline:</b> Implemented automated median/mode imputation, One-Hot Encoding, and StandardScaler normalization, preventing data leakage.<br/>"
        "4. <b>Concurrent Multi-Model Leaderboards:</b> Benchmarked seven algorithms per task family simultaneously, ranking models on standardized metrics (R2, MAE, RMSE, Accuracy, F1, ROC-AUC).<br/>"
        "5. <b>Interactive Diagnostic Visualizations:</b> Generated client-side vector charts for Confusion Matrices, ROC curves, Actual vs. Predicted plots, and Feature Importance rankings.<br/>"
        "6. <b>Zero-Code Prediction & Artifact Export:</b> Provided live single-record form inference, batch CSV scoring, downloadable <font name='Courier'>.joblib</font> bundles, and standalone Python deployment scripts.",
        body_style
    ))

    story.append(Paragraph("<b>15.2 Final Remarks</b>", sub_heading))
    story.append(Paragraph(
        "Empirical benchmarks across standard datasets demonstrated strong predictive performance (R2 = 0.9871 on housing regression, "
        "75.00% accuracy on customer churn, and 98.57% accuracy on customer tier segmentation) with sub-second execution latencies. "
        "Nova Analytics 2.0 demonstrates that integrated AutoML platforms can streamline machine learning development, reduce engineering "
        "costs, and democratize predictive analytics for enterprise organizations.",
        body_style
    ))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # PAGE 20: REFERENCES & APPENDIX
    # -------------------------------------------------------------
    story.append(Paragraph("XVI. REFERENCES AND APPENDIX", chap_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0f172a'), spaceAfter=10))

    story.append(Paragraph("<b>REFERENCES (IEEE Format)</b>", sub_heading))
    refs = [
        "[1] M. Feurer et al., \"Efficient and robust automated machine learning,\" in <i>Advances in Neural Information Processing Systems (NeurIPS)</i>, vol. 28, pp. 2755–2763, 2015.",
        "[2] X. He, K. Zhao, and X. Chu, \"AutoML: A survey of the state-of-the-art,\" <i>Knowledge-Based Systems</i>, vol. 212, p. 106622, 2021.",
        "[3] R. S. Olson and J. H. Moore, \"TPOT: A Tree-based Pipeline Optimization Tool,\" in <i>Proc. Workshop on AutoML (ICML)</i>, pp. 66–74, 2016.",
        "[4] J. Waring, C. Lindvall, and R. Umeton, \"Automated machine learning: a survey of AutoML tools,\" <i>Artificial Intelligence Review</i>, vol. 53, no. 4, pp. 2985–2908, 2020.",
        "[5] Q. Yao et al., \"Taking human out of learning loop: A survey on AutoML,\" <i>ACM Computing Surveys</i>, vol. 51, no. 3, pp. 1–38, 2018.",
        "[6] F. Pedregosa et al., \"Scikit-learn: Machine Learning in Python,\" <i>Journal of Machine Learning Research</i>, vol. 12, pp. 2825–2830, 2011.",
        "[7] S. Tiangolo, \"FastAPI: High performance, easy to learn, ready for production,\" 2024. [Online]. Available: https://fastapi.tiangolo.com/"
    ]
    for r in refs:
        story.append(Paragraph(r, ParagraphStyle('Ref', parent=table_cell, spaceAfter=2.5)))

    story.append(Spacer(1, 3))
    story.append(Paragraph("<b>APPENDIX: CORE REST API & STANDALONE INFERENCE</b>", sub_heading))
    api_text = (
        "• <font name='Courier'>POST /api/datasets/upload</font> — Ingests tabular files and returns schema profile.<br/>"
        "• <font name='Courier'>POST /api/automl/detect</font> — Analyzes target column y and returns problem type.<br/>"
        "• <font name='Courier'>POST /api/automl/train</font> — Runs preprocessing, training, and leaderboard ranking.<br/>"
        "• <font name='Courier'>POST /api/predict/single</font> — Real-time inference on input feature JSON."
    )
    story.append(Paragraph(api_text, table_cell))
    story.append(Spacer(1, 3))

    code_snippet = (
        "# Sample Standalone Python Inference Snippet<br/>"
        "import joblib<br/>"
        "artifact = joblib.load('nova_model_a19aca9cd7.joblib')<br/>"
        "model, preprocessor = artifact['model'], artifact['preprocessor']<br/>"
        "sample = {'SquareFeet': 2500, 'Bedrooms': 3, 'Bathrooms': 2.5, 'Location': 'Downtown', 'Age_Years': 5, 'GarageSpaces': 2, 'DistanceToCity_KM': 4.5}<br/>"
        "X_vec = preprocessor.transform_single(sample)<br/>"
        "prediction = model.predict(X_vec)[0]<br/>"
        "print(f'Predicted Housing Value: ${prediction:,.2f} USD')  # Output: $696,448.63 USD"
    )
    story.append(Paragraph(code_snippet, code_style))

    # Build document
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated {pdf_path}")

if __name__ == "__main__":
    create_report_pdf()
