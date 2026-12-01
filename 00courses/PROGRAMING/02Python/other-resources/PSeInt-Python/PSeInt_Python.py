"""Editor y traductor educativo de un subconjunto de PSeInt. Python 3.10+."""
import ast
import io
import multiprocessing as mp
import queue
import re
import time
import tokenize


class ErrorTraduccion(ValueError):
    pass


def expresion(texto):
    parts = re.split(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')''', texto.strip())
    texto = ''.join(part if i % 2 else part.replace('^', '**').replace('<>', '!=') for i, part in enumerate(parts))
    tokens = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(texto).readline):
            value = tok.string
            if tok.type == tokenize.NAME:
                value = {'verdadero': 'True', 'falso': 'False', 'y': 'and',
                         'o': 'or', 'no': 'not', 'mod': '%'}.get(value.lower(), value)
            elif value == '=':
                value = '=='
            tokens.append((tok.type, value))
        result = tokenize.untokenize(tokens).strip()
        tree = ast.parse(result, mode='eval')
        allowed = (ast.Expression, ast.Constant, ast.Name, ast.Load, ast.BinOp,
                   ast.UnaryOp, ast.BoolOp, ast.Compare, ast.Add, ast.Sub, ast.Mult,
                   ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.USub, ast.UAdd,
                   ast.Not, ast.And, ast.Or, ast.Eq, ast.NotEq, ast.Lt, ast.LtE,
                   ast.Gt, ast.GtE, ast.Call)
        for node in ast.walk(tree):
            if not isinstance(node, allowed):
                raise ValueError('expresión no admitida')
            if isinstance(node, ast.Name) and node.id.startswith('_'):
                raise ValueError('los nombres no pueden comenzar con _')
            if isinstance(node, ast.Call):
                if not isinstance(node.func, ast.Name) or node.func.id not in ('abs', 'rc', 'trunc', 'redon') or len(node.args) != 1 or node.keywords:
                    raise ValueError('función no admitida; usa abs, rc, trunc o redon')
        return ast.unparse(tree)
    except (SyntaxError, tokenize.TokenError, ValueError) as exc:
        raise ValueError(f'Expresión inválida: {texto}. {exc}') from exc


def separar(texto):
    # Las comas dentro de cadenas o paréntesis no separan argumentos.
    result, start, depth, quote = [], 0, 0, None
    for i, ch in enumerate(texto):
        if quote:
            if ch == quote and (i == 0 or texto[i-1] != '\\'):
                quote = None
        elif ch in ('"', "'"):
            quote = ch
        elif ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif ch == ',' and depth == 0:
            result.append(texto[start:i].strip())
            start = i + 1
    result.append(texto[start:].strip())
    return result


def sin_comentario(line):
    quote = None
    for i, ch in enumerate(line):
        if quote:
            if ch == quote and (i == 0 or line[i-1] != '\\'):
                quote = None
        elif ch in ('"', "'"):
            quote = ch
        elif line[i:i+2] == '//':
            return line[:i]
    return line


