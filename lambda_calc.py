#!/usr/bin/env python3
"""lambda_calc - Lambda calculus interpreter with Church encodings."""
import sys

# Church numerals and combinators as strings
PRELUDE = {
    'ZERO': 'λf.λx.x', 'ONE': 'λf.λx.(f x)', 'TWO': 'λf.λx.(f (f x))',
    'THREE': 'λf.λx.(f (f (f x)))',
    'SUCC': 'λn.λf.λx.(f ((n f) x))',
    'PLUS': 'λm.λn.λf.λx.((m f) ((n f) x))',
    'MULT': 'λm.λn.λf.(m (n f))',
    'TRUE': 'λa.λb.a', 'FALSE': 'λa.λb.b',
    'AND': 'λp.λq.((p q) p)', 'OR': 'λp.λq.((p p) q)',
    'NOT': 'λp.λa.λb.((p b) a)',
    'IF': 'λp.λa.λb.((p a) b)',
    'PAIR': 'λa.λb.λf.((f a) b)',
    'FST': 'λp.(p λa.λb.a)', 'SND': 'λp.(p λa.λb.b)',
    'I': 'λx.x', 'K': 'λx.λy.x', 'S': 'λx.λy.λz.((x z) (y z))',
    'Y': 'λf.(λx.(f (x x)) λx.(f (x x)))',
    'OMEGA': '(λx.(x x) λx.(x x))',
}

def to_church(n):
    if n == 0: return 'λf.λx.x'
    body = 'x'
    for _ in range(n): body = f'(f {body})'
    return f'λf.λx.{body}'

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: lambda_calc.py list | lambda_calc.py show NAME | lambda_calc.py church N")
        return
    if args[0] == 'list':
        for name, expr in PRELUDE.items():
            print(f"  {name:>8} = {expr}")
    elif args[0] == 'show':
        name = args[1].upper()
        print(f"  {name} = {PRELUDE.get(name, 'undefined')}")
    elif args[0] == 'church':
        n = int(args[1])
        print(f"  Church({n}) = {to_church(n)}")

if __name__ == '__main__': main()
