import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

blank_layout = prs.slide_layouts[6]
assets_dir = r"c:\Users\vinay\Downloads\cloud-microservices-lab\assets"

# Colors
C_DARK = RGBColor(15, 23, 42)      # #0f172a
C_CARD = RGBColor(30, 41, 59)      # #1e293b
C_CYAN = RGBColor(56, 189, 248)    # #38bdf8
C_GREEN = RGBColor(74, 222, 128)   # #4ade80
C_WHITE = RGBColor(255, 255, 255)
C_MUTED = RGBColor(148, 163, 184)  # #94a3b8
C_BORDER = RGBColor(51, 65, 85)

def apply_background(slide):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = C_DARK

def add_header(slide, title_text, category_text="CLOUD COMPUTING PROJECT"):
    # Category tag
    tb_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.35))
    tf_cat = tb_cat.text_frame
    tf_cat.word_wrap = True
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category_text.upper()
    p_cat.font.size = Pt(11)
    p_cat.font.bold = True
    p_cat.font.color.rgb = C_CYAN
    
    # Title
    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.5), Inches(0.65))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(22)
    p_title.font.bold = True
    p_title.font.color.rgb = C_WHITE

# =========================================================================
# SLIDE 1: Architecture & Overview
# =========================================================================
slide1 = prs.slides.add_slide(blank_layout)
apply_background(slide1)
add_header(slide1, "Cloud Microservices Architecture & 3-Node Kubernetes Cluster", "Architecture & Overview")

# Left text box
tb1 = slide1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.2), Inches(5.4))
tf1 = tb1.text_frame
tf1.word_wrap = True

def add_bullet(tf, title, body):
    p = tf.add_paragraph()
    p.space_after = Pt(14)
    run_t = p.add_run()
    run_t.text = title + "\n"
    run_t.font.bold = True
    run_t.font.size = Pt(13)
    run_t.font.color.rgb = C_GREEN
    
    run_b = p.add_run()
    run_b.text = body
    run_b.font.size = Pt(11)
    run_b.font.color.rgb = C_MUTED

# Initial paragraph
p0 = tf1.paragraphs[0]
p0.text = "System Highlights:"
p0.font.bold = True
p0.font.size = Pt(15)
p0.font.color.rgb = C_CYAN
p0.space_after = Pt(10)

add_bullet(tf1, "1. Three Independent Microservices",
           "• User Service (Auth/Profiles, Port 5000)\n• Product Service (Inventory/Catalog, Port 5000)\n• Order Service (Payment/Checkout, NodePort 30080)")

add_bullet(tf1, "2. Polyglot Persistence (Database-per-Service)",
           "• 3 Dedicated Databases: user-db, product-db, order-db\n• Ensures data isolation & loose coupling between tiers")

add_bullet(tf1, "3. Kubernetes Multi-Node Infrastructure",
           "• 3-Node Minikube Cluster: 1 Control Plane + 2 Workers\n• 3 Replicas per service (total 12 pods) for fault tolerance")

# Right image
img_path1 = os.path.join(assets_dir, "architecture_diagram.png")
if os.path.exists(img_path1):
    slide1.shapes.add_picture(img_path1, Inches(6.2), Inches(1.5), width=Inches(6.4))

# =========================================================================
# SLIDE 2: Deployment & Service Discovery
# =========================================================================
slide2 = prs.slides.add_slide(blank_layout)
apply_background(slide2)
add_header(slide2, "Kubernetes Deployment & Automated Service Discovery", "Service Discovery & Deployment")

# Left image (Terminal snapshot)
img_path2 = os.path.join(assets_dir, "terminal_snapshot.png")
if os.path.exists(img_path2):
    slide2.shapes.add_picture(img_path2, Inches(0.8), Inches(1.5), width=Inches(6.2))

# Right text box
tb2 = slide2.shapes.add_textbox(Inches(7.2), Inches(1.5), Inches(5.3), Inches(5.4))
tf2 = tb2.text_frame
tf2.word_wrap = True

p0 = tf2.paragraphs[0]
p0.text = "Service Discovery Mechanics:"
p0.font.bold = True
p0.font.size = Pt(15)
p0.font.color.rgb = C_CYAN
p0.space_after = Pt(10)

