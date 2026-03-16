
from ._bridge import call_matlab_function

def v_melcepst(*args, nout=1, **kwargs):
    return call_matlab_function('v_melcepst', *args, nout=nout, **kwargs)
