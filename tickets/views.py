from django.shortcuts import render
from django.http.response import JsonResponse
from .models import Guest, Move ,Reservation, Post
from rest_framework.decorators import api_view
from .serializers import GuestSerializer, MoveSerializer, ReservationSerializer, PostSerializer
from rest_framework import status, filters
from rest_framework.response import Response
from rest_framework.views import APIView
from django.http import Http404
from rest_framework import generics, mixins, viewsets


from rest_framework.authentication import BasicAuthentication, TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAuthorOrReadOnly

# Without Rest No Module
def no_rest_no_model(request):
    guests = [
        {
            'id':1,
            'name': 'Mohammed',
            'phone': 123456,
        },
        {
            'id':2,
            'name': 'Anas',
            'phone': 246789,
        },
    ]
    return JsonResponse(guests , safe=False)

# Without Rest With Module
def no_rest_from_model(request):
    data = Guest.objects.all()
    response = {
        'data' : list(data.values('name', 'phone'))
    }
    return JsonResponse(response)

# 3 with rest

# 3.1 GET - POST
# List == GET
# Create == POST
@api_view(['GET','POST'])
def FBV_List(request):
    if request.method == 'GET':
        guest = Guest.objects.all()
        serializer = GuestSerializer(guest, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = GuestSerializer(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status.HTTP_201_CREATED)
        return Response(serializer.data, status.HTTP_400_BAD_REQUEST)

# 3.2 GET - PUT - DELETE
# pk query == GET 
# Update == PUT
# Delete destroy == DELETE
@api_view(['GET', 'PUT', 'DELETE'])
def FBV_PK(request, pk):
    try:
        guest = Guest.objects.get(pk=pk)
    except Guest.DoesNotExists:
        raise Http404

    if request.method == 'GET':
        serializer = GuestSerializer(guest)
        return Response(serializer.data)
    #GET
    elif request.method == 'PUT':
        serializer = GuestSerializer(guest, data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status.HTTP_202_ACCEPTED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    # PUT
    elif request.method == 'PUT':
        serializer = GuestSerializer(guest, data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)

    # DELETE
    elif request.method == 'DELETE':
        guest.delete()
        return Response(status= status.HTTP_204_NO_CONTENT)


# 4
# 4.1 GET - POST CBV
# List == GET
# Create == POST

class CBV_List(APIView):
    def get(self, request):
        guests = Guest.objects.all()
        serializer = GuestSerializer(guests, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = GuestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.data,
            status=status.HTTP_400_BAD_REQUEST,
        )


class CBV_PK(APIView):
    # GET
    def get(self, request, pk):
        guests = Guest.objects.get(pk=pk)
        serializer = GuestSerializer(guests)
        return Response(serializer.data)
    #PUT
    def put(self, request, pk):
        guests = self.objects.get(pk)
        serializer = GuestSerializer(guests, data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.data,
            status=status.HTTP_400_BAD_REQUEST,
        )
    
    def delete(self, request, pk):
        guest = self.get_object(pk)
        guest.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class mixins_list(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer

    def get(self, request):
        return self.list(request)
    def post(self, request):
        return self.create(request)

#5.2 mixins get put delete 
class mixins_pk(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer
    def get(self, request, pk):
        return self.retrieve(request)
    def put(self, request, pk):
        return self.update(request)
    def delete(self, request, pk):
        return self.destroy(request)


class generac_list(generics.ListCreateAPIView):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer
    # authantecation_class = [TokenAuthentication]
    permission_classes = [IsAuthenticated]


class generac_pk(generics.RetrieveUpdateDestroyAPIView):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer


class viewsets_guest(viewsets.ModelViewSet):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer 

class viewsets_movie(viewsets.ModelViewSet):
    queryset = Move.objects.all()
    serializer_class = MoveSerializer

class viewsets_reservation(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

@api_view(['GET'])
def find_move(request):
    move = Move.objects.filter(
        hall = request.query_params.get('hall'),
        move = request.query_params.get('move'),
    )
    serializer = MoveSerializer(move, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_reservation(request):

    move = Move.objects.get(
        hall = request.data['hall'],
        move = request.data['move'],
    )
    move.save()

    geuste = Guest()
    geuste.name = request.data['name']
    geuste.phone = request.data['phone']
    geuste.save()

    reservation = Reservation()
    reservation.hall = request.data['hall']
    reservation.move = request.data['move']
    reservation.save()

    return Response(status=status.HTTP_201_CREATED)

class Post_pk(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthorOrReadOnly]
    queryset = Post.objects.all()
    serializer_class = PostSerializer
