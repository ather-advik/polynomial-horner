import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Evaluate polynomial coefficients with Horner form and report operation count.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
