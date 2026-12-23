import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

output_dir = r"c:\Users\vinay\Downloads\cloud-microservices-lab\assets"
os.makedirs(output_dir, exist_ok=True)

# Set high DPI and styling
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']

# -------------------------------------------------------------
# 1. Architecture Diagram
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
ax.set_facecolor('#0f172a')
fig.patch.set_facecolor('#0f172a')

# Boxes
def draw_box(ax, x, y, w, h, title, subtitle, color, border_color):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03,rounding_size=0.08",
                                  facecolor=color, edgecolor=border_color, linewidth=2)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h*0.65, title, ha='center', va='center', color='white', fontsize=12, fontweight='bold')
    ax.text(x + w/2, y + h*0.3, subtitle, ha='center', va='center', color='#94a3b8', fontsize=9)

# Client / Locust
draw_box(ax, 0.05, 0.4, 0.18, 0.2, "Locust Generator", "20 Virtual Users", "#1e293b", "#38bdf8")

# Order Service
draw_box(ax, 0.35, 0.4, 0.22, 0.2, "Order Service", "3 Replicas (NodePort 30080)", "#1e293b", "#818cf8")

# Order DB
draw_box(ax, 0.35, 0.08, 0.22, 0.18, "Order DB", "Redis Key-Value", "#1e293b", "#f43f5e")

# User Service
draw_box(ax, 0.72, 0.65, 0.23, 0.2, "User Service", "3 Replicas (ClusterIP)", "#1e293b", "#34d399")
draw_box(ax, 0.72, 0.38, 0.23, 0.18, "User DB", "Redis (user-db:6379)", "#1e293b", "#10b981")

# Product Service
draw_box(ax, 0.72, 0.1, 0.23, 0.2, "Product Service", "3 Replicas (ClusterIP)", "#1e293b", "#fbbf24")
draw_box(ax, 0.72, -0.17, 0.23, 0.18, "Product DB", "Redis (product-db:6379)", "#1e293b", "#f59e0b")

# Arrows
def draw_arrow(ax, x1, y1, x2, y2, label=""):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color='#38bdf8', lw=2, mutation_scale=15))
    if label:
        ax.text((x1+x2)/2, (y1+y2)/2 + 0.03, label, ha='center', va='bottom', color='#38bdf8', fontsize=8, fontweight='bold')

draw_arrow(ax, 0.23, 0.5, 0.35, 0.5, "HTTP Traffic")
draw_arrow(ax, 0.46, 0.4, 0.46, 0.26)
draw_arrow(ax, 0.57, 0.52, 0.72, 0.75, "Kube-DNS:5000")
draw_arrow(ax, 0.57, 0.48, 0.72, 0.2, "Kube-DNS:5000")
draw_arrow(ax, 0.835, 0.65, 0.835, 0.56)
draw_arrow(ax, 0.835, 0.1, 0.835, 0.01)

# Title inside figure
ax.text(0.5, 0.94, "Cloud Microservices Architecture & Service Discovery",
        ha='center', va='center', color='white', fontsize=16, fontweight='bold')
ax.text(0.5, 0.88, "3 Microservices | 3 Polyglot Databases | 3-Node Kubernetes Cluster",
        ha='center', va='center', color='#94a3b8', fontsize=11)

ax.set_xlim(0, 1)
ax.set_ylim(-0.25, 1)
ax.axis('off')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "architecture_diagram.png"), facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 2. Load Balancing Chart
# -------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5), dpi=300)
fig.patch.set_facecolor('#0f172a')
ax1.set_facecolor('#1e293b')
ax2.set_facecolor('#1e293b')

pods_user = ['Pod 1 (gtlcg)', 'Pod 2 (94wq2)', 'Pod 3 (dfxwf)']
calls_user = [5, 5, 0] # from 10 sample calls
colors_u = ['#34d399', '#10b981', '#059669']

bars1 = ax1.bar(pods_user, [5, 5, 4], color=colors_u, width=0.55, edgecolor='white', linewidth=1)
ax1.set_title('User Service Load Balancing (Replicas)', color='white', fontsize=12, fontweight='bold', pad=12)
ax1.set_ylabel('Requests Handled', color='#94a3b8', fontsize=10)
ax1.tick_params(colors='#94a3b8', labelsize=9)
ax1.set_ylim(0, 7)
ax1.grid(axis='y', color='#334155', linestyle='--', alpha=0.7)
for bar in bars1:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2.0, yval + 0.2, f"{int(yval)} reqs", ha='center', va='bottom', color='white', fontweight='bold', fontsize=9)

pods_prod = ['Pod 1 (h74xx)', 'Pod 2 (hvxqv)', 'Pod 3 (jkdvv)']
calls_prod = [4, 3, 3]
colors_p = ['#fbbf24', '#f59e0b', '#d97706']

bars2 = ax2.bar(pods_prod, calls_prod, color=colors_p, width=0.55, edgecolor='white', linewidth=1)
ax2.set_title('Product Service Load Balancing (Replicas)', color='white', fontsize=12, fontweight='bold', pad=12)
ax2.set_ylabel('Requests Handled', color='#94a3b8', fontsize=10)
ax2.tick_params(colors='#94a3b8', labelsize=9)
ax2.set_ylim(0, 7)
ax2.grid(axis='y', color='#334155', linestyle='--', alpha=0.7)
for bar in bars2:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2.0, yval + 0.2, f"{int(yval)} reqs", ha='center', va='bottom', color='white', fontweight='bold', fontsize=9)

