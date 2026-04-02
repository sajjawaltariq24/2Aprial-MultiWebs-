from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Tenant,User,Lead,Deal
from .serializers import UserSerializer, LeadSerializer, DealSerializer

def get_tenant(request):
    return Tenant.objects.get(slug=request.headers.get('X-Tenant'))

class Register(APIView):
    def post(self, request):
        t = Tenant.objects.create(name=request.data['name'], slug=request.data['slug'])
        User.objects.create(username=request.data['username'], tenant=t)
        return Response({'msg': 'created'})

class Leads(APIView):
    def get(self, request):
        t = get_tenant(request)
        data = LeadSerializer(Lead.objects.filter(tenant=t), many=True).data
        return Response(data)

    def post(self, request):
        t = get_tenant(request)
        s = LeadSerializer(data=request.data)
        if s.is_valid():
            s.save(tenant=t)
            return Response(s.data)

class Assign(APIView):
    def post(self, request, pk):
        lead = Lead.objects.get(id=pk)
        lead.assigned_to_id = request.data['user_id']
        lead.save()
        return Response({'msg': 'assigned'})

class Deals(APIView):
    def get(self, request):
        t = get_tenant(request)
        data = DealSerializer(Deal.objects.filter(tenant=t), many=True).data
        return Response(data)

    def post(self, request):
        t = get_tenant(request)
        s = DealSerializer(data=request.data)
        if s.is_valid():
            s.save(tenant=t)
            return Response(s.data)

class Advance(APIView):
    def post(self, request, pk):
        deal = Deal.objects.get(id=pk)

        if deal.stage == 'proposal':
            deal.stage = 'negotiation'
        elif deal.stage == 'negotiation':
            deal.stage = 'closed_won'

        deal.save()
        return Response({'stage': deal.stage})