
from ._bridge import call_matlab_function

def v_rectifyhomog(*args, nout=1, **kwargs):
    return call_matlab_function('v_rectifyhomog', *args, nout=nout, **kwargs)
