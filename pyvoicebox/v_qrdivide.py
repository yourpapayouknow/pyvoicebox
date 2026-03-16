
from ._bridge import call_matlab_function

def v_qrdivide(*args, nout=1, **kwargs):
    return call_matlab_function('v_qrdivide', *args, nout=nout, **kwargs)
