from django.shortcuts import render

from register.models import User
from test_app.models import Userscore


def testdemo(request):
    if request.method == 'GET':
        return render(request,'test_demo.html')
    else:
        score = int(request.POST.get('total'))
        username = request.session.get('username', '未知用户')
        # 从session获取性别和年龄信息
        gender = request.session.get('gender', '未知')
        age = request.session.get('age', 0)
        Userscore.objects.create(name=username, gender=gender, age=age, score=score)
        return render(request,'end.html',{'score':score, 'username': username})