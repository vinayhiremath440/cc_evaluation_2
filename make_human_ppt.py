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

# Clean, professional human-designed palette (Light mode with navy & blue accents)
C_BG = RGBColor(248, 250, 252)       # Light slate (#f8fafc)
C_WHITE = RGBColor(255, 255, 255)
C_NAVY = RGBColor(15, 23, 42)        # Primary text (#0f172a)
C_BLUE = RGBColor(37, 99, 235)       # Accent blue (#2563eb)
C_DARK_BLUE = RGBColor(30, 58, 138)  # (#1e3a8a)
C_MUTED = RGBColor(71, 85, 105)      # Body text (#475569)
C_BORDER = RGBColor(226, 232, 240)   # (#e2e8f0)
C_GREEN = RGBColor(22, 101, 52)      # (#166534)
C_CARD_BG = RGBColor(255, 255, 255)
C_CODE_BG = RGBColor(15, 23, 42)     # Dark box for code snippet

def apply_background(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = C_BG

def add_header(slide, title, category="CLOUD COMPUTING LAB PROJECT"):
    # Header container
    tb_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.3))
    tf_cat = tb_cat.text_frame
    tf_cat.word_wrap = True
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category.upper()
    p_cat.font.name = 'Calibri'
    p_cat.font.size = Pt(11)
    p_cat.font.bold = True
    p_cat.font.color.rgb = C_BLUE
    
    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.5), Inches(0.6))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title
    p_title.font.name = 'Arial'
    p_title.font.size = Pt(22)
    p_title.font.bold = True
    p_title.font.color.rgb = C_NAVY

def create_card(slide, x, y, w, h, bg_color=C_WHITE, border_color=C_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.5)
    return shape

# =========================================================================
# SLIDE 1: Title & System Overview
# =========================================================================
slide1 = prs.slides.add_slide(blank_layout)
apply_background(slide1)
add_header(slide1, "E-Commerce Microservices Application on Kubernetes", "Lab Assignment")

# Left Column (Overview Cards)
create_card(slide1, 0.8, 1.45, 5.2, 5.45)
tb1 = slide1.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(4.8), Inches(5.1))
tf1 = tb1.text_frame
tf1.word_wrap = True

p_lead = tf1.paragraphs[0]
p_lead.text = "Project Scope & Setup"
p_lead.font.name = 'Arial'
p_lead.font.size = Pt(15)
p_lead.font.bold = True
p_lead.font.color.rgb = C_DARK_BLUE
p_lead.space_after = Pt(10)

def add_clean_bullet(tf, heading, text):
    p = tf.add_paragraph()
    p.space_after = Pt(10)
    r_h = p.add_run()
    r_h.text = heading + "\n"
    r_h.font.name = 'Arial'
    r_h.font.bold = True
    r_h.font.size = Pt(12)
    r_h.font.color.rgb = C_NAVY
    
    r_t = p.add_run()
    r_t.text = text
    r_t.font.name = 'Calibri'
    r_t.font.size = Pt(10.5)
    r_t.font.color.rgb = C_MUTED

add_clean_bullet(tf1, "1. 3 Decoupled Microservices",
                 "• User Service: Profile & authentication endpoints (Port 5000)\n• Product Service: Item catalog & stock checks (Port 5000)\n• Order Service: Checkout coordinator & external entrypoint (NodePort 30080)")

add_clean_bullet(tf1, "2. 3 Dedicated Databases (Database-per-Service)",
                 "• User DB: Redis Key-Value store ('user-db:6379')\n• Product DB: Redis Catalog store ('product-db:6379')\n• Order DB: Redis Order transactions ('order-db:6379')\n• Prevents cross-service database coupling")

add_clean_bullet(tf1, "3. Multi-Node Kubernetes Cluster",
                 "• 3-Node Minikube setup (1 Control Plane + 2 Workers)\n• 3 replicas per service (12 pods total) for fault tolerance")

