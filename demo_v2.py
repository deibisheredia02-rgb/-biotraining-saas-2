"""
BioTraining SaaS - Demo Completa con Multi-idioma
Sistema i18n integrado con selector de idioma en cuadro de diálogo.
"""
import flet as ft
from datetime import datetime

# --- DICCIONARIO DE TRADUCCIONES ---
TRANSLATIONS = {
    "es": {
        "nav_home": "Inicio",
        "nav_services": "Servicios",
        "nav_pricing": "Precios",
        "nav_login": "Iniciar Sesión",
        "nav_free_trial": "Prueba Gratis",
        "hero_badge": "Ahorra hasta 70% vs. HubSpot",
        "hero_title_1": "Automatiza tu Marketing Digital",
        "hero_title_2": "sin Código",
        "hero_subtitle": "Plataforma SaaS completa con IA para automatizar email marketing, redes sociales, lead nurturing y CRM. Integración nativa con n8n.",
        "hero_cta_start": "Empezar Gratis - 14 días",
        "hero_cta_demo": "Ver Dashboard Demo",
        "hero_social_proof": "Más de 100+ empresas confían en nosotros",
        "hero_no_card": "Sin tarjeta de crédito",
        "stats_campaigns": "Campañas Activas",
        "stats_emails": "Emails Enviados/día",
        "stats_uptime": "Uptime Garantizado",
        "stats_support": "Soporte Disponible",
        "cta_ready": "¿Listo para automatizar tu marketing?",
        "cta_join": "Únete a más de 100 empresas que ya están creciendo con BioTraining",
        "cta_button": "Empezar Gratis - 14 días de prueba",
        "footer_rights": "© 2026 BioTraining Consultores",
        "footer_terms": "Términos",
        "footer_privacy": "Privacidad",
        "footer_contact": "Contacto",
        "lang_title": "Seleccionar Idioma",
        "lang_es": "Español",
        "lang_en": "Inglés",
        "dashboard_welcome": "¡Bienvenido, Usuario!",
        "dashboard_update": "Última actualización",
        "dashboard_new_campaign": "Nueva Campaña",
        "metric_sent": "Emails Enviados",
        "metric_open": "Tasa de Apertura",
        "metric_conv": "Conversiones",
        "metric_roi": "ROI",
    },
    "en": {
        "nav_home": "Home",
        "nav_services": "Services",
        "nav_pricing": "Pricing",
        "nav_login": "Log In",
        "nav_free_trial": "Free Trial",
        "hero_badge": "Save up to 70% vs. HubSpot",
        "hero_title_1": "Automate your Digital Marketing",
        "hero_title_2": "without Code",
        "hero_subtitle": "Complete AI-powered SaaS platform to automate email marketing, social media, lead nurturing, and CRM. Native n8n integration.",
        "hero_cta_start": "Start Free - 14 days",
        "hero_cta_demo": "View Demo Dashboard",
        "hero_social_proof": "More than 100+ companies trust us",
        "hero_no_card": "No credit card required",
        "stats_campaigns": "Active Campaigns",
        "stats_emails": "Emails Sent/day",
        "stats_uptime": "Guaranteed Uptime",
        "stats_support": "Available Support",
        "cta_ready": "Ready to automate your marketing?",
        "cta_join": "Join more than 100 companies already growing with BioTraining",
        "cta_button": "Start Free - 14-day trial",
        "footer_rights": "© 2026 BioTraining Consultores",
        "footer_terms": "Terms",
        "footer_privacy": "Privacy",
        "footer_contact": "Contact",
        "lang_title": "Select Language",
        "lang_es": "Spanish",
        "lang_en": "English",
        "dashboard_welcome": "Welcome, User!",
        "dashboard_update": "Last update",
        "dashboard_new_campaign": "New Campaign",
        "metric_sent": "Emails Sent",
        "metric_open": "Open Rate",
        "metric_conv": "Conversions",
        "metric_roi": "ROI",
    }
}

