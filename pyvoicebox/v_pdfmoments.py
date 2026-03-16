
from ._bridge import call_matlab_function

def v_pdfmoments(*args, nout=1, **kwargs):
    return call_matlab_function('v_pdfmoments', *args, nout=nout, **kwargs)
