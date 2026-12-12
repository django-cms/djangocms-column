from django.test import SimpleTestCase, override_settings

from djangocms_column.forms import MultiColumnForm


class ColumnCountChoicesTests(SimpleTestCase):
    def test_default_choices_allow_zero_through_ten(self):
        form = MultiColumnForm(data={'create': '10', 'create_width': '50%'})

        self.assertEqual(
            list(form.fields['create'].choices),
            [(number, str(number)) for number in range(11)],
        )
        self.assertTrue(form.is_valid(), form.errors)

    @override_settings(COLUMN_NUM_CHOICES=[(number, str(number)) for number in range(1, 5)])
    def test_custom_choices_limit_display_and_validation(self):
        valid = MultiColumnForm(data={'create': '4', 'create_width': '50%'})
        invalid = MultiColumnForm(data={'create': '5', 'create_width': '50%'})

        self.assertEqual(list(valid.fields['create'].choices), [(1, '1'), (2, '2'), (3, '3'), (4, '4')])
        self.assertTrue(valid.is_valid(), valid.errors)
        self.assertFalse(invalid.is_valid())
        self.assertEqual(invalid.errors.as_data()['create'][0].code, 'invalid_choice')

    @override_settings(COLUMN_NUM_CHOICES=[(1, 'One'), (3, 'Three')])
    def test_custom_labels_and_nonconsecutive_choices(self):
        form = MultiColumnForm(data={'create': '2', 'create_width': '50%'})

        self.assertEqual(list(form.fields['create'].choices), [(1, 'One'), (3, 'Three')])
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors.as_data()['create'][0].code, 'invalid_choice')

    def test_configuration_does_not_change_other_form_instances(self):
        default_form = MultiColumnForm()
        with override_settings(COLUMN_NUM_CHOICES=[(1, 'One')]):
            custom_form = MultiColumnForm()

        self.assertEqual(list(custom_form.fields['create'].choices), [(1, 'One')])
        self.assertEqual(list(default_form.fields['create'].choices), list(MultiColumnForm.NUM_COLUMNS))
        self.assertEqual(list(MultiColumnForm().fields['create'].choices), list(MultiColumnForm.NUM_COLUMNS))
