
from ._bridge import call_matlab_function

def v_paramsetch(*args, nout=1, **kwargs):
    return call_matlab_function('v_paramsetch', *args, nout=nout, **kwargs)
