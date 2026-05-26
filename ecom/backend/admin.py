from django.contrib import admin
from backend.models import ProductMainCategory,Product,ProductSubCategory,EmailOTP,Customer,Order,OnlinePaymentRequest,OrderPayment
# Register your models here.

admin.site.register(ProductMainCategory)

admin.site.register(ProductSubCategory)

admin.site.register(Product)

admin.site.register(EmailOTP)

admin.site.register(Customer)

admin.site.register(Order)
admin.site.register(OrderPayment)
admin.site.register(OnlinePaymentRequest)