def traducir(source):
    lines, stack, types = [], [], {}
    started = ended = False
    def emit(code):
        lines.append('    ' * len(stack) + code)
    def name(s):
        import keyword
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', s) or keyword.iskeyword(s) or s.lower() in ('y', 'o', 'no', 'mod', 'verdadero', 'falso') or s in ('print', 'input', 'float', 'int', 'str', 'abs', 'rc', 'trunc', 'redon'):
            raise ValueError(f'Nombre de variable no válido o reservado: {s}')
        return s
    for number, raw in enumerate(source.splitlines(), 1):
        line = sin_comentario(raw).strip().rstrip(';').strip()
        if not line:
            continue
        try:
            if ended:
                raise ValueError('Hay instrucciones después de FinProceso/FinAlgoritmo')
            if re.fullmatch(r'(Proceso|Algoritmo)\s+\w+', line, re.I):
                if started or lines:
                    raise ValueError('El encabezado debe aparecer una sola vez, al inicio')
                started = True
                continue
            if re.fullmatch(r'FinProceso|FinAlgoritmo', line, re.I):
                if not started or stack:
                    raise ValueError('Encabezado ausente o bloques sin cerrar')
                ended = True
                continue
            m = re.fullmatch(r'Definir\s+(.+?)\s+Como\s+(Entero|Real|Logico|Lógico|Caracter|Carácter|Cadena)', line, re.I)
            if m:
                kind = m[2].lower()
                for item in separar(m[1]):
                    variable = name(item)
                    if variable in types:
                        raise ValueError(f'Variable ya definida: {variable}')
                    types[variable] = kind
                    emit(f'{variable} = ' + ('0' if kind == 'entero' else '0.0' if kind == 'real' else 'False' if kind in ('logico', 'lógico') else '""'))
                continue
            m = re.fullmatch(r'Escribir\s+(.+)', line, re.I)
            if m:
                emit('print(' + ', '.join(expresion(x) for x in separar(m[1])) + ', sep="")')
                continue
            m = re.fullmatch(r'Leer\s+(.+)', line, re.I)
            if m:
                for item in separar(m[1]):
                    variable = name(item)
                    if variable not in types:
                        raise ValueError(f'Define {variable} antes de Leer para indicar su tipo')
                    kind = types[variable]
                    value = 'input()'
                    if kind in ('real', 'entero'):
                        value = ('int' if kind == 'entero' else 'float') + '(input())'
                    elif kind in ('logico', 'lógico'):
                        value = '_leer_logico(input())'
                    emit(f'{variable} = {value}')
                continue
            m = re.fullmatch(r'Si\s+(.+?)\s+Entonces', line, re.I)
            if m:
                emit('if ' + expresion(m[1]) + ':')
                stack.append(('si', number))
                emit('pass')
                continue
            if line.lower() == 'sino':
                if not stack or stack[-1][0] != 'si':
                    raise ValueError('SiNo necesita un Si abierto')
                stack.pop()
                emit('else:')
                stack.append(('sino', number))
                emit('pass')
                continue
            m = re.fullmatch(r'Mientras\s+(.+?)\s+Hacer', line, re.I)
            if m:
                emit('while ' + expresion(m[1]) + ':')
                stack.append(('mientras', number))
                emit('pass')
                continue
            m = re.fullmatch(r'Para\s+(\w+)\s*(?:<-|:=)\s*(.+?)\s+Hasta\s+(.+?)(?:\s+Con\s+Paso\s+(.+?))?\s+Hacer', line, re.I)
            if m:
                emit(f'for {name(m[1])} in _rango({expresion(m[2])}, {expresion(m[3])}, {expresion(m[4] or "1")}):')
                stack.append(('para', number))
                emit('pass')
                continue
            if line.lower() == 'repetir':
                emit('while True:')
                stack.append(('repetir', number))
                emit('pass')
                continue
            m = re.fullmatch(r'Hasta\s+Que\s+(.+)', line, re.I)
            if m:
                if not stack or stack[-1][0] != 'repetir':
                    raise ValueError('Hasta Que necesita un Repetir abierto')
                emit('if ' + expresion(m[1]) + ':')
                lines.append('    ' * (len(stack) + 1) + 'break')
                stack.pop()
                continue
            closers = {'finsi': ('si', 'sino'), 'finmientras': ('mientras',), 'finpara': ('para',)}
            if line.lower() in closers:
                if not stack or stack[-1][0] not in closers[line.lower()]:
                    raise ValueError('Cierre de bloque incorrecto')
                stack.pop()
                continue
            m = re.fullmatch(r'(\w+)\s*(?:<-|:=)\s*(.+)', line)
            if m:
                emit(f'{name(m[1])} = {expresion(m[2])}')
                continue
            raise ValueError('Instrucción no admitida o sintaxis incompleta')
        except ValueError as exc:
            raise ErrorTraduccion(f'Línea {number}: {exc}') from exc
    if stack:
        raise ErrorTraduccion(f'Línea {stack[-1][1]}: bloque {stack[-1][0]} sin cerrar')
    if started and not ended:
        raise ErrorTraduccion('Falta FinProceso o FinAlgoritmo')
    if not lines:
        raise ErrorTraduccion('Escribe al menos una instrucción')
    code = '# Python generado a partir de PSeInt básico\n'
    helpers = '''def _rango(inicio, fin, paso):
    if not all(isinstance(v, int) for v in (inicio, fin, paso)):
        raise ValueError("Para requiere inicio, fin y paso enteros")
    if paso == 0:
        raise ValueError("El paso no puede ser cero")
    return range(inicio, fin + (1 if paso > 0 else -1), paso)

def _leer_logico(valor):
    if valor.lower() not in ("verdadero", "falso"):
        raise ValueError("Usa Verdadero o Falso para un valor lógico")
    return valor.lower() == "verdadero"

'''
    if any('_rango(' in s or '_leer_logico(' in s for s in lines):
        code += helpers
    if any(re.search(r'\b(rc|trunc|redon)\(', s) for s in lines):
        code += 'from math import sqrt as rc, trunc\nredon = round\n\n'
    code += '\n'.join(lines) + '\n'
    ast.parse(code)
    return code


