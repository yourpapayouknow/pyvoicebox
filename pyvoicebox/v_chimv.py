
from ._bridge import call_matlab_function

def v_chimv(*args, nout=1, **kwargs):
    return call_matlab_function('v_chimv', *args, nout=nout, **kwargs)