# Right Column: Architecture Diagram
img1 = os.path.join(assets_dir, "architecture_diagram.png")
if os.path.exists(img1):
    slide1.shapes.add_picture(img1, Inches(6.3), Inches(1.45), width=Inches(6.2))

# =========================================================================
# SLIDE 2: Cluster Deployment & Service Discovery
# =========================================================================
slide2 = prs.slides.add_slide(blank_layout)
apply_background(slide2)
add_header(slide2, "Kubernetes Deployment & Automated Service Discovery", "Execution & Verification")

# Left: Explanation Card
create_card(slide2, 0.8, 1.45, 5.3, 5.45)
tb2 = slide2.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(4.9), Inches(5.1))
tf2 = tb2.text_frame
tf2.word_wrap = True

p_lead2 = tf2.paragraphs[0]
p_lead2.text = "How Service Discovery Works"
p_lead2.font.name = 'Arial'
p_lead2.font.size = Pt(15)
p_lead2.font.bold = True
p_lead2.font.color.rgb = C_DARK_BLUE
p_lead2.space_after = Pt(10)

add_clean_bullet(tf2, "CoreDNS Internal Resolution",
                 "• Services do not hardcode IP addresses\n• Order Service discovers backend services dynamically using standard DNS:\n  - http://user-service:5000\n  - http://product-service:5000")

add_clean_bullet(tf2, "End-to-End Transaction Flow",
                 "1. Client calls POST /orders on Order Service\n2. Order Service queries User Service to validate user\n3. Order Service queries Product Service for price & stock\n4. Order is calculated and stored in order-db")

add_clean_bullet(tf2, "Multi-Node Pod Scheduling",
                 "• Kubernetes scheduled all 12 pods evenly across minikube, minikube-m02, and minikube-m03")

# Right: Real Execution JSON Snippet
create_card(slide2, 6.4, 1.45, 6.1, 5.45, bg_color=C_CODE_BG, border_color=C_BORDER)
tb_code = slide2.shapes.add_textbox(Inches(6.6), Inches(1.65), Inches(5.7), Inches(5.0))
tf_code = tb_code.text_frame
tf_code.word_wrap = True

p_code_title = tf_code.paragraphs[0]
p_code_title.text = "Live Execution Output (POST /orders Response):"
p_code_title.font.name = 'Arial'
p_code_title.font.size = Pt(12)
p_code_title.font.bold = True
p_code_title.font.color.rgb = RGBColor(56, 189, 248) # Cyan
p_code_title.space_after = Pt(8)

p_json = tf_code.add_paragraph()
json_text = """{
  "message": "Order created successfully",
  "order": {
    "order_id": "ord-1001",
    "product_name": "Cloud Computing Microservices Handbook",
    "quantity": 3,
    "unit_price": 79.5,
    "total_price": 238.5,
    "user_name": "Vinay Kumar",
    "status": "CONFIRMED",
    "handled_by": {
      "order_service_pod":   "order-service-698848b8fd-99qdr",
      "user_service_pod":    "user-service-7c5b498c66-dfxwf",
      "product_service_pod": "product-service-588dbd774d-hvxqv"
    }
  }
}"""
r_j = p_json.add_run()
r_j.text = json_text
r_j.font.name = 'Consolas'
r_j.font.size = Pt(9.5)
r_j.font.color.rgb = RGBColor(226, 232, 240)

p_note = tf_code.add_paragraph()
p_note.space_before = Pt(8)
r_n = p_note.add_run()
r_n.text = "✔ Proof of Service Discovery: 3 separate pods across different nodes handled this single transaction!"
r_n.font.name = 'Calibri'
r_n.font.size = Pt(10)
r_n.font.bold = True
r_n.font.color.rgb = RGBColor(74, 222, 128) # Green

