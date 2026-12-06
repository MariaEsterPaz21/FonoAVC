from rest_framework.routers import DefaultRouter
from .views import AvaliacaoViewSet, EvolucaoViewSet

router = DefaultRouter()

router.register(
    'avaliacoes',
    AvaliacaoViewSet,
    basename='avaliacao'
)
router.register(
    'evolucoes',
    EvolucaoViewSet,
    basename='evolucao'
)

urlpatterns = router.urls