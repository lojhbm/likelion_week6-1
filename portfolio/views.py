from django.shortcuts import render

def portfolio_list(request):
    return render(request, "portfolio/portfolio-overview.html")

def portfolio_detail(request, id):
    return render(request, "portfolio/portfolio-item.html")