import pytest

from dj_assistant.classes import Pitch


class TestPitch:
    def test_init_hz(self):
        p = Pitch(hz=440)
        assert p.hz == 440
        assert p.key == "A"
        assert p.midi == 69
        assert p.cents == 0

    def test_init_hz_detuned(self):
        p = Pitch(hz=445)
        assert p.hz == 445
        assert p.key == "A"
        assert p.midi == 69
        assert p.cents == 20
        assert p._raw_cents == 19.562174794920395

    def test_init_midi(self):
        p = Pitch(midi=69)
        assert p.key == "A"
        assert p.hz == 440
        assert p.midi == 69
        assert p.cents == 0

    def test_init_midi_cents(self):
        p = Pitch(midi=69, cents=20)
        assert p.hz == 445.112553732846
        assert p.midi == 69
        assert p.cents == 20
        assert p.octave == 4

    def test_init_key(self):
        p = Pitch(key="A")
        assert p.hz == 440
        assert p.key == "A"
        assert p.octave == 4

    def test_empty_init(self):
        p = Pitch()
        assert round(p.hz, 2) == 261.63
        assert p.key == "C"
        assert p.octave == 4

    def test_tuning(self):
        p = Pitch(key="A", tuning=432)
        p.octave = 3
        assert p.hz == 216

    def test_prefer_sharps(self):
        p = Pitch(prefer_sharps=True)
        p.transpose(1)
        assert p.key == "C#"

    @pytest.mark.parametrize("key", ["", "z"])
    def invalid_key(self, key):
        with pytest.raises(ValueError):
            Pitch(key=key)

    def test_init_key_octave(self):
        p = Pitch(key="A", octave=3)
        assert p.hz == 220
        assert p.octave == 3

    @pytest.mark.parametrize("key,hz", [("Ab", 415.30), ("A", 440), ("A#", 466.16)])
    def test_init_key_flat(self, key, hz):
        p = Pitch(key=key)
        assert round(p.hz, 2) == hz

    @pytest.mark.parametrize(
        "key,index",
        [
            ["C", 0],
            ["Db", 1],
            ["D", 2],
            ["Eb", 3],
            ["E", 4],
            ["F", 5],
            ["Gb", 6],
            ["G", 7],
            ["Ab", 8],
            ["A", 9],
            ["Bb", 10],
            ["B", 11],
        ],
    )
    def test_key_to_midi(self, key: str, index: int):
        assert Pitch._key_to_midi(key, -1) == index

    def test_set_midi(self):
        p = Pitch(midi=69)
        p.midi = 68
        assert p.midi == 68
        assert p.key == "Ab"
        assert round(p.hz, 2) == 415.30

    @pytest.mark.parametrize(
        "octave,hz",
        [
            (9, 14080),
            (8, 7040),
            (7, 3520),
            (6, 1760),
            (5, 880),
            (4, 440),
            (3, 220),
            (2, 110),
            (1, 55),
            (0, 27.5),
            (-1, 13.75),
        ],
    )
    def test_set_octave(self, octave, hz):
        p = Pitch(key="A")
        p.octave = octave
        assert p.octave == octave
        assert p.hz == hz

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
            ("flat, sharp, flat", -1),
        ],
    )
    def test__count_accidentals(self, accidentals: str, count: int):
        assert Pitch._count_accidentals(accidentals) == count

    def test_tranpose(self):
        t = Pitch(key="A").transpose(1)
        assert round(t.hz, 2) == 466.16

    def test_set_cents(self):
        p = Pitch(key="A")
        p.cents = 100
        assert round(p.hz, 2) == 466.16
        assert p.octave == 4
        assert p.cents == 0
        assert p.key == "Bb"