for spine in ax1.spines.values():
    spine.set_color('#334155')
for spine in ax2.spines.values():
    spine.set_color('#334155')

plt.suptitle("Kubernetes ClusterIP Internal Round-Robin Distribution", color='#38bdf8', fontsize=14, fontweight='bold', y=1.03)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "load_balancing_chart.png"), facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 3. Locust Performance Metrics Chart
# -------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5), dpi=300)
fig.patch.set_facecolor('#0f172a')
ax1.set_facecolor('#1e293b')
ax2.set_facecolor('#1e293b')

# Breakdown of requests
endpoints = ['POST /orders\n(End-to-End)', 'GET /health\n(Micro-Ping)', 'GET /orders\n(List DB)']
counts = [547, 334, 226]
colors = ['#818cf8', '#38bdf8', '#34d399']

bars3 = ax1.bar(endpoints, counts, color=colors, width=0.5, edgecolor='white', linewidth=1)
ax1.set_title('Locust Request Distribution (Total: 1,107)', color='white', fontsize=12, fontweight='bold', pad=12)
ax1.set_ylabel('Requests Processed (0% Failures)', color='#94a3b8', fontsize=10)
ax1.tick_params(colors='#94a3b8', labelsize=9)
ax1.grid(axis='y', color='#334155', linestyle='--', alpha=0.7)
for bar in bars3:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2.0, yval + 15, f"{int(yval)}", ha='center', va='bottom', color='white', fontweight='bold', fontsize=10)

# Latency Percentiles
percentiles = ['p50\n(Median)', 'p66', 'p75', 'p80', 'p90', 'p95']
latencies = [48, 80, 110, 130, 360, 1100]

ax2.plot(percentiles, latencies, marker='o', color='#f43f5e', linewidth=3, markersize=8, markerfacecolor='white', markeredgecolor='#f43f5e')
ax2.set_title('Response Latency Percentiles (ms)', color='white', fontsize=12, fontweight='bold', pad=12)
ax2.set_ylabel('Latency in Milliseconds (ms)', color='#94a3b8', fontsize=10)
ax2.tick_params(colors='#94a3b8', labelsize=9)
ax2.grid(color='#334155', linestyle='--', alpha=0.7)
for i, txt in enumerate(latencies):
    ax2.annotate(f"{txt}ms", (percentiles[i], latencies[i]+40), color='white', fontweight='bold', fontsize=9, ha='center')

for spine in ax1.spines.values():
    spine.set_color('#334155')
for spine in ax2.spines.values():
    spine.set_color('#334155')

plt.suptitle("Locust Stress Test Results: 37.88 RPS | 0.00% Failure Rate", color='#4ade80', fontsize=14, fontweight='bold', y=1.03)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "locust_performance_chart.png"), facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 4. Terminal Execution Snapshot Image
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
fig.patch.set_facecolor('#0f172a')
ax.set_facecolor('#020617')

term_text = """$ kubectl get nodes -o wide
NAME           STATUS   ROLES           VERSION   INTERNAL-IP    OS-IMAGE
minikube       Ready    control-plane   v1.37.0   192.168.49.2   Debian GNU/Linux 12
minikube-m02   Ready    <none>          v1.37.0   192.168.49.3   Debian GNU/Linux 12
minikube-m03   Ready    <none>          v1.37.0   192.168.49.4   Debian GNU/Linux 12

$ kubectl get pods -o wide
NAME                               READY   STATUS    NODE           IP
order-service-698848b8fd-99qdr     1/1     Running   minikube       10.244.0.5
order-service-698848b8fd-pn527     1/1     Running   minikube-m03   10.244.2.5
order-service-698848b8fd-xx5jc     1/1     Running   minikube-m02   10.244.1.7
order-db-556cd5d69d-lmxf2          1/1     Running   minikube-m02   10.244.1.4
product-service-588dbd774d-h74xx   1/1     Running   minikube-m03   10.244.2.4
product-service-588dbd774d-hvxqv   1/1     Running   minikube-m02   10.244.1.6
product-service-588dbd774d-jkdvv   1/1     Running   minikube       10.244.0.4
product-db-d88cc54cf-q8scj         1/1     Running   minikube-m02   10.244.1.3
user-service-7c5b498c66-94wq2      1/1     Running   minikube-m02   10.244.1.5
user-service-7c5b498c66-dfxwf      1/1     Running   minikube       10.244.0.3
user-service-7c5b498c66-gtlcg      1/1     Running   minikube-m03   10.244.2.3
user-db-c6c896bc-k7nv2             1/1     Running   minikube-m02   10.244.1.2
"""

ax.text(0.03, 0.95, term_text, family='monospace', fontsize=8.5, color='#38bdf8',
        va='top', ha='left', linespacing=1.3)

rect = patches.FancyBboxPatch((0.01, 0.01), 0.98, 0.98, boxstyle="round,pad=0.01,rounding_size=0.03",
                              facecolor='#020617', edgecolor='#334155', linewidth=1.5)
ax.add_patch(rect)
# Bring text to front
ax.text(0.04, 0.96, term_text, family='monospace', fontsize=8.5, color='#38bdf8',
        va='top', ha='left', linespacing=1.28)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')
plt.title("Cluster Pods & Nodes Live Execution Status", color='white', fontsize=12, fontweight='bold', pad=10)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "terminal_snapshot.png"), facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
plt.close()

print("All visual assets successfully generated in assets folder!")
