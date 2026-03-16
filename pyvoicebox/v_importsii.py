
from ._bridge import call_matlab_function

def v_importsii(*args, nout=1, **kwargs):
    return call_matlab_function('v_importsii', *args, nout=nout, **kwargs)
