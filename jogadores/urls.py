from django.urls import include, path
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register(r'jogadores', views.JogadoresViewSet, basename='jogadores')
router.register(r'times', views.TimesViewSet, basename='times')
router.register(r'partidas', views.PartidasViewSet, basename='partidas')
router.register(r'gols', views.GolsViewSet, basename='gols')

urlpatterns = [
    path('jogadores/resumo/', views.resumo_jogadores, name='jogadores-resumo'),
    path('jogadores/<int:pk>/cartao_amarelo/', views.JogadoresViewSet.as_view({'post': 'cartao_amarelo'}), name='jogadores-cartao-amarelo'),
    path('', include(router.urls)),
]
