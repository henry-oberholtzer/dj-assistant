import pytest

from dj_assistant.classes import Pitch


class TestPitch:
    def test_init_hz(self):
        p = Pitch(hz=440)
        assert p.hz == 440
        assert p.key == 'A'
        assert p.midi == 69
        assert p.cents == 0

    def test_init_hz_detuned(self):
        p = Pitch(hz=445)
        assert p.hz == 445
        assert p.key == 'A'
        assert p.midi == 69
        assert p.cents == 20
        assert p._raw_cents == 19.562174794920395

    def test_init_midi(self):
        p = Pitch(midi=69)
        assert p.key == 'A'
        assert p.hz == 440
        assert p.midi == 69
        assert p.cents == 0

    def test_init_midi_cents(self):
        p = Pitch(midi=69, cents=20)
        assert p.hz == 445.112553732846
        assert p.midi == 69
        assert p.cents == 20
        assert p.octave == 5

    def test_init_key(self):
        p = Pitch(key="A")
        assert p.hz == 440
        assert p.key == 'A'
        assert p.octave == 5

    @pytest.mark.parametrize("key", ["", "z"])
    def invalid_key(self, key):
        with pytest.raises(ValueError):
            Pitch(key=key)

    def test_init_key_octave(self):
        p = Pitch(key="A", octave=4)
        assert p.hz == 220
        assert p.octave == 4

    @pytest.mark.parametrize("key,hz", [("Ab", 415.30), ("A", 440), ("A#", 466.16)])
    def test_init_key_flat(self, key, hz):
        p = Pitch(key=key)
        assert round(p.hz, 2) == hz

    @pytest.mark.parametrize("key,index", [["A", 9], ["B", 11], ["C", 12]])
    def test_raw_index(self, key: str, index: int):
        assert Pitch._index(key) == index

    def test_set_midi(self):
        p = Pitch(midi=69)
        p.midi = 68
        assert p.midi == 68
        assert p.key == 'Ab'
        assert round(p.hz, 2) == 415.30

    def test_set_octave(self):
        p = Pitch(key='A')
        assert p.octave == 5
        p.octave = 4
        assert p.octave == 4
        assert p.hz == 220
        p.octave = 6
        assert p.hz == 880

    @pytest.mark.parametrize(
        "accidentals,count",
        [
            ("", 0),
            ("b", -1),
            ("#", 1),
            ("b#", 0),
            ("b \u266f", 0),
            ("\u266d", -1),
            ("#############", 13),
            ("flat, sharp, flat", -1)
        ],
    )
    def test__count_accidentals(self, accidentals: str, count: int):
        assert Pitch._count_accidentals(accidentals) == count

    def test_tranpose(self):
        t = Pitch(key='A').transpose(1)
        assert round(t.hz, 2) == 466.16

    def test_set_cents(self):
        p = Pitch(key='A')
        p.cents = 100
        assert round(p.hz, 2) == 466.16
        assert p.octave == 5
        assert p.cents == 0
        assert p.key == 'Bb'
