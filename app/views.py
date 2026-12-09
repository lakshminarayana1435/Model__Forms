from django.shortcuts import render

# Create your views here.
from app.forms import *
from app.models import *
from django.http import HttpResponse

def insert_topic(request):
    ETFO=TopicForm()
    d={'ETFO':ETFO}

    if request.method=='POST':
        TFDO=TopicForm(request.POST)
        if TFDO.is_valid():
            tn=TFDO.cleaned_data['topicname']
            TO=Topic.objects.get_or_create(topic_name=tn)[0]
            TO.save()
            return HttpResponse('Topic is Created')



    return render(request,'insert_topic.html',d)




def insert_webpage(request):
    EWFO=WebpageForm()
    d={'EWFO':EWFO}
    if request.method=='POST':
        WFDO=WebpageForm(request.POST)
        if WFDO.is_valid():
            TO=WFDO.cleaned_data['topicname']
            name=WFDO.cleaned_data['name']
            url=WFDO.cleaned_data['url']
            email=WFDO.cleaned_data['email']
            WO=Webpage.objects.get_or_create(topic_name=TO,name=name,url=url,email=email)
        if TO[1]:
                   return HttpResponse('Webpage is Created')
        else:
            return HttpResponse('present')
    

    return render(request,'insert_webpage.html',d)




def insert_topic_by_MF(request):
    TMFEO=TopicMF()  #topic model form empty object
    d={'TMFEO':TMFEO}
    if request.method=='POST':
        TMFDO=TopicMF(request.POST)
        if TMFDO.is_valid():  #topic model form data object
            TMFDO.save()
            return HttpResponse('Created')
        else:
            return HttpResponse("already present")


    return render(request,'insert_tpoic_by_MF.html',d)





def insert_webpage_by_MF(request):
    WMFEO=WebpageMF()
    d={'WMFEO':WMFEO}
    if request.method=='POST':
        WMFDO=WebpageMF(request.POST)
        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse("created")
        else:
            return HttpResponse("Already there")
    return render(request,'insert_webpage_by_MF.html',d)

     
     