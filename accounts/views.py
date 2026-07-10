from django.http.response import HttpResponse
from django.shortcuts import redirect, render
from .forms import UserForm
from .models import User
from django.contrib import messages

# Create your views here.
def registerUser(request):

    if request.method == 'POST':
        print(request.POST)

        form = UserForm(request.POST)                 # this saves the info in User.

        if form.is_valid():
            password = form.cleaned_data['password']    # cleaned_data is a dict-like mapping
            user = form.save(commit=False)
            user.set_password(password)
            user.role = User.CUSTOMER
            user.save()
            messages.success(request, "Your account has being registered successfully")

            return redirect('registerUser')
        else:
            print(form.errors)

    else:
        form = UserForm()

    context = {
        'form': form,
    }

    return render(request, 'accounts/registerUser.html', context)


# from views you need to call the form.

#           form = UserForm()

#           creates a UserForm object in Python.

#           But the HTML cannot directly access Python variables.

#           So you pass it using the context dictionary:

#           context = {
#                  'form': form
# }

#           This means: In the HTML, create a variable named form whose value is the Python object form.

#           Then in HTML you can write: {{ form.first_name }} {{ form.email }} because Django received the form object.