def ejecutar(code, inputs, output):
    import contextlib
    iterator = iter(inputs.splitlines())
    class Salida:
        total = 0
        def write(self, value):
            self.total += len(value)
            if self.total > 50000:
                raise ValueError('Se alcanzó el límite de salida (50 000 caracteres)')
            output.put(('texto', value))
        def flush(self):
            pass
    def leer():
        try:
            return next(iterator)
        except StopIteration:
            raise ValueError('Faltan datos de entrada: agrega un valor por línea') from None
    try:
        with contextlib.redirect_stdout(Salida()):
            exec(code, {'input': leer})
    except BaseException as exc:
        output.put(('texto', f'\nError de ejecución: {exc}\n'))
    finally:
        output.put(('fin', ''))


EJEMPLOS = {
    'Fórmula: área de un triángulo': '''Algoritmo Area
    Definir base, altura, area Como Real
    Escribir "Base y altura:"
    Leer base, altura
    area <- base * altura / 2
    Escribir "Área = ", area
FinAlgoritmo''',
    'Si / SiNo': '''Algoritmo Nota
    Definir nota Como Real
    Leer nota
    Si nota >= 11 Entonces
        Escribir "Aprobado"
    SiNo
        Escribir "Desaprobado"
    FinSi
FinAlgoritmo''',
    'Para: tabla de multiplicar': '''Algoritmo Tabla
    Definir n, i Como Entero
    Leer n
    Para i <- 1 Hasta 10 Hacer
        Escribir n, " x ", i, " = ", n * i
    FinPara
FinAlgoritmo''',
    'Mientras': '''Algoritmo Cuenta
    Definir i Como Entero
    i <- 1
    Mientras i <= 5 Hacer
        Escribir i
        i <- i + 1
    FinMientras
FinAlgoritmo''',
    'Repetir / Hasta Que': '''Algoritmo Repeticion
    Definir i Como Entero
    i <- 0
    Repetir
        i <- i + 1
        Escribir i
    Hasta Que i = 5
FinAlgoritmo''',
}


