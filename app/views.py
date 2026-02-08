
from .models import User , Employee , Department ,  query
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.cache import never_cache
import random




# ---------------- BASIC PAGES ----------------



def home(req):
    return render(req, 'home.html')



def signup(req):
    if req.method == "POST":
        n = req.POST.get('Name')
        e = req.POST.get('Email')
        p = req.POST.get('Password')

        user = User.objects.filter(Email=e)

        if user:
            req.session['x'] = "Email Already Exists"
            return redirect("signup")   # better go back to signup
        else:
            User.objects.create(Name=n, Email=e, Password=p)
            return redirect('login')

    x = req.session.get('x', '')
    return render(req, "signup.html", {'x': x})



# ---------------- LOGIN ----------------


@never_cache
def login(req):
    if req.method == 'POST':
        email = req.POST.get('email')
        password = req.POST.get('password')

        # ADMIN LOGIN
        if email == 'admin@gmail.com' and password == 'admin123':
            req.session['admin_e'] = email
            req.session['admin_n'] = 'Admin'
            req.session['admin_p'] = password
            return redirect('adminpanel')

        # EMPLOYEE LOGIN
        user = Employee.objects.filter(email=email).first()
        if user and user.contact == password:
            req.session['emp_id'] = user.id
            return redirect('emppanel')

        messages.error(req, 'Invalid email or password')

    # ALWAYS safe for GET
    return render(req, 'login.html')




# ---------------- ADMIN PANEL ----------------

def adminpanel(req):
    if 'admin_e' not in req.session:
        return redirect('login')

    data = {
        'email': req.session['admin_e'],
        'name': req.session['admin_n']
    }

    employees = Employee.objects.all()
    departments = Department.objects.all()

    return render(req, 'adminpanel.html', {
        'data': data,
        'admin_dashcard': True,
        'data1': employees,
        'depdata': departments
    })


# ---------------- LOGOUT ----------------

@never_cache
def logout(req):
    return redirect('logout1')
    
def logout1(req):
    if 'admin_e' in req.session:
        req.session.flush()
        return redirect('home')
    
    return redirect('login')


# ---------------- ADD DEPARTMENT ----------------

def add_department(req):
    if 'admin_e' not in req.session:
        return redirect('login')

    data = {
        'email': req.session['admin_e'],
        'name': req.session['admin_n']
    }

    if req.method == 'POST':
        name = req.POST.get('d_name')
        head = req.POST.get('d_head')

        if not Department.objects.filter(d_name=name).exists():
            Department.objects.create(d_name=name, d_head=head)
            messages.success(req, 'Department added successfully')
        else:
            messages.error(req, 'Department already exists')

    return render(req, 'adminpanel.html', {
        'data': data,
        'add_department': True
    })


# ---------------- ADD EMPLOYEE ----------------

def add_employee(req):
    if 'admin_e' not in req.session:
        return redirect('login')

    data = {
        'email': req.session['admin_e'],
        'name': req.session['admin_n']
    }

    departments = Department.objects.all()

    if req.method == 'POST':
        name = req.POST.get('name')
        email = req.POST.get('email')
        contact = req.POST.get('contact')
        dept_id = req.POST.get('dept')

        if Employee.objects.filter(email=email).exists():
            messages.error(req, 'Employee already exists')
        else:
            department = Department.objects.get(id=dept_id)

            Employee.objects.create(
                name=name,
                email=email,
                contact=contact,
                department=department
            )

            send_mail(
                "Employee Account Created",
                f"Email: {email}\nPassword: {contact}",
                "alaikasadana8817@gmail.com",
                [email],
                fail_silently=False
            )

            messages.success(req, 'Employee added successfully')

    return render(req, 'adminpanel.html', {
        'data': data,
        'add_employee': True,
        'departments': departments
    })


# ---------------- ALL EMPLOYEES ----------------

def all_employees(req):
    if 'admin_e' not in req.session:
        return redirect('login')

    data = {
        'email': req.session['admin_e'],
        'name': req.session['admin_n']
    }

    employees = Employee.objects.all()

    return render(req, 'adminpanel.html', {
        'data': data,
        'all_employee': True,
        'data1': employees
    })


# ---------------- ALL DEPARTMENTS ----------------

def all_departments(req):
    if 'admin_e' not in req.session:
        return redirect('login')

    data = {
        'email': req.session['admin_e'],
        'name': req.session['admin_n']
    }

    departments = Department.objects.all()

    return render(req, 'adminpanel.html', {
        'data': data,
        'all_department': True,
        'depdata': departments
    })

def remove_employee(request, id):
    if 'admin_e' not in request.session:
        return redirect('login')

    Employee.objects.filter(id=id).delete()
    return redirect('all_employee')


