
from ._bridge import call_matlab_function

def rectifyhomog(*args, nout=1, **kwargs):
    return call_matlab_function('rectifyhomog', *args, nout=nout, **kwargs)
