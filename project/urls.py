from django.contrib import admin
from django.urls import path,include
from tickets import views
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register('guests', views.viewsets_guest)
router.register('move', views.viewsets_movie)
router.register('reservations', views.viewsets_reservation)
urlpatterns = [
    path("admin/", admin.site.urls),
    path("django/no_rest_no_model", views.no_rest_no_model),
    path("django/no_rest_from_model", views.no_rest_from_model),
    path("rest/FBV", views.FBV_List),
    path("rest/FBV/<int:pk>", views.FBV_PK),
    path("rest/CBV", views.CBV_List.as_view()),
    path("rest/CBV/<int:pk>", views.CBV_PK.as_view()),
    #5.1 GET POST from rest framework class based view mixins
    path('rest/mixins/', views.mixins_list.as_view()),
    #5.2 GET PUT DELETE from rest framework class based view mixins
    path('rest/mixins/<int:pk>', views.mixins_pk.as_view()),

    path('rest/generac_list', views.generac_list.as_view()),
    path('rest/generac_pk/<int:pk>', views.generac_pk.as_view()),

    path('rest/viewset', include(router.urls)),

    path('rest/find_move', views.find_move),
    path('rest/create_reservation', views.create_reservation),

    path('api-token-auth', obtain_auth_token),
    path('post/generics/<int:pk>', views.Post_pk.as_view()),
]
