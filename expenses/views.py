from django.shortcuts import render,redirect
from django.views import View
from .models import Expenses
import numpy as np


class ExpesesListView(View):
    template_name = 'expenses/home.html'

    def get(self,request):
        expenses = Expenses.objects.all().order_by('-date')
        amounts = np.array([e.amount for e in expenses])

        states = {}
        if amounts.size > 0:
            states = {
                'total':round(np.sum(amounts),2),
                'mean':round(np.mean(amounts),2),
                'max':round(np.max(amounts),2),
                'min':round(np.min(amounts),2),

            }

        return render(request,self.template_name,{'expenses':expenses,
                                                      'states':states})
        

    def post(self,request):
        title = request.POST.get('title')
        amount = request.POST.get('amount')
        category = request.POST.get('category')
        date = request.POST.get('date')

        if title and amount and date:
            Expenses.objects.create(
                title = title,
                amount = float(amount),
                category = category,
                date = date,
            )

            return redirect('home')


# Create your views here.