add_bullet(tf2, "CoreDNS Internal Service Naming",
           "• Services communicate via DNS: 'http://user-service:5000' and 'http://product-service:5000'\n• Eliminates hardcoded IP dependencies completely")

add_bullet(tf2, "Real Cross-Service Verification",
           "• When creating an order, Order Service queries User & Product services concurrently\n• Response metadata reveals exact handling pods across nodes:\n  user: user-service-7c5b498c66-dfxwf\n  product: product-service-588dbd774d-hvxqv\n  order: order-service-698848b8fd-99qdr")

add_bullet(tf2, "Cluster Scheduling",
           "• Kubernetes distributed pods evenly across minikube, minikube-m02, and minikube-m03")

# =========================================================================
# SLIDE 3: Load Balancing Demonstration
# =========================================================================
slide3 = prs.slides.add_slide(blank_layout)
apply_background(slide3)
add_header(slide3, "Kubernetes ClusterIP & NodePort Load Balancing", "Load Balancing Verification")

# Left text box
tb3 = slide3.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.2), Inches(5.4))
tf3 = tb3.text_frame
tf3.word_wrap = True

p0 = tf3.paragraphs[0]
p0.text = "Load Balancing Mechanisms:"
p0.font.bold = True
p0.font.size = Pt(15)
p0.font.color.rgb = C_CYAN
p0.space_after = Pt(10)

add_bullet(tf3, "Multi-Replica Horizontal Scaling",
           "• Each microservice runs 3 active pod replicas\n• Monitored by Kubernetes Deployment controllers")

add_bullet(tf3, "ClusterIP & kube-proxy Distribution",
           "• Kubernetes kube-proxy uses iptables/IPVS to distribute traffic evenly across healthy pods\n• Verified by 10 sequential order requests:\n  - User Service: 50% / 50% split across active nodes\n  - Product Service: 40% / 30% / 30% distribution")

add_bullet(tf3, "External Access via NodePort",
           "• Order Service exposed externally via NodePort 30080 for Locust client load injection")

# Right image (Load Balancing Chart)
img_path3 = os.path.join(assets_dir, "load_balancing_chart.png")
if os.path.exists(img_path3):
    slide3.shapes.add_picture(img_path3, Inches(6.2), Inches(1.6), width=Inches(6.4))

# =========================================================================
# SLIDE 4: Locust Stress Testing & Metrics
# =========================================================================
slide4 = prs.slides.add_slide(blank_layout)
apply_background(slide4)
add_header(slide4, "Locust Load Testing: Performance Benchmarks & Pod Metrics", "Stress Testing & Results")

# Left text box (KPIs)
tb4 = slide4.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.2), Inches(5.4))
tf4 = tb4.text_frame
tf4.word_wrap = True

p0 = tf4.paragraphs[0]
p0.text = "Locust Benchmark Summary:"
p0.font.bold = True
p0.font.size = Pt(15)
p0.font.color.rgb = C_CYAN
p0.space_after = Pt(10)

add_bullet(tf4, "Zero Failure Rate (0.00%)",
           "• 1,107 Total requests executed over 30s\n• 20 Concurrent virtual users, spawn rate: 5 users/sec\n• Exact 0 dropped packets or 5xx server errors")

add_bullet(tf4, "Throughput & Latency Performance",
           "• Throughput: 37.88 requests/second\n• Median Latency (p50): 48 milliseconds\n• 80th Percentile Latency: 130 milliseconds\n• 95th Percentile Latency: 1,100 milliseconds")

add_bullet(tf4, "Resource Utilization (kubectl top pods)",
           "• CPU scaled gracefully up to 96m on order-service\n• Memory usage remained steady under 86Mi per pod\n• Demonstrated high container resource efficiency")

# Right image (Locust performance chart)
img_path4 = os.path.join(assets_dir, "locust_performance_chart.png")
if os.path.exists(img_path4):
    slide4.shapes.add_picture(img_path4, Inches(6.2), Inches(1.6), width=Inches(6.4))

output_pptx = r"c:\Users\vinay\Downloads\cloud-microservices-lab\Cloud_Microservices_Kubernetes_Presentation.pptx"
prs.save(output_pptx)
print(f"Presentation successfully saved to: {output_pptx}")
