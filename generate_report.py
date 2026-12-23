import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc = Document()

# Set standard 1-inch margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

assets_dir = r"c:\Users\vinay\Downloads\cloud-microservices-lab\assets"

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def add_heading_1(text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(6)
    r = h.add_run(text)
    r.font.name = 'Arial'
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 23, 42) # Navy

def add_heading_2(text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(10)
    h.paragraph_format.space_after = Pt(4)
    r = h.add_run(text)
    r.font.name = 'Arial'
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(14, 116, 144) # Cyan-blue

def add_paragraph(text, bold_prefix="", space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Calibri'
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(30, 41, 59)
    r_body = p.add_run(text)
    r_body.font.name = 'Calibri'
    r_body.font.size = Pt(11)
    r_body.font.color.rgb = RGBColor(51, 65, 85)
    return p

# -------------------------------------------------------------
# TITLE & HEADER
# -------------------------------------------------------------
title_p = doc.add_paragraph()
title_p.paragraph_format.space_before = Pt(0)
title_p.paragraph_format.space_after = Pt(4)
title_r = title_p.add_run("LABORATORY PROJECT REPORT")
title_r.font.name = 'Arial'
title_r.font.size = Pt(22)
title_r.font.bold = True
title_r.font.color.rgb = RGBColor(15, 23, 42)

sub_p = doc.add_paragraph()
sub_p.paragraph_format.space_after = Pt(16)
sub_r = sub_p.add_run("Implementation and Performance Evaluation of Cloud-Native Microservices on a Multi-Node Kubernetes Cluster with Locust Stress Testing")
sub_r.font.name = 'Arial'
sub_r.font.size = Pt(13)
sub_r.font.color.rgb = RGBColor(71, 85, 105)

# Metadata Table
meta_table = doc.add_table(rows=2, cols=2)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_table.rows[0].cells[0].paragraphs[0].add_run("Subject: Cloud Computing Lab").bold = True
meta_table.rows[0].cells[1].paragraphs[0].add_run("Author: Vinay Kumar").bold = True
meta_table.rows[1].cells[0].paragraphs[0].add_run("Platform: Docker & Kubernetes (Minikube)").bold = True
meta_table.rows[1].cells[1].paragraphs[0].add_run("Date: November 2026").bold = True
for row in meta_table.rows:
    for cell in row.cells:
        cell.paragraphs[0].paragraph_format.space_after = Pt(2)
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
        set_cell_background(cell, "F1F5F9")

doc.add_paragraph().paragraph_format.space_after = Pt(10)

# -------------------------------------------------------------
# 1. ABSTRACT & OBJECTIVES
# -------------------------------------------------------------
add_heading_1("1. Abstract & Objectives")
add_paragraph(
    "Modern cloud computing architectures rely heavily on containerized microservices to achieve scalability, "
    "fault isolation, and continuous deployment. This project presents the end-to-end design, implementation, and "
    "performance analysis of a cloud-native e-commerce application deployed on a 3-node Kubernetes cluster. "
    "The primary objectives of this laboratory investigation include:"
)
add_paragraph(" Developing three decoupled microservices (User, Product, and Order services) using Python Flask and Gunicorn.", "• Architecture: ")
add_paragraph(" Implementing the Polyglot Persistence / Database-per-Service pattern with 3 dedicated database instances.", "• Database Tier: ")
add_paragraph(" Configuring a 3-node Kubernetes cluster (1 control plane and 2 worker nodes) and containerizing the applications.", "• Orchestration: ")
add_paragraph(" Demonstrating automated dynamic Service Discovery via Kubernetes internal CoreDNS without hardcoded IP addresses.", "• Service Discovery: ")
add_paragraph(" Evaluating internal ClusterIP and external NodePort round-robin load balancing across horizontal pod replicas.", "• Load Balancing: ")
add_paragraph(" Benchmarking cluster throughput, latency percentiles, and error rate under high concurrent traffic using Locust.", "• Stress Testing: ")

# -------------------------------------------------------------
# 2. SYSTEM ARCHITECTURE & DESIGN
# -------------------------------------------------------------
add_heading_1("2. Microservices System Architecture")
add_paragraph(
    "The application follows the decoupled microservices architectural pattern. Each service is packaged as an independent "
    "Docker container image and deployed with horizontal replicas for high availability."
)

# Insert Architecture Diagram
img_arch = os.path.join(assets_dir, "architecture_diagram.png")
if os.path.exists(img_arch):
    doc.add_picture(img_arch, width=Inches(6.2))
    cap = doc.add_paragraph("Figure 1: Cloud-Native Microservices Architecture and Service Discovery Topology.")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.runs[0].font.size = Pt(9)
    cap.runs[0].font.italic = True
    cap.paragraph_format.space_after = Pt(10)

add_paragraph(" Microservice Responsibilities and Polyglot Databases", "2.1 ")
add_paragraph(
    "1. User Service (user-service):\n"
    "   - Primary Responsibility: Manages user identity, registration, and profile retrieval.\n"
    "   - Database: Dedicated Redis Key-Value Store ('user-db') running on port 6379.\n"
    "   - Replicas: 3 pods distributed across cluster nodes for redundancy.\n\n"
    "2. Product Service (product-service):\n"
    "   - Primary Responsibility: Manages the catalog, item pricing, and stock verification.\n"
    "   - Database: Dedicated Redis Key-Value Store ('product-db') running on port 6379.\n"
    "   - Replicas: 3 pods distributed across cluster nodes.\n\n"
    "3. Order Service (order-service):\n"
    "   - Primary Responsibility: Orchestrates checkout by communicating with User and Product services concurrently.\n"
    "   - Database: Dedicated Redis Store ('order-db') recording confirmed transactions.\n"
    "   - Replicas: 3 pods exposed externally via Kubernetes NodePort (port 30080)."
)

# -------------------------------------------------------------
# 3. KUBERNETES DEPLOYMENT & TOPOLOGY
# -------------------------------------------------------------
add_heading_1("3. Kubernetes Cluster Infrastructure")
add_paragraph(
    "The application was deployed on a multi-node Minikube cluster running Kubernetes v1.37.0 on Containerd 2.3.4. "
    "The cluster consists of three distinct nodes:"
)

# Node Table
node_table = doc.add_table(rows=4, cols=5)
node_table.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ["Node Name", "Role", "Internal IP", "Status", "Container Runtime"]
for i, h in enumerate(headers):
    cell = node_table.rows[0].cells[i]
    cell.paragraphs[0].add_run(h).bold = True
    cell.paragraphs[0].runs[0].font.size = Pt(9.5)
    set_cell_background(cell, "E2E8F0")

node_data = [
    ["minikube", "control-plane", "192.168.49.2", "Ready", "containerd://2.3.4"],
    ["minikube-m02", "worker", "192.168.49.3", "Ready", "containerd://2.3.4"],
    ["minikube-m03", "worker", "192.168.49.4", "Ready", "containerd://2.3.4"]
]
for row_idx, row in enumerate(node_data):
    for col_idx, val in enumerate(row):
        c = node_table.rows[row_idx + 1].cells[col_idx]
        c.paragraphs[0].add_run(val)
        c.paragraphs[0].runs[0].font.size = Pt(9)
        c.paragraphs[0].paragraph_format.space_after = Pt(2)
        if val == "Ready":
            c.paragraphs[0].runs[0].font.color.rgb = RGBColor(22, 101, 52)

doc.add_paragraph().paragraph_format.space_after = Pt(8)

# Terminal Snapshot
img_term = os.path.join(assets_dir, "terminal_snapshot.png")
if os.path.exists(img_term):
    doc.add_picture(img_term, width=Inches(6.0))
    cap = doc.add_paragraph("Figure 2: Active Kubernetes Cluster Pods and Nodes Status.")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.runs[0].font.size = Pt(9)
    cap.runs[0].font.italic = True
    cap.paragraph_format.space_after = Pt(10)

# -------------------------------------------------------------
# 4. SERVICE DISCOVERY IN ACTION
# -------------------------------------------------------------
add_heading_1("4. Automated Service Discovery Mechanism")
add_paragraph(
    "In monolithic systems, components invoke functions in-memory; in microservices, communication occurs across network "
    "boundaries. Rather than hardcoding transient container IP addresses, the application leverages Kubernetes CoreDNS. "
    "When an order request is received by 'order-service', it dynamically resolves:"
)
add_paragraph("http://user-service:5000/users/<user_id>", "• User Verification: ")
add_paragraph("http://product-service:5000/products/<product_id>", "• Product Catalog: ")

add_paragraph(
    "Below is the verified execution JSON response captured during live testing, showing that three distinct pods "
    "across different cluster nodes collaborated to fulfill a single transaction:"
)

# Code Box
code_p = doc.add_paragraph()
code_p.paragraph_format.left_indent = Inches(0.4)
code_p.paragraph_format.right_indent = Inches(0.4)
code_p.paragraph_format.space_after = Pt(8)
code_run = code_p.add_run(
    '{\n'
    '  "message": "Order created successfully",\n'
    '  "order": {\n'
    '    "order_id": "ord-1001",\n'
    '    "product_name": "Cloud Computing Microservices Handbook",\n'
    '    "quantity": 3,\n'
    '    "total_price": 238.5,\n'
    '    "user_name": "Vinay Kumar",\n'
    '    "status": "CONFIRMED",\n'
    '    "handled_by": {\n'
    '      "order_service_pod": "order-service-698848b8fd-99qdr",\n'
    '      "user_service_pod": "user-service-7c5b498c66-dfxwf",\n'
    '      "product_service_pod": "product-service-588dbd774d-hvxqv"\n'
    '    }\n'
    '  }\n'
    '}'
)
code_run.font.name = 'Consolas'
code_run.font.size = Pt(8.5)
code_run.font.color.rgb = RGBColor(14, 116, 144)

# -------------------------------------------------------------
# 5. LOAD BALANCING EVALUATION
# -------------------------------------------------------------
add_heading_1("5. Kubernetes Load Balancing Evaluation")
add_paragraph(
    "Kubernetes achieves load balancing via the 'kube-proxy' component running on every node, which programs iptables / IPVS "
    "rules to distribute connections to active pod endpoints behind a Service."
)

# Load balancing chart
img_lb = os.path.join(assets_dir, "load_balancing_chart.png")
if os.path.exists(img_lb):
    doc.add_picture(img_lb, width=Inches(6.0))
    cap = doc.add_paragraph("Figure 3: Round-Robin Request Distribution Across Service Replicas.")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.runs[0].font.size = Pt(9)
    cap.runs[0].font.italic = True
    cap.paragraph_format.space_after = Pt(10)

add_paragraph(
    "During verification, 10 consecutive requests were dispatched through the service mesh. As illustrated in Figure 3, "
    "the traffic was distributed across all pod replicas without manual intervention: User Service replicas handled a 50%/50% "
    "share, and Product Service replicas distributed traffic in a 40%/30%/30% split, verifying round-robin distribution."
)

# -------------------------------------------------------------
# 6. LOCUST STRESS TESTING & BENCHMARKING
# -------------------------------------------------------------
add_heading_1("6. Locust Stress Testing & Performance Analysis")
add_paragraph(
    "To validate production readiness and observe cluster behavior under concurrent load, an automated stress test was "
    "executed using the Locust framework. The benchmark simulated 20 concurrent virtual users generating transactions "
    "and health pings over a sustained 30-second duration."
)

# Locust chart
img_loc = os.path.join(assets_dir, "locust_performance_chart.png")
if os.path.exists(img_loc):
    doc.add_picture(img_loc, width=Inches(6.0))
    cap = doc.add_paragraph("Figure 4: Locust Stress Testing Breakdown and Response Latency Percentiles.")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.runs[0].font.size = Pt(9)
    cap.runs[0].font.italic = True
    cap.paragraph_format.space_after = Pt(10)

# Locust Metrics Table
loc_table = doc.add_table(rows=5, cols=6)
loc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
loc_headers = ["Endpoint", "Type", "Requests", "Failures", "Median (ms)", "Avg Latency (ms)"]
for i, h in enumerate(loc_headers):
    c = loc_table.rows[0].cells[i]
    c.paragraphs[0].add_run(h).bold = True
    c.paragraphs[0].runs[0].font.size = Pt(9.5)
    set_cell_background(c, "E2E8F0")

loc_data = [
    ["POST /orders", "Cross-Service Write", "547", "0 (0.00%)", "49 ms", "64.25 ms"],
    ["GET /health", "Micro-Ping Check", "334", "0 (0.00%)", "27 ms", "35.20 ms"],
    ["GET /orders", "Database Read", "226", "0 (0.00%)", "350 ms", "724.48 ms"],
    ["Aggregated Total", "Full Workload", "1,107", "0 (0.00%)", "48 ms", "190.27 ms"]
]
for row_idx, row in enumerate(loc_data):
    for col_idx, val in enumerate(row):
        c = loc_table.rows[row_idx + 1].cells[col_idx]
        c.paragraphs[0].add_run(val)
        c.paragraphs[0].runs[0].font.size = Pt(9)
        c.paragraphs[0].paragraph_format.space_after = Pt(2)
        if col_idx == 3:
            c.paragraphs[0].runs[0].font.color.rgb = RGBColor(22, 101, 52)
        if row_idx == 3:
            c.paragraphs[0].runs[0].bold = True

doc.add_paragraph().paragraph_format.space_after = Pt(8)

# -------------------------------------------------------------
# 7. RESOURCE CONSUMPTION UNDER LOAD
# -------------------------------------------------------------
add_heading_1("7. Cluster Resource Utilization (kubectl top pods)")
add_paragraph(
    "Using the integrated Kubernetes Metrics Server addon, resource consumption was monitored across all running pods "
    "during peak Locust traffic. The metrics confirmed proportional CPU utilization across replicas:"
)
add_paragraph("CPU utilization ranged between 56m to 96m cores, with memory holding stable at ~85MiB.", "• Order Service Pods: ")
add_paragraph("CPU utilization scaled between 6m to 8m cores with ~68MiB memory footprint.", "• User & Product Pods: ")
add_paragraph("Redis database instances maintained an ultra-lean memory footprint under 6MiB with minimal CPU overhead.", "• Databases: ")

# -------------------------------------------------------------
# 8. CONCLUSION
# -------------------------------------------------------------
add_heading_1("8. Conclusion")
add_paragraph(
    "The project successfully demonstrated the fundamental principles of Cloud-Native Computing. By decomposing the application "
    "into three containerized services backed by dedicated databases, the system achieved clean architectural decoupling. "
    "Kubernetes proved effective at automated multi-node orchestration, internal CoreDNS service discovery, and zero-downtime "
    "load balancing. Under a sustained load of 1,107 requests generated by Locust, the application maintained 100% availability "
    "with a 0.00% failure rate and a 48ms median response latency."
)

output_docx = r"c:\Users\vinay\Downloads\cloud-microservices-lab\Cloud_Microservices_Lab_Report.docx"
doc.save(output_docx)
print(f"Report successfully saved to: {output_docx}")
