
from ._bridge import call_matlab_function

def v_figbolden(*args, nout=1, **kwargs):
    return call_matlab_function('v_figbolden', *args, nout=nout, **kwargs)
