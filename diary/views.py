from . models import DiaryEntry
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from . serializers import DiaryEntrySerializer


#get all diary entries

@api_view(['GET'])
def view_diary(request):

    read_diary = DiaryEntry.objects.all()

    serializer = DiaryEntrySerializer(read_diary, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
        )

#create diary entry

@api_view(['POST'])
def create_diary(request):

    serializer = DiaryEntrySerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#get a specific record

@api_view(['GET'])
def get_diary(request, diary_id):

    try:
        diary = DiaryEntry.objects.get(id=diary_id)

    except DiaryEntry.DoesNotExist:
        return Response(
            {"detail": "Diary entry not found"},
            status=status.HTTP_404_NOT_FOUND
            )
            
    serializer = DiaryEntrySerializer(diary)

    return Response(serializer.data, status=status.HTTP_200_OK)
    
#partially updating an existing record


@api_view(['PATCH'])
def update_diary(request, diary_id):

    try:
        diary = DiaryEntry.objects.get(id=diary_id)

    except DiaryEntry.DoesNotExist:
        return Response(
            {"detail": "Diary entry not found"},
            status=status.HTTP_404_NOT_FOUND
        )
        
    serializer = DiaryEntrySerializer(
        diary,
        data=request.data,
        partial=True)

    if serializer.is_valid():

        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#deleting a record

@api_view(['DELETE'])
def delete_diary(request, diary_id):

    try:
        diary = DiaryEntry.objects.get(id=diary_id)

    except DiaryEntry.DoesNotExist:
        return Response(
            {"detail": "Diary entry not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    diary.delete()

    return Response(
        {"message": "Diary entry deleted successfully"},
        status=status.HTTP_200_OK
        )