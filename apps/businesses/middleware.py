from apps.businesses.models import BusinessUser


class BusinessMiddleware:
    """
    Attaches request.business based on logged-in user.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        request.business = None

        if request.user.is_authenticated:
            business_user = (
                BusinessUser.objects
                .filter(user=request.user, is_active=True)
                .select_related("business")
                .first()
            )

            if business_user:
                request.business = business_user.business

        response = self.get_response(request)
        return response