# create_excel_tables/widgets.py
from django import forms
from django.templatetags.static import static
from django.utils.safestring import mark_safe


class HandsontableWidget(forms.Widget):
    template_name = "admin/handsontable_widget.html"

    def render(self, name, value, attrs=None, renderer=None):
        value = value or "[]"
        return mark_safe(
            f"""
            <div class="handsontable-container" data-field="{name}">
                <div id="hot-{name}" class="hot-table"></div>
                <input type="hidden" name="{name}" id="id_{name}" value="{value}">
            </div>
        """
        )
