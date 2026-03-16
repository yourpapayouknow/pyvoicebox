
from ._bridge import call_matlab_function

def m2htmlpwd(*args, nout=1, **kwargs):
    return call_matlab_function('m2htmlpwd', *args, nout=nout, **kwargs)
