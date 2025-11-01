from django.shortcuts import render
from .models import Todo
from .serializer import TodoSerializer
from rest_framework.views import APIView
from rest_framework.response import Response


class TodoAPIView(APIView):

    def get(self, request):

        todos = Todo.objects.all()
        serializer = TodoSerializer(todos, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = TodoSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)


class TodosAPIView(APIView):

    def get(self, request, *args, **kwargs):

        pk = self.kwargs.get('pk')

        try:
            todo = Todo.objects.get(pk=pk)

        except Exception as e:

            return Response({'error':str(e)})

        serializer = TodoSerializer(todo) 

        return Response(serializer.data)


    def put(self, request, *args, **kwargs):

        pk = self.kwargs.get('pk')

        try:
            todo = Todo.objects.get(pk=pk)

        except Exception as e:
            return Response({'error':str(e)})

        serializer = TodoSerializer(todo, data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)


    def delete(self, request, *args, **kwargs):

        pk = self.kwargs.get('pk')

        try:
            todo = Todo.objects.get(pk=pk)

        except Exception as e:
            return Response({'error':str(e)})

        todo.delete()

        return Response({'message':'Todo deleted successfully'})


class TodoPendingAPIView(APIView):

    def get(self, request):

        todos = Todo.objects.filter(status=False)
        serializer = TodoSerializer(todos, many=True)

        return Response(serializer.data)


class TodoDoneAPIView(APIView):

    def get(self, request):

        todos = Todo.objects.filter(status=True)
        serializer = TodoSerializer(todos, many=True)

        return Response(serializer.data)
