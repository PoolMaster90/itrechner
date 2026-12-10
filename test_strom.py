
from strom import stromkosten_cent

def test_beispiel():
    assert stromkosten_cent(200, 24, 365, 30) == 52560

def test_negativ_leistung():
    assert stromkosten_cent(-1, 24, 365, 30) == -1

def test_negativ_stunden():
    assert stromkosten_cent(200, -1, 365, 30) == -1
    
def test_negativ_tage():    
    assert stromkosten_cent(200, 24, -1, 30) == -1
    
def test_negativ_cent_pro_kwh():    
    assert stromkosten_cent(200, 24, 365, -1) == -1

def test_null_leistung():
    assert stromkosten_cent(0, 24, 365, 30) == 0

def test_null_stunden_pro_tag():
    assert stromkosten_cent(200, 0, 365, 30) == 0

def test_null_tage():
    assert stromkosten_cent(200, 24, 0, 30) == 0

def test_null_cent_pro_kwh():
    assert stromkosten_cent(200, 24, 365, 0) == 0

def test_stunden_24():
    assert stromkosten_cent(200, 24, 1, 30) == 144
    
def test_stunden_25():    
    assert stromkosten_cent(200, 25, 1, 30) == -1

def test_halber_cent():
    assert stromkosten_cent(1, 1, 1, 500) == 1

def test_unter_halbem_cent():
    assert stromkosten_cent(1, 1, 1, 499) == 0

