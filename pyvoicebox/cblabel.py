
from ._bridge import call_matlab_function

def cblabel(*args, nout=1, **kwargs):
    return call_matlab_function('cblabel', *args, nout=nout, **kwargs)
