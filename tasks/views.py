from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from rest_framework.viewsets import ModelViewSet
from .models import Task
from .pagination import TaskPagination
from .serializers import TaskSerializer


class TaskViewSet(ModelViewSet):
    # lets define the serializer and pagination class
    # then define the queryset on which the db operates
    querysert = Task.objects.all()
    serializer_class = TaskSerializer
    pagination_class = TaskPagination
    filterset_fields = ['completed']
    search_fields = ['title', 'description']
    ordering_fields = ["updated_at"]

    def get_queryset(self):
        return self.querysert


    # lets get the task list by status (for which we have to define the action method)
    @action(detail=False, methods=['get'])
    def get_task_list_by_status(self, request):
        task_status = request.query_params.get('status')
        if not task_status:
            return Response(
                {'error': 'status is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if task_status not in ['pending', 'completed']:
            return Response(
                {'error': 'status must be either pending or completed'},
                status=status.HTTP_400_BAD_REQUEST
            )

        task = Task.objects.filter(completed = task_status == 'completed')
        page = self.paginate_queryset(task)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(task, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


    # # retrive data by user_id -- comment out when we have user model and user id in db
    # @action(detail=False, methods=['get'])
    # def get_task_list_by_user(self, request):
    #     user_id = request.query_params.get('user_id')

    #     if not user_id:
    #         return Response(
    #             {
    #             "error": "user id required"
    #             },
    #             status=status.HTTP_400_BAD_REQUEST
    #         )

    #     task = Task.objects.filter(user_id = user_id)
    #     page = self.paginate_queryset(task)

    #     if page is not None:
    #         serializer = self.get_serializer(page, many=True)
    #         return self.get_paginated_response(serializer.data)

    #     serializer = self.get_serializer(task)
    #     return Response(serializer.data, status=status.HTTP_200_OK)