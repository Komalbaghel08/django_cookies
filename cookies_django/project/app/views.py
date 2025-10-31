from django.shortcuts import render, HttpResponse

def landing_page(request):
    return render(request, "landing_page.html")


def register(request):
    if request.method == 'POST':
        n = request.POST.get('name')
        e = request.POST.get('email')
        c = request.POST.get('contact')
        p = request.POST.get('password')

        response = render(request, 'login.html')
        response.set_cookie('name', n)   
        response.set_cookie('email', e)   
        response.set_cookie('contact', c)   
        response.set_cookie('password', p)

        return response
    return render(request, 'register.html')   


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        if email == request.COOKIES.get('email'):
            if password == request.COOKIES.get('password'):
                n = request.COOKIES.get('name')
                e = request.COOKIES.get('email')
                c = request.COOKIES.get('contact')
                data = {'n': n, 'e': e, 'c': c}
                return render(request, 'home.html', {"data": data})  
            else:
                msg = "Password not match"
                return render(request, "login.html", {"msg": msg})
        else:
            msg = "Email not register"
            return render(request, 'login.html', {"msg": msg})

    return render(request, "login.html")


def logout(request):
    response = render(request, "login.html")
    response.delete_cookie("name")
    response.delete_cookie("email")
    response.delete_cookie("contact")
    response.delete_cookie("password")
    return response
