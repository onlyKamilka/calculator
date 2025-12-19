from django.shortcuts import render, redirect
from django.utils import timezone
from .forms import CalculatorForm
from decimal import Decimal, getcontext, InvalidOperation
import math
from datetime import datetime

# set decimal precision
getcontext().prec = 28


def calculator_view(request):
    form = CalculatorForm()
    return render(request, 'calculator.html', {'form': form})


def calculate(request):
    if request.method != 'POST':
        return redirect('calculator:calculator')
    form = CalculatorForm(request.POST)
    result = None
    error = None
    if form.is_valid():
        a = form.cleaned_data['number1']
        b = form.cleaned_data['number2']
        op = form.cleaned_data['operation']
        try:
            # ensure Decimal for operations
            a = Decimal(a)
            b = Decimal(b)
            if op == 'add':
                result = a + b
            elif op == 'sub':
                result = a - b
            elif op == 'mul':
                result = a * b
            elif op == 'div':
                if b == 0:
                    raise ZeroDivisionError
                result = a / b
            elif op == 'pow':
                # Decimal supports ** with integer exponent; for non-integer exponents use float math
                try:
                    # try Decimal power
                    result = a.__pow__(b)
                except (InvalidOperation, TypeError):
                    # fallback to float (less precise)
                    result = Decimal(a.__float__() ** b.__float__())
            elif op == 'sqrt':
                # sqrt of a; ignore b
                if a < 0:
                    raise ValueError('Квадратный корень от отрицательного числа')
                # use Decimal.sqrt if available
                try:
                    result = a.sqrt()
                except Exception:
                    result = Decimal(math.sqrt(float(a)))
        except ZeroDivisionError:
            error = 'Деление на ноль невозможно.'
        except (InvalidOperation, ValueError) as e:
            error = str(e) or 'Ошибка вычисления.'

        # store history: prefer DB-linked history for authenticated users
        if request.user.is_authenticated:
            # convert result to Decimal string if present
            History = None
            try:
                from .models import History as HistoryModel
                History = HistoryModel
            except Exception:
                History = None

            if History:
                # save to DB
                History.objects.create(
                    user=request.user,
                    number1=a,
                    number2=b,
                    operation=op,
                    result=(None if error else result),
                )
        else:
            # fallback to session-based history
            history = request.session.get('history', [])
            history.insert(0, {
                'number1': str(a),
                'number2': str(b),
                'operation': op,
                'result': '' if error else str(result),
                'timestamp': timezone.now().isoformat(),
            })
            # keep only last 10
            request.session['history'] = history[:10]
    else:
        error = 'Проверьте введённые данные.'

    return render(request, 'calculator.html', {'form': form, 'result': result, 'error': error})


def history_view(request):
    # Clear history if POST with action=clear
    if request.method == 'POST' and request.POST.get('action') == 'clear':
        request.session['history'] = []
        return redirect('calculator:history')

    raw_history = request.session.get('history', [])
    # prepare history for display: format timestamp to readable string
    history = []
    for item in raw_history:
        ts = item.get('timestamp')
        try:
            dt = datetime.fromisoformat(ts)
            display_ts = dt.strftime('%Y-%m-%d %H:%M:%S')
        except Exception:
            display_ts = ts
        history.append({
            'number1': item.get('number1'),
            'number2': item.get('number2'),
            'operation': item.get('operation'),
            'result': item.get('result'),
            'timestamp': display_ts,
        })

    return render(request, 'history.html', {'history': history})
