from django import forms
from .models import Delivery


class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = "__all__"
        labels = {
            "car": "السيارة",
            "delivered_to": "اسم المستلم",
            "status": "الحالة",
            "exception_reason": "سبب التسليم الاستثنائي",
        }
        widgets = {
            "car": forms.Select(attrs={"class": "input"}),
            "delivered_to": forms.TextInput(attrs={"class": "input", "placeholder": "اكتب اسم المستلم"}),
            "status": forms.Select(attrs={"class": "input"}),
            "exception_reason": forms.Textarea(attrs={"class": "input", "rows": 4, "placeholder": "يظهر فقط عند التسليم الاستثنائي"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if "delivered_to" in self.fields:
            self.fields["delivered_to"].required = True

        if "status" in self.fields:
            mapped = []
            for value, label in self.fields["status"].choices:
                if value == "pending":
                    mapped.append((value, "🟡 بانتظار التسليم"))
                elif value == "delivered":
                    mapped.append((value, "🟢 تم التسليم"))
                elif value == "exception":
                    mapped.append((value, "🟣 تسليم استثنائي"))
                else:
                    mapped.append((value, label))
            self.fields["status"].choices = mapped

    def clean(self):
        cleaned = super().clean()
        status = cleaned.get("status")
        delivered_to = cleaned.get("delivered_to")
        reason = cleaned.get("exception_reason")

        if not delivered_to:
            self.add_error("delivered_to", "اسم المستلم مطلوب")

        if status == "exception" and not reason:
            self.add_error("exception_reason", "سبب التسليم الاستثنائي مطلوب")

        return cleaned
