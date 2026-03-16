
from ._bridge import call_matlab_function

def v_filtbankm(*args, nout=1, **kwargs):
    return call_matlab_function('v_filtbankm', *args, nout=nout, **kwargs)
