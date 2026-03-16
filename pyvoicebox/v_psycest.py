
from ._bridge import call_matlab_function

def v_psycest(*args, nout=1, **kwargs):
    return call_matlab_function('v_psycest', *args, nout=nout, **kwargs)
