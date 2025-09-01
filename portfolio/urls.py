from django.urls import path
from .views import (
    ProjectListView, ProjectDetailView,
    contact_view, ProjectCreateView,
    ProjectUpdateView, ProjectDeleteView,
)

urlpatterns = [
    path('', ProjectListView.as_view(), name='home'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),
    path('projects/new/', ProjectCreateView.as_view(), name='project-create'),
    path('projects/<int:pk>/edit/', ProjectUpdateView.as_view(), name='project-update'),
    path('projects/<int:pk>/delete/', ProjectDeleteView.as_view(), name='project-delete'),
    path('contact/', contact_view, name='contact'),
]
