
from ._bridge import call_matlab_function

def pdfmoments(*args, nout=1, **kwargs):
    return call_matlab_function('pdfmoments', *args, nout=nout, **kwargs)
