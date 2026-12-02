import re

from django import forms
from django.core.exceptions import ValidationError



class DecimalDigitsField(forms.DecimalField):
    """DecimalField que no admite exponentes ni letras en entradas COP/medidas."""

    def to_python(self, value):
        if value in self.empty_values:
            return None
        raw = str(value).strip()
        if not re.fullmatch(r"(?:\d+(?:[.,]\d*)?|[.,]\d+)", raw):
            raise ValidationError(
                "Introduce solo cifras y un separador decimal; no uses letras.",
                code="invalid",
            )
        return super().to_python(raw.replace(",", "."))


def validar_imagen(archivo):
    if archivo.size > 8 * 1024 * 1024:
        raise ValidationError("Cada imagen puede pesar como máximo 8 MB.")
    limpio = forms.ImageField().clean(archivo)
    if limpio.image.format not in {"JPEG", "PNG", "WEBP"}:
        raise ValidationError("Selecciona una imagen JPG, PNG o WEBP.")
    limpio.seek(0)
    return limpio


def validar_video_banner(archivo):
    """Valida formatos de video que pueden reproducirse directamente en navegadores."""
    if archivo.size > 50 * 1024 * 1024:
        raise ValidationError("El video del banner puede pesar como máximo 50 MB.")

    extension = archivo.name.rsplit(".", 1)[-1].lower() if "." in archivo.name else ""
    if extension not in {"mp4", "webm"}:
        raise ValidationError("Selecciona un video MP4 o WEBM.")

    encabezado = archivo.read(12)
    archivo.seek(0)
    es_mp4 = extension == "mp4" and len(encabezado) >= 8 and encabezado[4:8] == b"ftyp"
    es_webm = extension == "webm" and encabezado.startswith(bytes((0x1A, 0x45, 0xDF, 0xA3)))
    if not (es_mp4 or es_webm):
        raise ValidationError("El archivo no parece ser un video MP4 o WEBM válido.")
    return archivo

class OcupacionForm(forms.Form):
    adultos = forms.IntegerField(min_value=1)
    ninos = forms.IntegerField(min_value=0)


class ImporteForm(forms.Form):
    monto = DecimalDigitsField(max_digits=12, decimal_places=2, min_value=0)
