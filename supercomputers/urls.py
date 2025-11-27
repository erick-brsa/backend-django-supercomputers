from rest_framework.routers import DefaultRouter

from .views import SupercomputerViewSet

router = DefaultRouter()
router.register(r'supercomputers', SupercomputerViewSet, basename='supercomputer')

urlpatterns = router.urls