def main():
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox
    from tkinter.scrolledtext import ScrolledText
    root = tk.Tk()
    root.title('PSeInt → Python · Laboratorio básico')
    root.geometry('1150x800')
    root.minsize(800, 600)
    root.configure(bg='#eef2f6')
    style = ttk.Style()
    style.configure('TLabel', font=('Arial', 12))
    bar = ttk.Frame(root, padding=12)
    bar.pack(fill='x')
    ttk.Label(bar, text='PSeInt → Python', font=('Arial', 19, 'bold')).pack(side='left')
    selected = tk.StringVar(value=next(iter(EJEMPLOS)))
    combo = ttk.Combobox(bar, textvariable=selected, values=list(EJEMPLOS), state='readonly', width=30)
    combo.pack(side='right')
    ttk.Label(root, text='Escribe pseudocódigo, revisa su traducción y prueba el resultado.', padding=(12, 0, 12, 10)).pack(anchor='w')
    panels = ttk.Panedwindow(root, orient='horizontal')
    panels.pack(fill='both', expand=True, padx=12)
    editors = []
    for title in ('PSeInt · editable', 'Python · traducción automática'):
        frame = ttk.Frame(panels)
        panels.add(frame, weight=1)
        ttk.Label(frame, text=title, padding=6).pack(anchor='w')
        widget = ScrolledText(frame, wrap='none', undo=True, font=('Menlo', 12), bg='#142033', fg='#e4edf7', insertbackground='white', padx=12, pady=12)
        widget.pack(fill='both', expand=True)
        editors.append(widget)
    source, target = editors
    target.configure(state='disabled')
    status = tk.StringVar()
    ttk.Label(root, textvariable=status, padding=10, wraplength=1050).pack(anchor='w')
    bottom = ttk.Frame(root, padding=(12, 0, 12, 12))
    bottom.pack(fill='x')
    ttk.Label(bottom, text='Entradas para Leer · un valor por línea').grid(row=0, column=0, sticky='w')
    ttk.Label(bottom, text='Consola de resultados').grid(row=0, column=1, sticky='w', padx=12)
    entries = ScrolledText(bottom, height=6, width=25, font=('Menlo', 12))
    entries.grid(row=1, column=0, sticky='nsew')
    console = ScrolledText(bottom, height=6, state='disabled', font=('Menlo', 12))
    console.grid(row=1, column=1, sticky='nsew', padx=(12, 0))
    bottom.columnconfigure(1, weight=1)
    actions = ttk.Frame(root, padding=(12, 0, 12, 12))
    actions.pack(fill='x')
    state = {'code': None, 'job': None, 'process': None, 'queue': None}
    def write_console(text, clear=False):
        console.configure(state='normal')
        if clear:
            console.delete('1.0', 'end')
        console.insert('end', text)
        console.see('end')
        console.configure(state='disabled')
    def translate():
        state['job'] = None
        try:
            code = traducir(source.get('1.0', 'end-1c'))
            state['code'] = code
            status.set('✓ Traducción lista · Para incluye el límite final · Ejecución máxima: 5 segundos')
        except (ValueError, SyntaxError) as exc:
            state['code'] = None
            code = '# Corrige el pseudocódigo para ver su traducción.\n'
            status.set(str(exc))
        target.configure(state='normal')
        target.delete('1.0', 'end')
        target.insert('1.0', code)
        target.configure(state='disabled')
    def changed(event=None):
        if source.edit_modified():
            source.edit_modified(False)
            if state['job']:
                root.after_cancel(state['job'])
            state['job'] = root.after(300, translate)
    source.bind('<<Modified>>', changed)
    def load(event=None):
        source.delete('1.0', 'end')
        source.insert('1.0', EJEMPLOS[selected.get()])
        entries.delete('1.0', 'end')
        entries.insert('1.0', '10\n5' if selected.get().startswith('Fórmula') else '12' if selected.get().startswith('Si') else '7')
        translate()
    combo.bind('<<ComboboxSelected>>', load)
    def stop():
        process = state['process']
        if process:
            if process.is_alive():
                process.terminate()
            process.join(timeout=0.5)
            state['process'] = None
            state['queue'].close()
    def poll():
        if not state['process']:
            return
        for _ in range(300):
            try:
                kind, value = state['queue'].get_nowait()
            except queue.Empty:
                break
            if kind == 'fin':
                stop()
                return
            write_console(value)
        if time.monotonic() - state['start'] > 5:
            stop()
            write_console('\nEjecución detenida: se superó el límite de 5 segundos.\n')
        else:
            root.after(40, poll)
    def run():
        translate()
        if not state['code']:
            return
        stop()
        write_console('', True)
        state['queue'] = mp.Queue()
        state['process'] = mp.Process(target=ejecutar, args=(state['code'], entries.get('1.0', 'end-1c'), state['queue']))
        state['start'] = time.monotonic()
        state['process'].start()
        root.after(40, poll)
    def export():
        translate()
        if state['code']:
            path = filedialog.asksaveasfilename(defaultextension='.py', filetypes=[('Python', '*.py')])
            if path:
                try:
                    with open(path, 'w', encoding='utf-8') as file:
                        file.write(state['code'])
                except OSError as exc:
                    messagebox.showerror('No se pudo guardar', str(exc))
    def save():
        path = filedialog.asksaveasfilename(defaultextension='.psc', filetypes=[('PSeInt', '*.psc')])
        if path:
            try:
                with open(path, 'w', encoding='utf-8') as file:
                    file.write(source.get('1.0', 'end-1c'))
            except OSError as exc:
                messagebox.showerror('No se pudo guardar', str(exc))
    def open_file():
        path = filedialog.askopenfilename(filetypes=[('PSeInt', '*.psc'), ('Texto', '*.txt')])
        if path:
            try:
                with open(path, encoding='utf-8-sig') as file:
                    data = file.read()
                source.delete('1.0', 'end')
                source.insert('1.0', data)
                translate()
            except (OSError, UnicodeError) as exc:
                messagebox.showerror('No se pudo abrir', str(exc))
    for label, command in [('▶ Ejecutar', run), ('Detener', stop), ('Abrir .psc', open_file), ('Guardar .psc', save), ('Exportar Python', export)]:
        ttk.Button(actions, text=label, command=command).pack(side='left', padx=(0, 8))
    def close():
        stop()
        root.destroy()
    root.protocol('WM_DELETE_WINDOW', close)
    load()
    root.mainloop()


if __name__ == '__main__':
    mp.freeze_support()
    main()
