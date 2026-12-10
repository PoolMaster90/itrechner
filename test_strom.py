
from strom import stromkosten_cent

class TestStromkosten:

    def test_negativ():
        assert stromkosten_cent(-1, 24, 365, 30) == -1
        assert stromkosten_cent(200, -1, 365, 30) == -1
        assert stromkosten_cent(200, 24, -1, 30) == -1
        assert stromkosten_cent(200, 24, 365, -1) == -1

    def test_null():
        assert stromkosten_cent(0, 24, 365, 30) == 0
        assert stromkosten_cent(200, 0, 365, 30) == 0
        assert stromkosten_cent(200, 24, 0, 30) == 0
        assert stromkosten_cent(200, 24, 365, 0) == 0

    def test_stunden():
        assert stromkosten_cent(200, 24, 1, 30) == 144
        assert stromkosten_cent(200, 25, 1, 30) == -1

    def test_runden_halber_cent():
        assert stromkosten_cent(1, 1, 1, 500) == 1
        assert stromkosten_cent(1, 1, 1, 499) == -1

