"""Small witnesses independent of the simulator, exact rational arithmetic."""
from fractions import Fraction as Q
from itertools import permutations, product
import json

def check():
    risks = []
    for d in [Q(0), Q(3,2)]:
        p=Q(3,5)
        stop=1-p + p*min(2,d)
        wait=p*min(2,1+d)
        risks.append((str(d),str(stop),str(wait),'stop' if stop<wait else 'wait'))
    if [x[-1] for x in risks]!=['stop','wait']:
        raise AssertionError(risks)
    checks=0
    witness=None
    for truth in product([False,True],repeat=4):
        rendered={i for i,yes in enumerate(truth) if yes}
        for n in range(len(rendered)+1):
            for received in permutations(sorted(rendered),n):
                a=set(received);prefix=0
                while prefix in a: prefix+=1
                assert set(range(prefix))<=rendered
                if a and not set(range(max(a)+1))<=rendered:
                    witness=witness or dict(rendered=sorted(rendered),received=received,wrong_end=max(a)+1)
                checks+=1
    assert witness is not None
    return dict(delay_risks=risks,receipt_cases=checks,negative_control=witness)
if __name__=='__main__':print(json.dumps(check(),indent=2))
