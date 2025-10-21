from rest_framework import serializers
from .models import User, Profile
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework.validators import UniqueValidator
from django.contrib.auth.hashers import check_password
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.core.mail import send_mail
from locations.models import Address, City, State
import requests
from django.db import transaction


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer para exibir dados do usuário autenticado"""

    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "date_joined"]
        read_only_fields = ["id", "email", "date_joined"]


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Permite login via e-mail em vez de username"""

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["email"] = user.email
        token["name"] = user.first_name or ""
        return token

    def validate(self, attrs):
        username_field = self.username_field
        attrs[username_field] = attrs.get("email", attrs.get(username_field))
        return super().validate(attrs)


User = get_user_model()


class UserRegisterSerializer(serializers.ModelSerializer):
    """Serializer para registrar novos usuários"""

    email = serializers.EmailField(
        required=True, validators=[UniqueValidator(queryset=User.objects.all())]
    )
    password = serializers.CharField(
        write_only=True, required=True, validators=[validate_password]
    )
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ["email", "first_name", "last_name", "password", "password2"]

    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password": "As senhas não coincidem."})
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        user = User.objects.create_user(**validated_data)
        return user


class ChangePasswordSerializer(serializers.Serializer):
    """Serializer para alteração de senha do usuário autenticado"""

    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    new_password2 = serializers.CharField(required=True)

    def validate(self, attrs):
        user = self.context["request"].user
        old_password = attrs.get("old_password")

        if not check_password(old_password, user.password):
            raise serializers.ValidationError(
                {"old_password": "Senha atual incorreta."}
            )

        if attrs["new_password"] != attrs["new_password2"]:
            raise serializers.ValidationError(
                {"new_password": "As senhas não coincidem."}
            )

        return attrs

    def save(self, **kwargs):
        user = self.context["request"].user
        user.set_password(self.validated_data["new_password"])
        user.save()
        return user


class PasswordResetRequestSerializer(serializers.Serializer):
    """Solicita redefinição de senha por e-mail"""

    email = serializers.EmailField()

    def validate_email(self, value):
        User = get_user_model()
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Nenhum usuário encontrado com este e-mail."
            )
        return value

    def save(self):
        User = get_user_model()
        user = User.objects.get(email=self.validated_data["email"])
        token = PasswordResetTokenGenerator().make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))

        reset_link = (
            f"http://127.0.0.1:8000/api/accounts/reset-password-confirm/{uid}/{token}/"
        )

        send_mail(
            subject="Redefinição de senha",
            message=f"Use o link abaixo para redefinir sua senha:\n{reset_link}",
            from_email=None,
            recipient_list=[user.email],
        )
        return {"detail": "E-mail de redefinição enviado."}


class PasswordResetConfirmSerializer(serializers.Serializer):
    """Confirma redefinição de senha"""

    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField()
    new_password2 = serializers.CharField()

    def validate(self, attrs):
        if attrs["new_password"] != attrs["new_password2"]:
            raise serializers.ValidationError({"password": "As senhas não coincidem."})
        return attrs

    def save(self):
        User = get_user_model()

        try:
            uid = force_str(urlsafe_base64_decode(self.validated_data["uid"]))
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            raise serializers.ValidationError("Link inválido ou expirado.")

        token = self.validated_data["token"]
        if not PasswordResetTokenGenerator().check_token(user, token):
            raise serializers.ValidationError("Token inválido ou expirado.")

        user.set_password(self.validated_data["new_password"])
        user.save()
        return {"detail": "Senha redefinida com sucesso."}


class AddressPayloadSerializer(serializers.Serializer):
    zipcode = serializers.CharField(required=False, allow_blank=True)
    street = serializers.CharField(required=False, allow_blank=True)
    number = serializers.CharField(required=False, allow_blank=True)
    complement = serializers.CharField(required=False, allow_blank=True)
    district = serializers.CharField(required=False, allow_blank=True)
    city_name = serializers.CharField(required=False, allow_blank=True)
    state_uf = serializers.CharField(required=False, allow_blank=True)
    city_id = serializers.IntegerField(required=False)


