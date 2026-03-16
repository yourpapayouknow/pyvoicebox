
from ._bridge import call_matlab_function

def v_overlapadd(*args, nout=1, **kwargs):
    return call_matlab_function('v_overlapadd', *args, nout=nout, **kwargs)
