
from ._bridge import call_matlab_function

def gmmlpdf(*args, nout=1, **kwargs):
    return call_matlab_function('gmmlpdf', *args, nout=nout, **kwargs)
