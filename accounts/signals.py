
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, UserProfile


@receiver(post_save, sender=User)                                    # this decorator always runs the function after action is fired.
def post_save_creatuserprofile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    else:
        try:
            profile = UserProfile.objects.get(user=instance)
            profile.save()
        except:
            UserProfile.objects.create(user=instance)    # if the user is deleted and then mades any changes in the profile, it should create it again
            print("profile didnt exist, so I created one")
