from django.http import HttpResponse,HttpResponseRedirect 
from django.shortcuts import render, redirect


def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def markup_page(request):
    return render(request,"markup.html")

def js_page(request):
    return render(request,"js.html")

def css_page(request):
    return render(request,"css.html")

def react_page(request):
    return render(request,"react.html")

def form_page(request):
    result = 0
    try:

        val1 = int(request.GET.get('num1'))
        val2 = int(request.GET.get('num2'))
        result= val1+val2
    except:
        pass
    return render(request,"form.html",{'result':result})

def post_form(request):
    message=0
    data={}
    try:
        if request.method == "POST":
           value1 = int(request.POST.get('num11'))
           value2 = int(request.POST.get('num22'))
           message = value1+value2

           data={
               'value1':value1,
               'value2':value2,
               'message':message
           }
           return HttpResponseRedirect('/js/')

    except:
        pass
        
    return render(request,"post_form.html", data)





















# def homePage(request):
#     data={
#         'title':'Home New',
#         'Address':'Noida Delhi Anas is living ',
#         'clist':['php','java','Django'],
#         'numbers':[],
#         'student_details':[
#             {'name':'khalid','phone':6399996522},
#             {'name':'mohd','phone':658565552}
#         ]
#     }
#     return render(request,"index.html",data)

# def aboutUS(request):
#     return HttpResponse("Hellow Anas Khan ")

# def course(request):
#     return HttpResponse("This course for you Anas bro you are my best friend")

# def courseDetails(request,courseid):
#     return HttpResponse(courseid)
