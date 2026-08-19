from django.shortcuts import render
from django.http import HttpResponse
from myapp.models import *
from django.forms.models import model_to_dict


def test(request):
  # datas=student.objects.all() #取得所有學生資料
  # # print(type(datas))
  # for data in datas:
  #   # print(type(d)) # data為student物件
  #   print(model_to_dict(data)) #將資料轉換成字典格式
    
    #########
    # datas=student.objects.values('cID','cName','cEmail') #取得所有學生資料
    # print(datas) # QuerySet物件
    # for data in datas:
    #   print(data) # data為字典格式
      
    ########
    # datas=student.objects.values('cSex').distinct() 
    # print(datas) # QuerySet物件
    # for data in datas:
    #   print(data) # data為字典格式
    ####################
    # data=student.objects.get(cID=3) #取得單筆資料
    # print(model_to_dict(data)) # data為student物件
    ##########
    # datas=student.objects.filter(cSex='M')
    # print(datas) # QuerySet物件  
    # for data in datas:  #集合需要 for in取出
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
      
    ############
    # __gte #greater than or equal to 大於等於
    # __gt  #greater than 大於
    # __lte #less than or equal to 小於等於
    # __lt  #less than 小於
    # , ==> and
    # __gt ==> >
    # exclude !=
    # datas=student.objects.filter(cID__gt=5,cSex='M') 
    # print(datas) # QuerySet物件
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    
    
    ########################################
    # from django.db.models import Q
    # #datas=student.objects.filter(Q(cID__gt=5)&Q(cSex='M')) #取得府和條件資料
    # datas=student.objects.filter(Q(cID=1)|Q(cID__gte=9))
    # print(datas) # QuerySet物件 
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    
    ####################################
    # datas=student.objects.filter(cID__range=[4,6]) #取得指定ID資料
    # # data=student.objects.filter(cID__gte=4,cID__lte=6) #取得指定ID資料
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    
    ####################################
    # datas=student.objects.filter(cID__in=[1,3,5,9]) #取得指定ID資料
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    # #############################
    # datas=student.objects.filter(cPhone__startswith='0918') #取得指定ID資料
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    #######################################   
    # datas=student.objects.filter(cAddr__contains='建國') #取得指定ID資料
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    
    ######### student 資料表所有同學的資料依生日遞減排序 
    # datas=student.objects.all().order_by('-cBirthday')
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    # #################
    # datas=student.objects.all().order_by('cSex','-cBirthday')
    # for data in datas:
    #   print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出
    # #####################################
    datas=Student.objects.all()[0:2] #取前2筆資料 索引0-1 索引2不顯示
    datas=Student.objects.all()[4:6] #取第5-6筆資料
    for data in datas:
      print(model_to_dict(data)) # 取出後為物件 需要轉換資料印出 
    
    
    
    
    
    
    return HttpResponse("Hello Django")



