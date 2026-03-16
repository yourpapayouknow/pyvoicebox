
from ._bridge import call_matlab_function

def v_choosenk(*args, nout=1, **kwargs):
    return call_matlab_function('v_choosenk', *args, nout=nout, **kwargs)
