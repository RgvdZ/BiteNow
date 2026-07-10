from django.http.response import HttpResponse
from django.shortcuts import redirect, render

from vendor.forms import VendorForm
from .forms import UserForm
from .models import User, UserProfile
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





def registerVendor(request):
    if request.method == 'POST':
        # store the data and create the user
        form = UserForm(request.POST)
        v_form = VendorForm(request.POST, request.FILES)

        if form.is_valid() and v_form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password
            )

            user.role = User.VENDOR
            user.save()

            vendor = v_form.save(commit=False)
            vendor.user = user

            user_profile = UserProfile.objects.get(user=user)
            vendor.user_profile = user_profile

            vendor.save()
            messages.success(request, "Vendor account created successfully!")
            return redirect('registerRestaurant')

        else:
            print('invalid form')
            print(form.errors)

    else:
        form = UserForm()
        v_form = VendorForm()

    context = {
        'form': form,
        'v_form': v_form,
    }

    return render(request, 'accounts/registerVendor.html', context)