def remove_department(request, id):
    if 'admin_e' not in request.session:
        return redirect('login')

    Department.objects.filter(id=id).delete()
    return redirect('all_department')


# --------------------FORGET PASSWORD---------------------


def forget(req):
    return render(req,"forget.html")


def forgot_password(req):
    if req.method == 'POST':
        email = req.POST.get('email')
        ed=Employee.objects.filter(email=email)
        if ed:
          em=Employee.objects.get(email=email)
          if str(em.email)==str(email):
              otp_code=random.randint(111111,999999)
              req.session['email']=email
              req.session['otp']=otp_code
              send_mail(
                  subject="Forget password",
                  message=f'User Email OTP: {otp_code}',
                  from_email="alaikasadana8817@gmail.com",  
                  recipient_list=[email],
                  fail_silently=False,
               )
              req.session.set_expiry(60)   # 1 minute
              return redirect('otp')
        else:
          messages.error(req,"thse email is not valid in databases")
          return redirect('forget')

    return render(req, 'forget.html')


def otp(req):
     return render(req,'otp.html')



def newpassword(req):
    if req.method == 'POST':
        user_otp = req.POST.get('otp')
        store_otp = req.session.get('otp')

        if str(user_otp) == str(store_otp):
            email = req.session.get('email')
            return render(req, 'confirm.html',{'email':email})
        
        else:
            messages.error(req,"invalid otp")
            return render(req,'otp.html')
    email = req.session.get('email')
    return render(req,'confirm.html',{'email':email})

def confirm(req):
    return render(req,'confirm.html')

def newpass(req):
    if req.method=='POST':
        e = req.POST.get('email')
        p = req.POST.get('new_password')
        cp = req.POST.get('confirm_password')
        if p == cp:
            userdata = Employee.objects.get(email=e)
            userdata.mobile=p
            userdata.save()
            messages.info(req,'Password reset successfully')
            req.session.pop('otp')
            return redirect('login')
        else:
            messages.info(req,'Password and conform password not matched')
            return render(req,'confirm.html',{'email':e})
        

def resend_otp(req):
    otp_code=random.randint(111111,999999)
    req.session.pop('otp',None)
    req.session['otp']=otp_code
    email=req.session.get('email')
    send_mail(
        subject="Forget password",
        message=f'User Email OTP: {otp_code}',
        from_email="alaikasadana8817@gmail.com",  
        recipient_list=[email],
        fail_silently=False,
               )
    req.session.set_expiry(60)   # 1 minute
    return redirect('otp')



#query

def apply_query(req):
    if 'emp_id' in req.session:
        emp = Employee.objects.get(id=req.session['emp_id'])

        data = {
            'name': emp.name,
            'email': emp.email,
            'city': emp.city,
            'contact': emp.contact,
            'department': emp.department.d_name,
        }

        depd = Department.objects.all()

        return render(req, 'emppanel.html', {
            'apply_query': True,
            'data': data,
            'depd': depd
        })


def profile(req):
    if 'emp_id' in req.session:
        emp = Employee.objects.get(id=req.session['emp_id'])

        data = {
            'name': emp.name,
            'email': emp.email,
            'city': emp.city,
            'contact': emp.contact,
            'department': emp.department.d_name,
        }

        return render(req, 'emppanel.html', {
            'profile': True,
            'data': data
        })





def submit_query(req):
    if req.method=='POST':
        name=req.POST.get('name')
        email=req.POST.get('email')
        message=req.POST.get('message')
        dept=req.POST.get('dept')
        query.objects.create(Name=name,Email=email,Query=message,department=dept)
        messages.success(req,'query raised')
        if 'emp_id' in req.session:
            emp_id=req.session.get('emp_id')
            emp_data=Employee.objects.get(id=emp_id)
            data={
            'name':emp_data.name,
            'email':emp_data.email,
            'contact':emp_data.contact,
         }
        depd=Department.objects.all()  
        return render(req,'emppanel.html',{'data':data,'depd':depd,'apply_query':True})
    return render(req,'emppanel.html',{'data':data,'depd':depd,'apply_query':True})

def emppanel(req):
    if 'emp_id' in req.session:
        emp = Employee.objects.get(id=req.session['emp_id'])

        data = {
            'name': emp.name,
            'email': emp.email,
            'city': emp.city,
            'contact': emp.contact,
            'department': emp.department.d_name,
        }

        return render(req, 'emppanel.html', {'data': data})

    return redirect('login')




@never_cache
def show_query(req):
    if 'emp_id' in req.session:
        emp_id = req.session.get('emp_id')
        emp_data = Employee.objects.get(id=emp_id)

        data = {
            'name': emp_data.name,
            'email': emp_data.email,
            'city': emp_data.city,
            'contact': emp_data.contact,
            'department': emp_data.department,
        }

        empe = emp_data.email
        qdata = query.objects.filter(Email=empe)

        return render(
            req,
            'emppanel.html',
            {'data': data, 'show_query': True, 'qdata': qdata}
        )
    else:
        return redirect('login')


