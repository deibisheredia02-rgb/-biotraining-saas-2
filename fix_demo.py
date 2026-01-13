import re

with open("demo_completa.py", "r", encoding="utf-8") as f:
    content = f.read()

# Fix Flet 0.21 -> 0.80 compatibility
# Assuming the error "Did you mean Colors?" implies UpperCase class usage
content = content.replace("ft.colors.", "ft.Colors.")
content = content.replace("ft.icons.", "ft.Icons.")
# Also fix FontWeight if needed, usually it is ft.FontWeight.BOLD which is fine.

# Inject Campaigns Route
route_injection = """        elif page.route == "/dashboard":
            page.views.append(build_dashboard())
        elif page.route == "/campaigns":
            page.views.append(build_campaigns())"""

content = content.replace('elif page.route == "/dashboard":\n            page.views.append(build_dashboard())', route_injection)

# Inject Sidebar Link in Dashboard
# Finding the campaigns button in dashboard sidebar
# It was: build_nav_item(ft.Icons.CAMPAIGN, t("nav_services"), False),
# We want to make it clickable to /campaigns

# Note: nav_services title is used for Campaigns icon in the demo code
sidebar_replacement = 'build_nav_item(ft.Icons.CAMPAIGN, "Campañas", False, "/campaigns"),'
# We need to update build_nav_item signature to accept route
# currently: def build_nav_item(icon, label, active=False):

nav_item_def_old = '    def build_nav_item(icon, label, active=False):'
nav_item_def_new = '    def build_nav_item(icon, label, active=False, route=None):'
content = content.replace(nav_item_def_old, nav_item_def_new)

nav_item_body_old = 'padding=15, bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.CYAN) if active else None, border_radius=10,'
nav_item_body_new = 'padding=15, bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.CYAN) if active else None, border_radius=10, on_click=lambda _: page.go(route) if route else None,'
content = content.replace(nav_item_body_old, nav_item_body_new)

# Now actual replacement in dashboard sidebar calls
# The line in dashboard is: build_nav_item(ft.Icons.CAMPAIGN, t("nav_services"), False),
# We change it to link to /campaigns
content = content.replace('build_nav_item(ft.Icons.CAMPAIGN, t("nav_services"), False),', 'build_nav_item(ft.Icons.CAMPAIGN, "Campañas", False, "/campaigns"),')


# Add build_campaigns function
campaigns_view_code = """
    def build_campaigns():
        # Reusing sidebar logic by copying it or simplifying
        # For demo speed, we just copy the sidebar structure
        sidebar = ft.Container(
            content=ft.Column([
                ft.Container(
                    content=ft.Row([
                        ft.Image(src="static/images/logo.png", width=40, height=40, fit=ft.ImageFit.CONTAIN),
                        ft.Text("BioTraining", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                    ], spacing=10),
                    padding=20,
                ),
                ft.Divider(color=ft.Colors.with_opacity(0.1, ft.Colors.WHITE)),
                ft.Container(height=20),
                build_nav_item(ft.Icons.DASHBOARD, "Dashboard", False, "/dashboard"),
                build_nav_item(ft.Icons.CAMPAIGN, "Campañas", True, "/campaigns"),
                ft.Container(expand=True),
                ft.IconButton(ft.Icons.LOGOUT, icon_color=ft.Colors.GREY_500, on_click=lambda _: page.go("/")),
            ]),
            width=250, bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.WHITE),
        )

        # Mock Data
        rows = []
        campaign_data = [
            {"name": "Bienvenida 2026", "type": "EMAIL", "status": "ACTIVE", "sent": "1.2k", "open": "45%"},
            {"name": "Promo Verano", "type": "SOCIAL", "status": "DRAFT", "sent": "-", "open": "-"},
            {"name": "Nurturing Q1", "type": "NURTURING", "status": "PAUSED", "sent": "500", "open": "32%"},
        ]
        
        for c in campaign_data:
            status_color = ft.Colors.GREEN_400 if c["status"] == "ACTIVE" else ft.Colors.GREY_500
            if c["status"] == "PAUSED": status_color = ft.Colors.YELLOW_600
            
            rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(c["name"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD)),
                ft.DataCell(ft.Container(content=ft.Text(c["type"], size=10, color=ft.Colors.WHITE), bgcolor=ft.Colors.BLUE_900, padding=5, border_radius=4)),
                ft.DataCell(ft.Row([ft.Container(width=8, height=8, bgcolor=status_color, border_radius=4), ft.Text(c["status"], color=ft.Colors.GREY_400)], spacing=5)),
                ft.DataCell(ft.Text(c["sent"], color=ft.Colors.GREY_300)),
                ft.DataCell(ft.Text(c["open"], color=ft.Colors.CYAN_400)),
                ft.DataCell(ft.Row([ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.GREY_500), ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED_400)])),
            ]))

        return ft.View(
            "/campaigns",
            controls=[
                ft.Row([
                    sidebar,
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Column([
                                    ft.Text("Gestión de Campañas", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                    ft.Text("Fase 2: Gestión completa", size=14, color=ft.Colors.GREY_500),
                                ]),
                                ft.Container(expand=True),
                                ft.ElevatedButton("Nueva Campaña", icon=ft.Icons.ADD, style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE))
                            ]),
                            ft.Container(height=20),
                            ft.DataTable(
                                columns=[
                                    ft.DataColumn(ft.Text("Nombre", color=ft.Colors.GREY_500)),
                                    ft.DataColumn(ft.Text("Tipo", color=ft.Colors.GREY_500)),
                                    ft.DataColumn(ft.Text("Estado", color=ft.Colors.GREY_500)),
                                    ft.DataColumn(ft.Text("Enviados", color=ft.Colors.GREY_500)),
                                    ft.DataColumn(ft.Text("Apertura", color=ft.Colors.GREY_500)),
                                    ft.DataColumn(ft.Text("Acciones", color=ft.Colors.GREY_500)),
                                ],
                                rows=rows,
                                border=ft.border.all(1, ft.Colors.with_opacity(0.1, ft.Colors.WHITE)),
                                border_radius=10,
                                heading_row_color=ft.Colors.with_opacity(0.05, ft.Colors.WHITE),
                                width=1000,
                            )
                        ], spacing=20, scroll=ft.ScrollMode.AUTO),
                        expand=True, padding=30, bgcolor="#0A0A0A",
                    ),
                ], expand=True),
            ],
            bgcolor="#0A0A0A", padding=0,
        )
"""

# Insert before main execution
content = content.replace("    page.go(\"/\")", "    page.go(\"/\")\n" + campaigns_view_code)

with open("demo_v2.py", "w", encoding="utf-8") as f:
    f.write(content)

print("demo_v2.py created")
