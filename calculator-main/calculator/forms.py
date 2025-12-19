from django import forms


class CalculatorForm(forms.Form):
    number1 = forms.DecimalField(label='Число 1', widget=forms.NumberInput(attrs={'step': 'any'}), max_digits=40, decimal_places=20)
    number2 = forms.DecimalField(label='Число 2', widget=forms.NumberInput(attrs={'step': 'any'}), max_digits=40, decimal_places=20)
    operation = forms.ChoiceField(
        label='Операция',
        choices=(
            ('add', 'Сложение'),
            ('sub', 'Вычитание'),
            ('mul', 'Умножение'),
            ('div', 'Деление'),
            ('pow', 'Возведение в степень'),
            ('sqrt', 'Квадратный корень'),
        ),
        initial='add'
    )
