from django.urls import path
from.import views
urlpatterns= [
  path('',views.index,name='index'),
  path('register/',views.register,name='register'),
  path('login/',views.login,name='login'),
  path('about/',views.about,name='about'),
  path('logout/',views.logout,name='logout'),
  path('book/',views.book,name='book'),
  path('book_table/',views.book_table,name='book_table'),
  path('cart/', views.view_cart, name='view_cart'),

  path('add_to_cart/<int:item_id>',views.add_to_cart,name='add_to_cart'),
  path('remove_from_cart/<int:item_id>',views.remove_from_cart,name='remove_from_cart'),

  path('add_cart/<int:item_id>',views.add_cart,name='add_cart'),
 
  path('payment/',views.payments, name='payment'),
  path('debit/', views.debit, name='debit'),
  path('credit_card/',views.credit_card,name='credit_card'),
  path('upi/',views.upi,name='upi')
  ]