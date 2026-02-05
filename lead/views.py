
from django.shortcuts import render
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from lead.serializers import UserSerializer,LeadSerializer
from rest_framework import authentication,permissions,serializers
from lead.models import Lead
from django.contrib.auth.models import User
class SignUpView(CreateAPIView):

    serializer_class=UserSerializer

class LeadCreateListView(CreateAPIView,ListAPIView):

    serializer_class = LeadSerializer

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


    def get_queryset(self):
        return Lead.objects.filter(owner=self.request.user)
    
class LeadRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = LeadSerializer

    def get_object(self):
        
        event_obj = Lead.objects.get(lead_id=self.kwargs.get("pk"))


        if event_obj.owner != self.request.user:
            raise serializers.ValidationError("You do not have permission to access this event.")

        return event_obj
    
from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Count
class LeadSummaryView(APIView):

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self,request,*args,**kwargs):

        current_date = timezone.now()

        current_month = current_date.month

        current_year = current_date.year

        qs = Lead.objects.filter(owner=request.user,created_date__month=current_month,created_date__year = current_year)

        sourcewise_leads = qs.values('source').annotate(total=Count('source'))

        # print(sourcewise_leads)

        statuswise_leads = qs.values('status').annotate(total=Count('status'))
        print(statuswise_leads)

        return Response({"message":"ok"})