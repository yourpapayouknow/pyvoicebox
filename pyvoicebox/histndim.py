
from ._bridge import call_matlab_function

def histndim(*args, nout=1, **kwargs):
    return call_matlab_function('histndim', *args, nout=nout, **kwargs)
