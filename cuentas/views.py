from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render


def fragmento_id(request):
    """Solo los primeros 6 caracteres del ID de sesión (para las capturas)."""
    return (request.session.session_key or "")[:6] + "..."


class Login(LoginView):
    template_name = "cuentas/login.html"

    def get(self, request, *args, **kwargs):
        # Sesión anónima: se crea al abrir el login, antes de autenticarse.
        if not request.session.session_key:
            request.session.create()
        request.session["anonima"] = True
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["sesion"] = fragmento_id(self.request)
        return context


@login_required
def perfil(request):
    return render(request, "cuentas/perfil.html", {"sesion": fragmento_id(request)})
