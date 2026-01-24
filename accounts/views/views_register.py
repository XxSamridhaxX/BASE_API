from config.globalimports import *
from config.globalparams import *
from ..serializers import UserSerializer

class RegisterAPIView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    def post(self, request):
        try:
            serializer = UserSerializer(data = request.data)   
            serializer.is_valid(raise_exception=True)   
            serializer.save()
            success_message = {
                RESULT:SUCCESS_MESSAGE,
                RESULT_DESCRIPTION_TITLE : SUCCESS_DESCRIPTION_MESSAGE
                }
            return Response(success_message,status = status.HTTP_200_OK)

        except ValidationError as e:
            error_message = {
                RESULT: ERROR_MESSAGE,
                RESULT_DESCRIPTION_TITLE: ERROR_DESCRIPTION_MESSAGE,
                ERROR_DESCRIPTION_MESSAGE: e.detail
            }
            return Response(error_message, status=status.HTTP_400_BAD_REQUEST)
            

     