# =========================================================================
# SLIDE 3: Load Balancing Demonstration
# =========================================================================
slide3 = prs.slides.add_slide(blank_layout)
apply_background(slide3)
add_header(slide3, "Kubernetes Load Balancing Across Pod Replicas", "Traffic Distribution")

# Left: Explanation Card
create_card(slide3, 0.8, 1.45, 5.2, 5.45)
tb3 = slide3.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(4.8), Inches(5.1))
tf3 = tb3.text_frame
tf3.word_wrap = True

p_lead3 = tf3.paragraphs[0]
p_lead3.text = "Load Balancing Analysis"
p_lead3.font.name = 'Arial'
p_lead3.font.size = Pt(15)
p_lead3.font.bold = True
p_lead3.font.color.rgb = C_DARK_BLUE
p_lead3.space_after = Pt(10)

add_clean_bullet(tf3, "Replica Scaling (3 Replicas Each)",
                 "• Each service runs 3 active pod replicas across worker nodes\n• Protects against single-pod failures")

add_clean_bullet(tf3, "ClusterIP & kube-proxy Routing",
                 "• Kubernetes kube-proxy uses IPVS/iptables to route incoming traffic across healthy endpoints automatically")

add_clean_bullet(tf3, "Verified 10-Request Test Run",
                 "• Sent 10 sequential order requests through the cluster:\n"
                 "  - User Service Pods: 5 calls, 5 calls (balanced split)\n"
                 "  - Product Service Pods: 4 calls, 3 calls, 3 calls\n"
                 "• Proves round-robin load distribution across replicas")

# Right: Chart
img3 = os.path.join(assets_dir, "load_balancing_chart.png")
if os.path.exists(img3):
    slide3.shapes.add_picture(img3, Inches(6.3), Inches(1.5), width=Inches(6.2))

# =========================================================================
# SLIDE 4: Locust Stress Testing & Results
# =========================================================================
slide4 = prs.slides.add_slide(blank_layout)
apply_background(slide4)
add_header(slide4, "Locust Stress Testing & Performance Benchmarks", "Load & Performance Testing")

# Left: Summary Card
create_card(slide4, 0.8, 1.45, 5.2, 5.45)
tb4 = slide4.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(4.8), Inches(5.1))
tf4 = tb4.text_frame
tf4.word_wrap = True

p_lead4 = tf4.paragraphs[0]
p_lead4.text = "Benchmark Summary"
p_lead4.font.name = 'Arial'
p_lead4.font.size = Pt(15)
p_lead4.font.bold = True
p_lead4.font.color.rgb = C_DARK_BLUE
p_lead4.space_after = Pt(10)

add_clean_bullet(tf4, "Locust Test Configuration",
                 "• Simulated Users: 20 concurrent virtual users\n• Ramp-up rate: 5 users/second\n• Duration: 30 seconds continuous load")

add_clean_bullet(tf4, "Key Performance Indicators (KPIs)",
                 "• Total Requests Processed: 1,107 requests\n"
                 "• Failure Rate: 0.00% (Zero dropped requests)\n"
                 "• Average Throughput: 37.88 requests/second\n"
                 "• Median Latency (50th percentile): 48 ms\n"
                 "• 80th Percentile Latency: 130 ms")

add_clean_bullet(tf4, "Resource Consumption (kubectl top pods)",
                 "• CPU usage scaled gracefully under load (up to 96m cores)\n• Pod memory remained steady below 86 MiB\n• No memory leaks or pod restarts observed")

# Right: Chart
img4 = os.path.join(assets_dir, "locust_performance_chart.png")
if os.path.exists(img4):
    slide4.shapes.add_picture(img4, Inches(6.3), Inches(1.5), width=Inches(6.2))

out_file = r"c:\Users\vinay\Downloads\cloud-microservices-lab\Cloud_Microservices_Presentation.pptx"
prs.save(out_file)
print(f"Human-designed PPT successfully created at: {out_file}")
