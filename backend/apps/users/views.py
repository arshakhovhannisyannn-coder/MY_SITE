from rest_framework import status, generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
import secrets
import logging

from .models import UserProfile, ServiceProviderProfile, PasswordResetToken, EmailVerificationToken
from .serializers import (
    UserSerializer, UserRegistrationSerializer, UserLoginSerializer,
    PasswordResetRequestSerializer, PasswordResetConfirmSerializer,
    ChangePasswordSerializer, UserProfileUpdateSerializer,
    ServiceProviderProfileUpdateSerializer
)

User = get_user_model()
logger = logging.getLogger(__name__)


class UserRegistrationView(APIView):
    """
    User registration endpoint
    POST /api/auth/register/
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        logger.info(f"Registration attempt - Data received: {request.data.get('email', 'N/A')}")

        try:
            serializer = UserRegistrationSerializer(data=request.data)
            if serializer.is_valid():
                logger.info(f"Serializer validation passed for: {request.data.get('email', 'N/A')}")

                user = serializer.save()
                logger.info(f"User created successfully: {user.email} (ID: {user.id}, Type: {user.user_type})")

                # Create email verification token
                try:
                    token = secrets.token_urlsafe(32)
                    EmailVerificationToken.objects.create(
                        user=user,
                        token=token,
                        expires_at=timezone.now() + timedelta(days=1)
                    )
                    logger.info(f"Email verification token created for user: {user.email}")
                except Exception as e:
                    logger.error(f"Failed to create verification token for {user.email}: {str(e)}", exc_info=True)
                    # Continue even if token creation fails

                # TODO: Send verification email
                # send_verification_email(user.email, token)

                # Generate JWT tokens
                try:
                    refresh = RefreshToken.for_user(user)
                    logger.info(f"JWT tokens generated for user: {user.email}")

                    return Response({
                        'user': UserSerializer(user).data,
                        'tokens': {
                            'refresh': str(refresh),
                            'access': str(refresh.access_token),
                        }
                    }, status=status.HTTP_201_CREATED)
                except Exception as e:
                    logger.error(f"Failed to generate JWT tokens for {user.email}: {str(e)}", exc_info=True)
                    return Response({
                        'error': 'User created but token generation failed',
                        'detail': str(e)
                    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            else:
                logger.warning(f"Registration validation failed: {serializer.errors}")
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            logger.error(f"Unexpected error during registration: {str(e)}", exc_info=True)
            return Response({
                'error': 'Registration failed',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class UserLoginView(APIView):
    """
    User login endpoint
    POST /api/auth/login/
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        logger.info(f"Login attempt for email: {request.data.get('email', 'N/A')}")

        try:
            serializer = UserLoginSerializer(data=request.data, context={'request': request})
            if serializer.is_valid():
                user = serializer.validated_data['user']
                logger.info(f"Login successful for user: {user.email} (ID: {user.id})")

                # Generate JWT tokens
                try:
                    refresh = RefreshToken.for_user(user)

                    return Response({
                        'user': UserSerializer(user).data,
                        'tokens': {
                            'refresh': str(refresh),
                            'access': str(refresh.access_token),
                        }
                    })
                except Exception as e:
                    logger.error(f"Failed to generate tokens for {user.email}: {str(e)}", exc_info=True)
                    return Response({
                        'error': 'Login successful but token generation failed',
                        'detail': str(e)
                    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            else:
                logger.warning(f"Login validation failed for {request.data.get('email', 'N/A')}: {serializer.errors}")
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            logger.error(f"Unexpected error during login: {str(e)}", exc_info=True)
            return Response({
                'error': 'Login failed',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class UserLogoutView(APIView):
    """
    User logout endpoint
    POST /api/auth/logout/
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get('refresh_token')
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'message': 'Successfully logged out.'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetRequestView(APIView):
    """
    Request password reset
    POST /api/auth/password-reset/
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']

            try:
                user = User.objects.get(email=email)

                # Create password reset token
                token = secrets.token_urlsafe(32)
                PasswordResetToken.objects.create(
                    user=user,
                    token=token,
                    expires_at=timezone.now() + timedelta(hours=24)
                )

                # TODO: Send password reset email
                # send_password_reset_email(user.email, token)

                return Response({
                    'message': 'Password reset instructions sent to email.'
                }, status=status.HTTP_200_OK)

            except User.DoesNotExist:
                # Don't reveal if email exists
                return Response({
                    'message': 'Password reset instructions sent to email.'
                }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetConfirmView(APIView):
    """
    Confirm password reset with token
    POST /api/auth/password-reset/confirm/
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        if serializer.is_valid():
            token = serializer.validated_data['token']
            password = serializer.validated_data['password']

            try:
                reset_token = PasswordResetToken.objects.get(
                    token=token,
                    is_used=False,
                    expires_at__gt=timezone.now()
                )

                user = reset_token.user
                user.set_password(password)
                user.save()

                reset_token.is_used = True
                reset_token.save()

                return Response({
                    'message': 'Password has been reset successfully.'
                }, status=status.HTTP_200_OK)

            except PasswordResetToken.DoesNotExist:
                return Response({
                    'error': 'Invalid or expired token.'
                }, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    """
    Change password for authenticated user
    POST /api/auth/change-password/
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user

            if not user.check_password(serializer.validated_data['old_password']):
                return Response({
                    'error': 'Old password is incorrect.'
                }, status=status.HTTP_400_BAD_REQUEST)

            user.set_password(serializer.validated_data['new_password'])
            user.save()

            return Response({
                'message': 'Password changed successfully.'
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    Get and update user profile
    GET/PUT /api/users/profile/
    """
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UserProfileUpdateSerializer

    def get_object(self):
        return self.request.user.profile


class ServiceProviderProfileView(generics.RetrieveUpdateAPIView):
    """
    Get and update service provider profile
    GET/PUT /api/users/provider-profile/
    """
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ServiceProviderProfileUpdateSerializer

    def get_object(self):
        user = self.request.user
        if user.user_type != 'provider':
            return Response({
                'error': 'Only service providers can access this endpoint.'
            }, status=status.HTTP_403_FORBIDDEN)

        if not hasattr(user, 'provider_profile'):
            # Create provider profile if it doesn't exist
            ServiceProviderProfile.objects.create(
                user=user,
                business_name=f"{user.get_full_name()}'s Business",
                business_description="",
                city="",
                country=""
            )

        return user.provider_profile


class CurrentUserView(APIView):
    """
    Get current authenticated user
    GET /api/auth/me/
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
