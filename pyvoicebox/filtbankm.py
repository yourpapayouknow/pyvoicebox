
from ._bridge import call_matlab_function

def filtbankm(*args, nout=1, **kwargs):
    return call_matlab_function('filtbankm', *args, nout=nout, **kwargs)
