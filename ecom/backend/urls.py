from django.urls import path

from . import views, views_payment

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.ecom_dashboard, name='dashboard'),

    path('product-main-category-list/', views.product_main_category_list_view, name='product_main_category_list'),
    path('add-product-main-category/',views.add_product_main_category_view, name='add_product_main_category'),
    path('product-main-category/<int:pk>/',views.product_main_category_details_view, name='product_main_category_details'),
    path('product-list/', views.product_list_view, name='product_list'),
    path('product-create/',views.add_product_view, name='add_new_product'),
    path('products/',views.product_web_list_view,name='product_web_list'),
    path('products/<slug:product_slug>/',views.product_details_view,name='products_details'),

    path('register/',views.register_view,name='register'),
    path('request-otp/',views.request_otp_view,name='request_otp'),
    path('verify-otp/',views.verify_otp_view,name='verify_otp'),
    path('login/',views.login_view,name='user_login'),
    path('logout/',views.logout_view,name='user_logout'),

    path('cart/',views.cart_view,name='cart'),
    path('add-or-update-cart/',views.add_or_update_cart_view,name='add_or_update_cart'),
    path('checkout/',views.checkout,name='checkout'),

    path('payment/success/<str:str_data>/', views_payment.payment_complete, name='payment_complete'),
    # path('payment/cancel/<str:str_data>/', views_payment.payment_cancel, name='payment_cancel'),
    # path('payment/failed/<str:str_data>/', views_payment.payment_failed, name='payment_failed'),
    # path('payment/check/<str:str_data>/', views_payment.payment_check, name="payment_check"),
]