@never_cache
def a_reply(req, pk):
    if 'admin_e' in req.session and 'admin_p' in req.session:
        a_data = {
            'email': req.session['admin_e'],
            'password': req.session['admin_p'],
            'name': req.session['admin_n']
        }

        qdata = query.objects.get(id=pk)
        return render(
            req,
            'adminpanel.html',
            {'data': a_data, 'qdata': qdata, 'a_reply': True}
        )
    else:
        return redirect('login')


@never_cache
def reply_query(req, pk):
    if 'admin_e' in req.session and 'admin_p' in req.session:
        if req.method == 'POST':
            admin_reply = req.POST.get('admin_reply')

            old_data = query.objects.get(id=pk)
            if admin_reply:
                old_data.admin_rep = admin_reply
                old_data.status = 'done'
                old_data.save()

            messages.success(req, "Reply successfully")
            return redirect('all_quries')
    else:
        return redirect('login')


@never_cache
def pending_query(req):
    if 'emp_id' in req.session:
        emp_id = req.session.get('emp_id')
        emp_data = Employee.objects.get(id=emp_id)

        data = {
            'name': emp_data.name,
            'email': emp_data.email,
            'city': emp_data.city,
            'contact': emp_data.contact,
            'department': emp_data.department,
        }

        empe = emp_data.email
        qdata = query.objects.filter(Email=empe, status="pending")

        return render(
            req,
            'emppanel.html',
            {'data': data, 'pending_query': True, 'qdata': qdata}
        )
    else:
        return redirect('login')


@never_cache
def done_query(req):
    if 'emp_id' in req.session:
        emp_id = req.session.get('emp_id')
        emp_data = Employee.objects.get(id=emp_id)

        data = {
            'name': emp_data.name,
            'email': emp_data.email,
            'city': emp_data.city,
            'contact': emp_data.contact,
            'department': emp_data.department,
        }

        empe = emp_data.email
        qdata = query.objects.filter(Email=empe, status="done")

        return render(
            req,
            'emppanel.html',
            {'data': data, 'done_query': True, 'qdata': qdata}
        )
    else:
        return redirect('login')


@never_cache
def Edit(req, pk):
    if 'emp_id' in req.session:
        emp_id = req.session.get('emp_id')
        emp_data = Employee.objects.get(id=emp_id)

        data = {
            'name': emp_data.name,
            'email': emp_data.email,
            'city': emp_data.city,
            'contact': emp_data.contact,
            'department': emp_data.department,
        }

        q = query.objects.get(id=pk)
        return render(req, "emppanel.html", {'data': data, 'Edit': q})
    else:
        return redirect('login')


@never_cache
def Edit_query(req, pk):
    if 'emp_id' in req.session:
        if req.method == 'POST':
            message = req.POST.get('message')

            empq = query.objects.get(id=pk)
            empq.Query = message
            empq.save()

            messages.success(req, "Edit successfully")
            return redirect('pending_query')
    else:
        return redirect('login')


@never_cache
def Del(req, pk):
    if 'emp_id' in req.session:
        qd = query.objects.get(id=pk)
        qd.delete()
        return redirect('pending_query')
    else:
        return redirect('login')


# SEARCH (ADMIN)
@never_cache
def search(req):
    if 'admin_e' in req.session and 'admin_p' in req.session:
        a_data = {
            'email': req.session['admin_e'],
            'password': req.session['admin_p'],
            'name': req.session['admin_n']
        }

        if req.method == 'POST':
            search = req.POST.get('searchh')
            deptdata = Department.objects.filter(d_head__icontains=search)
        else:
            deptdata = Department.objects.all()

        return render(
            req,
            'admindpanel.html',
            {'data': a_data, 'all_department': True, 'deptdata': deptdata}
        )
    else:
        return redirect('login')


@never_cache
def all_quries(req):
    if 'admin_e' in req.session and 'admin_p' in req.session:
          a_data = {
            'email': req.session['admin_e'],
            'password': req.session['admin_p'],
            'fname': req.session['admin_n']
        }
          qdata=query.objects.all()
          return render(req,'adminpanel.html', {'data': a_data,'qdata':qdata,"all_quries":True})
    else:
        return redirect("login")

# def payroll(req):
#     if 'admin_e' in req.session and 'admin_p' in req.session:
#           a_data = {
#             'email': req.session['admin_e'],
#             'password': req.session['admin_p'],
#             'name': req.session['admin_n']
#         }
#           return render(req,'admindpanel.html', {'data': a_data,"payroll":True})
#     else:
#         msg={'msg':'login first'}
#         return render(req,"login.html",{'msg':msg})