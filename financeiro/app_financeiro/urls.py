from django.urls import path

from . import views

urlpatterns = [
    path('listar-transacoes/', views.listarTransacoes, name='listar_transacoes'),
    path('adicionar-transacao/', views.criarTransacao, name='adicionar_transacao'),
    path('editar-transacao/<int:id>/', views.editarTransacao, name='editar_transacao'),
    path('deletar-transacao/<int:id>/', views.deletarTransacao, name='deletar_transacao'),
]