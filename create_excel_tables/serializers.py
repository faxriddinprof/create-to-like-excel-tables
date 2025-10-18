# create_excel_tables/serializers.py
from rest_framework import serializers

from .models import Spreadsheet


class SpreadsheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Spreadsheet
        fields = "__all__"

    def validate_data(self, value):
        # agar list of dicts bo'lsa uni list of lists ga aylantirish
        if isinstance(value, list) and len(value) > 0 and isinstance(value[0], dict):
            keys = list(value[0].keys())
            rows = [[row.get(k, "") for k in keys] for row in value]
            # saqlashdan oldin serializerga qaytariladigan qiymat rowlar bo'lsin
            return rows
        # boshqa holatlarda oddiy tekshiruv
        if not isinstance(value, list):
            raise serializers.ValidationError("data must be a list")
        if value and not isinstance(value[0], list):
            raise serializers.ValidationError("data must be list of lists")
        return value
