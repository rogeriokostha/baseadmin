from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status, generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from accounts.forms.profile_form import CompleteProfileForm
from .serializers import (
    CustomTokenObtainPairSerializer,
    UserRegisterSerializer,
    ChangePasswordSerializer,
    PasswordResetRequestSerializer,
    PasswordResetConfirmSerializer,
    ProfileSerializer,
    UserProfileSerializer,
)

from drf_spectacular.utils import extend_schema, OpenApiExample


# ============================================================
# 🔐 LOGIN JWT
# ============================================================
class CustomTokenObtainPairView(TokenObtainPairView):
    """Login via e-mail + senha"""

    serializer_class = CustomTokenObtainPairSerializer


# ============================================================
# 👤 REGISTRO DE USUÁRIO
# ============================================================
class RegisterView(generics.CreateAPIView):
    """Cria um novo usuário no sistema"""

    serializer_class = UserRegisterSerializer
    permission_classes = []  # pública


# ============================================================
# 🔑 ALTERAÇÃO DE SENHA
# ============================================================
class ChangePasswordView(generics.UpdateAPIView):
    """Permite ao usuário autenticado alterar sua senha"""

    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

    def update(self, request, *args, **kwargs):
        serializer = self.get_serializer(
            data=request.data, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"detail": "Senha alterada com sucesso."}, status=status.HTTP_200_OK
        )


# ============================================================
# 🔄 RECUPERAÇÃO DE SENHA
# ============================================================
class PasswordResetRequestView(generics.GenericAPIView):
    """Envia e-mail de redefinição de senha"""

    serializer_class = PasswordResetRequestSerializer
    permission_classes = []

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        return Response(result, status=status.HTTP_200_OK)


class PasswordResetConfirmView(generics.GenericAPIView):
    """Confirma redefinição de senha"""

    serializer_class = PasswordResetConfirmSerializer
    permission_classes = []

    def post(self, request, uid, token):
        data = request.data.copy()
        data["uid"] = uid
        data["token"] = token
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        return Response(result, status=status.HTTP_200_OK)


# ============================================================
# 🌐 PAINEL ADMIN - FORMULÁRIO DJANGO
# ============================================================
@login_required
def completar_perfil(request):
    """Formulário Django para completar perfil"""
    profile = request.user.profile

    if request.method == "POST":
        form = CompleteProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil atualizado com sucesso! 🎉")
            return redirect("/")
        else:
            messages.error(request, "Por favor, corrija os erros abaixo.")
    else:
        form = CompleteProfileForm(instance=profile)

    return render(request, "accounts/completar_perfil.html", {"form": form})


# ============================================================
# 🚀 API - PERFIL DO USUÁRIO AUTENTICADO
# ============================================================
@extend_schema(
    summary="Obter e atualizar o perfil do usuário autenticado",
    description=(
        "Permite que o usuário autenticado visualize e atualize seus dados pessoais "
        "(CPF, telefone, data de nascimento, foto e endereço). "
        "O campo `address_payload` pode conter um CEP válido **ou** cidade/UF para preencher o endereço automaticamente."
    ),
    examples=[
        # Exemplo 1 — Atualização completa via CEP
        OpenApiExample(
            name="Atualização via CEP",
            value={
                "cpf": "12345678900",
                "phone_number": "(11) 91234-5678",
                "birth_date": "1990-05-10",
                "photo_url": "https://meusite.com/imagens/avatar.jpg",
                "address_payload": {
                    "zipcode": "01001-000",
                    "number": "100",
                    "complement": "Sala 12",
                },
            },
            request_only=True,
        ),
        # Exemplo 2 — Atualização via cidade e estado
        OpenApiExample(
            name="Atualização via cidade + UF",
            value={
                "cpf": "22233344455",
                "phone_number": "(21) 99876-5432",
                "birth_date": "1985-03-20",
                "photo_url": "https://meusite.com/imagens/foto2.png",
                "address_payload": {
                    "street": "Rua das Palmeiras",
                    "number": "200",
                    "district": "Centro",
                    "city_name": "Rio de Janeiro",
                    "state_uf": "RJ",
                },
            },
            request_only=True,
        ),
        # Exemplo 3 — Payload mínimo
        OpenApiExample(
            name="Payload mínimo (apenas telefone e CPF)",
            value={
                "cpf": "98765432100",
                "phone_number": "(31) 92345-1111",
            },
            request_only=True,
        ),
    ],
)
class ProfileView(generics.RetrieveUpdateAPIView):
    """
    GET:   Retorna o perfil do usuário autenticado
    PATCH: Atualiza campos informados do perfil
    """

    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        # Profile 1:1 com User; signal garante criação automática
        return self.request.user.profile
