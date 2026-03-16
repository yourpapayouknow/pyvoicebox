
from ._bridge import call_matlab_function

def v_specsubm(*args, nout=1, **kwargs):
    return call_matlab_function('v_specsubm', *args, nout=nout, **kwargs)
