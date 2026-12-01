from django.urls import include, path
from rest_framework import routers
from . import views


router = routers.DefaultRouter()
router.register(r'jogadores', views.JogadoresViewSet, basename='jogadores')

urlpatterns = [
    path('jogadores/resumo/', views.resumo_jogadores, name='jogadores-resumo'),
    path('jogadores/<int:pk>/cartoes_amarelos/', views.JogadoresViewSet.as_view({'post': 'cartoes_amarelos'}), name='jogadores-cartoes-amarelos'),
    path('', include(router.urls)),
]