class ProfileSerializer(serializers.ModelSerializer):
    """
    Serializer completo do Perfil do Usuário,
    com suporte a address_payload para criar/atualizar endereço.
    """

    address = serializers.PrimaryKeyRelatedField(read_only=True)
    address_payload = serializers.DictField(required=False, write_only=True)

    class Meta:
        model = Profile
        fields = [
            "id",
            "cpf",
            "phone_number",
            "birth_date",
            "photo_url",
            "address",
            "address_payload",
        ]
        read_only_fields = ["id"]

    # ------------------------------
    # MÉTODOS AUXILIARES
    # ------------------------------

    def _fetch_viacep(self, cep: str) -> dict:
        """Consulta ViaCEP e retorna componentes padronizados."""
        r = requests.get(f"https://viacep.com.br/ws/{cep}/json/")
        if r.status_code != 200 or "erro" in r.json():
            raise serializers.ValidationError({"address_payload": ["CEP inválido."]})
        data = r.json()
        return {
            "zipcode": data.get("cep", "").replace("-", ""),
            "street": data.get("logradouro", ""),
            "district": data.get("bairro", ""),
            "city_name": data.get("localidade", ""),
            "state_uf": data.get("uf", ""),
        }

    def _resolve_state(self, uf):
        """Resolve o estado pela sigla."""
        return State.objects.filter(uf__iexact=uf).first()

    def _resolve_city(self, city_name, state):
        """Resolve a cidade pelo nome + estado."""
        return City.objects.filter(name__iexact=city_name, state=state).first()

    def _build_or_update_address(self, profile_instance, payload: dict):
        """Cria ou atualiza o Address do perfil com geocodificação."""
        if not payload:
            return profile_instance.address

        zipcode = payload.get("zipcode", "").strip()
        street = payload.get("street", "").strip()
        number = payload.get("number", "").strip()
        complement = payload.get("complement", "").strip()
        district = payload.get("district", "").strip()
        city_name = payload.get("city_name", "").strip()
        state_uf = payload.get("state_uf", "").strip()

        state = self._resolve_state(state_uf) if state_uf else None
        city = self._resolve_city(city_name, state) if (city_name and state) else None

        if not city:
            raise serializers.ValidationError(
                {
                    "address_payload": [
                        "Endereço inválido: cidade não informada ou não encontrada. "
                        "Envie 'city_name' e 'state_uf' ou um CEP válido."
                    ]
                }
            )

        addr = profile_instance.address or Address()
        addr.street = street
        addr.number = number
        addr.complement = complement
        addr.district = district
        addr.zipcode = zipcode
        addr.city = city

        # Geocodifica o endereço (OpenStreetMap)
        if not addr.latitude or not addr.longitude:
            try:
                query_parts = [
                    f"{street or ''} {number or ''}",
                    district,
                    city_name,
                    state_uf,
                    "Brazil",
                ]
                query = ", ".join([p for p in query_parts if p.strip()])
                r = requests.get(
                    "https://nominatim.openstreetmap.org/search",
                    params={"q": query, "format": "json", "limit": 1},
                    headers={"User-Agent": "digitalizador/1.0"},
                )
                if r.status_code == 200 and r.json():
                    data = r.json()[0]
                    addr.latitude = float(data["lat"])
                    addr.longitude = float(data["lon"])
            except Exception as e:
                print(f"[WARN] Falha ao geocodificar endereço: {e}")

        addr.save()
        return addr

    @transaction.atomic
    def update(self, instance, validated_data):
        address_payload = validated_data.pop("address_payload", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if address_payload:
            instance.address = self._build_or_update_address(instance, address_payload)

        instance.save()
        return instance
