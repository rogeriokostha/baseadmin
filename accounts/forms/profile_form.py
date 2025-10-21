from django import forms
from locations.models import Address, City
from accounts.models import Profile


class CompleteProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["cpf", "phone_number", "birth_date", "address"]
        labels = {
            "cpf": "CPF",
            "phone_number": "Telefone",
            "birth_date": "Data de nascimento",
            "address": "Endereço",
        }
        widgets = {
            "birth_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "cpf": forms.TextInput(attrs={"class": "form-control"}),
            "phone_number": forms.TextInput(attrs={"class": "form-control"}),
            "address": forms.Select(attrs={"class": "form-select"}),
        }

    # Validação opcional do CPF
    def clean_cpf(self):
        cpf = self.cleaned_data.get("cpf", "").replace(".", "").replace("-", "")
        if cpf and (not cpf.isdigit() or len(cpf) != 11):
            raise forms.ValidationError("CPF inválido. Digite apenas números.")
        return cpf
