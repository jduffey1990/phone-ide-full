from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.views import View


class ProfileView(View, LoginRequiredMixin):
    def get(self, request):
        return JsonResponse({"email": request.user.email})
