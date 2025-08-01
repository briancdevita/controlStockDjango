
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Product
from .forms import ProductForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin




class ProductDelete(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'stock/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')
    context_object_name = 'product'







class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'stock/product_form.html'
    success_url = reverse_lazy('product_list')


    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)



class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'stock/product_form.html'
    context_object_name = 'product'
    success_url = reverse_lazy('product_list')



class ProductListView(ListView):
    model : Product
    template_name = 'stock/product_list.html'
    context_object_name = 'products'


    def get_queryset(self):
        return Product.objects.filter(stock__gt=0)
    