class AppState:
    def __init__(self):
        self.lang = "es"

state = AppState()

def t(key):
    """Función de traducción"""
    return TRANSLATIONS[state.lang].get(key, key)

def main(page: ft.Page):
    page.title = "BioTraining SaaS - Multi-Language Demo"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.spacing = 0
    page.bgcolor = "#0A0A0A"
    
    page.theme = ft.Theme(
        color_scheme_seed=ft.Colors.CYAN,
        use_material3=True,
    )

    def change_language(lang_code):
        state.lang = lang_code
        page.dialog.open = False
        page.update()
        page.go(page.route) # Refrescar la vista actual

    def open_lang_dialog(e):
        page.dialog = ft.AlertDialog(
            title=ft.Text(t("lang_title")),
            content=ft.Column([
                ft.ListTile(
                    leading=ft.Image(src="https://flagcdn.com/w40/es.png", width=30),
                    title=ft.Text(t("lang_es")),
                    on_click=lambda _: change_language("es"),
                ),
                ft.ListTile(
                    leading=ft.Image(src="https://flagcdn.com/w40/us.png", width=30),
                    title=ft.Text(t("lang_en")),
                    on_click=lambda _: change_language("en"),
                ),
            ], tight=True),
            bgcolor="#1A1A1A",
        )
        page.dialog.open = True
        page.update()

    def route_change(route):
        page.views.clear()
        if page.route == "/":
            page.views.append(build_landing())
        elif page.route == "/login":
            page.views.append(build_login())
        elif page.route == "/register":
            page.views.append(build_register())
                elif page.route == "/dashboard":
            page.views.append(build_dashboard())
        elif page.route == "/campaigns":
            page.views.append(build_campaigns())
        page.update()

    page.on_route_change = route_change

    # --- NAVBAR CON SELECTOR DE IDIOMA ---
    def build_navbar():
        return ft.Container(
            content=ft.Row([
                ft.Row([
                    ft.Image(src="static/images/logo.png", width=40, height=40, fit=ft.ImageFit.CONTAIN),
                    ft.Text("BioTraining", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ], spacing=10),
                ft.Container(expand=True),
                ft.Row([
                    ft.TextButton(t("nav_home"), on_click=lambda _: page.go("/"), style=ft.ButtonStyle(color=ft.Colors.WHITE)),
                    ft.TextButton(t("nav_services"), style=ft.ButtonStyle(color=ft.Colors.WHITE)),
                    ft.TextButton(t("nav_pricing"), style=ft.ButtonStyle(color=ft.Colors.WHITE)),
                ], spacing=5),
                ft.Row([
                    # Botón de Idioma
                    ft.IconButton(
                        ft.Icons.LANGUAGE,
                        icon_color=ft.Colors.CYAN_400,
                        tooltip=t("lang_title"),
                        on_click=open_lang_dialog,
                    ),
                    ft.ElevatedButton(
                        t("nav_login"),
                        on_click=lambda _: page.go("/login"),
                        style=ft.ButtonStyle(bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.WHITE), color=ft.Colors.WHITE),
                    ),
                    ft.ElevatedButton(
                        t("nav_free_trial"),
                        icon=ft.Icons.ROCKET_LAUNCH,
                        on_click=lambda _: page.go("/register"),
                        style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE),
                    ),
                ], spacing=10),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=20,
            bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.WHITE),
            blur=10,
        )

    # --- LANDING PAGE ---
    def build_landing():
        return ft.View(
            "/",
            controls=[
                ft.Column([
                    build_navbar(),
                    # Hero
                    ft.Container(
                        content=ft.Column([
                            ft.Container(height=40),
                            ft.Container(
                                content=ft.Row([
                                    ft.Icon(ft.Icons.TRENDING_UP, size=16, color=ft.Colors.CYAN_400),
                                    ft.Text(t("hero_badge"), size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400),
                                ], spacing=8, alignment=ft.MainAxisAlignment.CENTER),
                                bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.CYAN),
                                border=ft.border.all(1, ft.Colors.CYAN_600),
                                border_radius=20,
                                padding=ft.padding.symmetric(horizontal=20, vertical=8),
                            ),
                            ft.Container(height=30),
                            ft.Text(t("hero_title_1"), size=56, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, text_align=ft.TextAlign.CENTER),
                            ft.Text(t("hero_title_2"), size=56, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400, text_align=ft.TextAlign.CENTER),
                            ft.Container(height=20),
                            ft.Container(
                                content=ft.Text(t("hero_subtitle"), size=20, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
                                width=800,
                            ),
                            ft.Container(height=40),
                            ft.Row([
                                ft.ElevatedButton(
                                    t("hero_cta_start"),
                                    icon=ft.Icons.ROCKET_LAUNCH,
                                    on_click=lambda _: page.go("/register"),
                                    style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE, padding=ft.padding.symmetric(horizontal=30, vertical=20)),
                                    height=65,
                                ),
                                ft.OutlinedButton(
                                    t("hero_cta_demo"),
                                    icon=ft.Icons.DASHBOARD,
                                    on_click=lambda _: page.go("/dashboard"),
                                    style=ft.ButtonStyle(color=ft.Colors.WHITE, side=ft.BorderSide(2, ft.Colors.WHITE), padding=ft.padding.symmetric(horizontal=30, vertical=20)),
                                    height=65,
                                ),
                            ], alignment=ft.MainAxisAlignment.CENTER, spacing=20),
                            ft.Container(height=20),
                            ft.Row([
                                ft.Icon(ft.Icons.CHECK_CIRCLE, size=20, color=ft.Colors.GREEN_400),
                                ft.Text(t("hero_social_proof"), size=14, color=ft.Colors.GREY_500),
                                ft.Text("•", color=ft.Colors.GREY_700),
                                ft.Text(t("hero_no_card"), size=14, color=ft.Colors.GREY_500),
                            ], alignment=ft.MainAxisAlignment.CENTER, spacing=8),
                            ft.Container(height=60),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=40,
                    ),
                    # Stats
                    ft.Container(
                        content=ft.Row([
                            build_stat("1,000+", t("stats_campaigns")),
                            build_stat("50K+", t("stats_emails")),
                            build_stat("99.9%", t("stats_uptime")),
                            build_stat("24/7", t("stats_support")),
                        ], alignment=ft.MainAxisAlignment.CENTER, spacing=40, wrap=True),
                        padding=60,
                        bgcolor=ft.Colors.with_opacity(0.03, ft.Colors.WHITE),
                    ),
                    # CTA
                    ft.Container(
                        content=ft.Column([
                            ft.Text(t("cta_ready"), size=40, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, text_align=ft.TextAlign.CENTER),
                            ft.Container(height=20),
                            ft.Text(t("cta_join"), size=18, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
                            ft.Container(height=40),
                            ft.ElevatedButton(
                                t("cta_button"),
                                icon=ft.Icons.ROCKET_LAUNCH,
                                style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE, padding=ft.padding.symmetric(horizontal=40, vertical=25)),
                                height=70,
                                on_click=lambda _: page.go("/register"),
                            ),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=80,
                        bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.CYAN),
                    ),
                    # Footer
                    ft.Container(
                        content=ft.Column([
                            ft.Divider(color=ft.Colors.with_opacity(0.1, ft.Colors.WHITE)),
                            ft.Container(height=20),
                            ft.Row([
                                ft.Text(t("footer_rights"), size=14, color=ft.Colors.GREY_600),
                                ft.Container(expand=True),
                                ft.TextButton(t("footer_terms"), style=ft.ButtonStyle(color=ft.Colors.GREY_500)),
                                ft.TextButton(t("footer_privacy"), style=ft.ButtonStyle(color=ft.Colors.GREY_500)),
                                ft.TextButton(t("footer_contact"), style=ft.ButtonStyle(color=ft.Colors.GREY_500)),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ]),
                        padding=40,
                    ),
                ], spacing=0, scroll=ft.ScrollMode.AUTO),
            ],
            bgcolor="#0A0A0A",
            padding=0,
        )

    def build_stat(number, label):
        return ft.Container(
            content=ft.Column([
                ft.Text(number, size=48, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400),
                ft.Text(label, size=16, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
            padding=30,
        )

    # --- DASHBOARD PAGE ---
    def build_dashboard():
        return ft.View(
            "/dashboard",
            controls=[
                ft.Row([
                    # Sidebar
                    ft.Container(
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
                            build_nav_item(ft.Icons.DASHBOARD, "Dashboard", True),
                            build_nav_item(ft.Icons.CAMPAIGN, "Campañas", False, "/campaigns"),
                            ft.Container(expand=True),
                            ft.IconButton(ft.Icons.LANGUAGE, icon_color=ft.Colors.CYAN_400, on_click=open_lang_dialog),
                            ft.IconButton(ft.Icons.LOGOUT, icon_color=ft.Colors.GREY_500, on_click=lambda _: page.go("/")),
                        ]),
                        width=250, bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.WHITE),
                    ),
                    # Main
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Column([
                                    ft.Text(t("dashboard_welcome"), size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                    ft.Text(f"{t('dashboard_update')}: {datetime.now().strftime('%d/%m/%Y %H:%M')}", size=14, color=ft.Colors.GREY_500),
                                ], spacing=5),
                                ft.Container(expand=True),
                                ft.ElevatedButton(t("dashboard_new_campaign"), ft.Icons.ADD, style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE)),
                            ]),
                            ft.Container(height=20),
                            ft.Row([
                                build_metric("12,458", t("metric_sent"), "+23%", ft.Icons.EMAIL, ft.Colors.BLUE_400),
                                build_metric("34.2%", t("metric_open"), "+5.3%", ft.Icons.OPEN_IN_NEW, ft.Colors.GREEN_400),
                                build_metric("847", t("metric_conv"), "+12%", ft.Icons.TRENDING_UP, ft.Colors.PURPLE_400),
                                build_metric("342%", t("metric_roi"), "+18%", ft.Icons.ATTACH_MONEY, ft.Colors.YELLOW_600),
                            ], spacing=20, wrap=True),
                        ]),
                        expand=True, padding=30,
                    ),
                ], expand=True),
            ],
            bgcolor="#0A0A0A", padding=0,
        )

    def build_nav_item(icon, label, active=False, route=None):
        return ft.Container(
            content=ft.Row([ft.Icon(icon, size=20, color=ft.Colors.CYAN_400 if active else ft.Colors.GREY_500), ft.Text(label, color=ft.Colors.WHITE if active else ft.Colors.GREY_500)], spacing=15),
            padding=15, bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.CYAN) if active else None, border_radius=10, on_click=lambda _: page.go(route) if route else None,
        )

    def build_metric(value, title, change, icon, color):
        return ft.Container(
            content=ft.Column([
                ft.Row([ft.Icon(icon, color=color), ft.Text(change, color=ft.Colors.GREEN_400, weight="bold")]),
                ft.Text(value, size=32, weight="bold"),
                ft.Text(title, color=ft.Colors.GREY_500),
            ]),
            bgcolor="#1A1A1A", padding=20, border_radius=15, width=250,
        )

    # Placeholder for login/register
    def build_login(): return ft.View("/login", controls=[ft.Text("Login Page - Demo Multi-lang"), ft.ElevatedButton("Back", on_click=lambda _: page.go("/"))])
    def build_register(): return ft.View("/register", controls=[ft.Text("Register Page - Demo Multi-lang"), ft.ElevatedButton("Back", on_click=lambda _: page.go("/"))])

    page.go("/")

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


if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8080)
