from rest_framework import permissions

class IsServiceProvider(permissions.BasePermission):
    """
    Թույլտվություն միայն Ծառայություն Մատուցողների համար:
    Հեռացվել է service_category-ի պարտադիր լինելու պահանջը, 
    որպեսզի նոր գրանցված provider-ները կարողանան ծառայություն ստեղծել:
    """
    message = "Only Service Providers can perform this action. Please register as a Service Provider."

    def has_permission(self, request, view):
        # Թույլ տալ GET, HEAD կամ OPTIONS հարցումները բոլորին
        if request.method in permissions.SAFE_METHODS:
            return True

        # Ստուգել՝ արդյոք օգտատերը մուտք է գործել
        if not request.user or not request.user.is_authenticated:
            return False

        # Ստուգել օգտատիրոջ տեսակը
        if request.user.user_type != 'provider':
            return False

        # Ստուգել՝ արդյոք պրոֆիլը գոյություն ունի
        if not hasattr(request.user, 'provider_profile'):
            return False

        return True


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Թույլտվություն, որը թույլ է տալիս միայն սեփականատիրոջը խմբագրել կամ ջնջել ծառայությունը:
    """
    message = "You can only modify your own services."

    def has_object_permission(self, request, view, obj):
        # SAFE_METHODS (GET, HEAD, OPTIONS) թույլատրվում են բոլորին
        if request.method in permissions.SAFE_METHODS:
            return True

        # Ստուգել՝ արդյոք ծառայության տերը հենց այս օգտատերն է
        return obj.provider == request.user


class IsServiceProviderOrReadOnly(permissions.BasePermission):
    """
    Համակցված թույլտվություն. Դիտել կարող են բոլորը, 
    բայց ստեղծել/փոփոխել՝ միայն provider-ները:
    """
    message = "Only Service Providers can create services."

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True

        if not request.user or not request.user.is_authenticated:
            return False

        if request.user.user_type != 'provider':
            return False

        if not hasattr(request.user, 'provider_profile'):
            return False

        return True

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return obj.provider == request.user