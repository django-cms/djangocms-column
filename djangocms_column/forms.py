from django import forms
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from .models import WIDTH_CHOICES, MultiColumns


class MultiColumnForm(forms.ModelForm):
    NUM_COLUMNS = (
        (0, "0"),
        (1, "1"),
        (2, "2"),
        (3, "3"),
        (4, "4"),
        (5, "5"),
        (6, "6"),
        (7, "7"),
        (8, "8"),
        (9, "9"),
        (10, "10"),
    )

    create = forms.ChoiceField(
        choices=NUM_COLUMNS,
        label=_("Create Columns"),
        help_text=_("Create this number of columns")
    )
    create_width = forms.ChoiceField(
        choices=WIDTH_CHOICES,
        label=_("Column width"),
        help_text=_(
            "Width of created columns. You can still change the width of the "
            "column afterwards."
        )
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['create'].choices = getattr(settings, 'COLUMN_NUM_CHOICES', self.NUM_COLUMNS)

    class Meta:
        model = MultiColumns
        exclude = ('page', 'position', 'placeholder', 'language', 'plugin_type')
