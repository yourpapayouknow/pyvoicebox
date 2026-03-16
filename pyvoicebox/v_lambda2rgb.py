
from ._bridge import call_matlab_function

def v_lambda2rgb(*args, nout=1, **kwargs):
    return call_matlab_function('v_lambda2rgb', *args, nout=nout, **kwargs)
