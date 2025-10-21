from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta
from django.db.models import Count
from configurations.models import SiteConfiguration

User = get_user_model()


def users_chart_data(request):
    """Retorna o total de usuários criados por mês (últimos 6 meses)."""
    now = timezone.now()
    data = []
    labels = []

    for i in range(5, -1, -1):  # últimos 6 meses
        month = now - timedelta(days=i * 30)
        start = month.replace(day=1)
        end = (start + timedelta(days=32)).replace(day=1)
        count = User.objects.filter(date_joined__gte=start, date_joined__lt=end).count()
        labels.append(start.strftime("%b"))
        data.append(count)

    return JsonResponse({"labels": labels, "data": data})


def users_by_city_chart(request):
    """Retorna as 5 cidades com mais usuários cadastrados (via Profile → Address → City)."""
    users = (
        User.objects.filter(profile__address__city__isnull=False)
        .values("profile__address__city__name")
        .annotate(total=Count("id"))
        .order_by("-total")[:5]
    )

    labels = [u["profile__address__city__name"] for u in users]
    data = [u["total"] for u in users]

    return JsonResponse({"labels": labels, "data": data})


def dashboard_metrics(request):
    """Retorna métricas rápidas para o dashboard (JSON)."""
    total_users = User.objects.count()
    cities_with_users = (
        User.objects.filter(profile__address__city__isnull=False)
        .values("profile__address__city")
        .distinct()
        .count()
    )
    total_configs = SiteConfiguration.objects.count()
    now = timezone.localtime().strftime("%d/%m/%Y %H:%M")

    return JsonResponse(
        {
            "users": total_users,
            "cities": cities_with_users,
            "configs": total_configs,
            "updated": now,
        }
    )
