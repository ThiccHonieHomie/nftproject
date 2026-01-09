from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signin/', views.signin, name='signin'),
    path('about/', views.about, name='about'),
    path('signup/', views.signup, name='signup'),
    path('contact/', views.contact, name='contact'),
    path('404/', views.error404, name='404'),
    path('activity/', views.activity, name='activity'),
    path('affiliate/', views.affiliate, name='affiliate'),
    path('author-details/', views.author_details, name='author-details'),
    path('authors/', views.authors, name='authors'),
    path('blog-details/', views.blog_details, name='blog-details'),
    path('blog/', views.blog, name='blog'),
    path('explores/', views.explores, name='explores'),
    path('faqs/', views.faqs, name='faqs'),
    path('item-details/', views.item_details, name='item-details'),
    path('live/', views.live, name='live'),
    path('privacy/', views.privacy, name='privacy'),
    path('terms-conditions/', views.terms_conditions, name='terms-conditions'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('wallet/', views.wallet, name='wallet'),
    path('glogin/', views.glogin, name='glogin'),
    path('instalogin/', views.instalogin, name='instalogin'),
    path('gitlogin/', views.gitlogin, name='gitlogin'),
    path('scode/', views.scode, name='scode')
]

