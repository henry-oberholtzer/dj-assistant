import math

import re

from typing import Self

PITCH_LETTERS = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
ACCIDENTALS = set([idx for idx, letter in enumerate(PITCH_LETTERS) if len(letter) > 1])
SHARP_SYMBOLS = ["#", "\u266f", "sharp"]
FLAT_SYMBOLS = [
    "b",
    "\u266d",
    "flat",
]


class Pitch:
    hz: float = 0
    tuning: int = 440
    prefer_sharps: bool = False

    def __init__(
        self,
        hz: float | None = None,
        key: str | None = None,
        midi: int | None = None,
        cents: int = 0,
        octave: int = 4,
        prefer_sharps: bool = False,
        tuning: int = 440,
    ):
        if hz is not None:
            self.hz = hz
        elif midi is not None:
            self.hz = self._midi_to_hz(midi, cents)
        elif key is not None:
            self.hz = self._midi_to_hz(self._key_to_midi(key, octave))
        else:
            self.hz = self._midi_to_hz(60)
        self.prefer_sharps = prefer_sharps
        self.tuning = tuning

    @property
    def key(self) -> str:
        root = self.midi % 12
        if self.prefer_sharps and root in ACCIDENTALS:
            return PITCH_LETTERS[root - 1] + "#"
        return PITCH_LETTERS[root]

    @property
    def midi(self) -> int:
        return self._raw_midi[0]

    @midi.setter
    def midi(self, midi) -> None:
        self.hz = self._midi_to_hz(midi, self.cents)

    @property
    def cents(self) -> int:
        return round(self._raw_cents)

    @cents.setter
    def cents(self, cents: int) -> None:
        self.hz = self._midi_to_hz(self.midi, cents)

    @property
    def octave(self) -> int:
        return (self._raw_midi[0] // 12) - 1

    @octave.setter
    def octave(self, octave) -> None:
        current_octave = self.octave
        new_octave = octave
        self.hz = self._midi_to_hz(self.midi - 12 * (current_octave - new_octave))

    def transpose(self, semitones, cents=0) -> Self:
        self.hz = self._midi_to_hz(self.midi + semitones, cents)
        return self

    @property
    def _raw_cents(self) -> float:
        return self._raw_midi[1]

    @property
    def _raw_midi(self) -> tuple[int, float]:
        raw_note = 69 + (12 * math.log2(self.hz / self.tuning))
        cents, note = math.modf(raw_note)
        return int(note), cents * 100

    def _midi_to_hz(self, midi: int, cents: float = 0) -> float:
        return self.tuning * 2 ** (((midi + (cents / 100)) - 69) / 12)

    @staticmethod
    def _key_to_midi(key: str, octave: int) -> int:
        if len(key) < 1:
            raise ValueError("Key cannot be an empty string")
        root_pitch = 0
        try:
            root_pitch = PITCH_LETTERS.index(key[:1].upper())
        except Exception:
            raise ValueError(f"{key[:1]} not a recognized note name.")
        return root_pitch + Pitch._count_accidentals(key[1:]) + 12 * (octave + 1)

    @staticmethod
    def _count_accidentals(accidentals: str):
        if not accidentals.strip():
            return 0
        return Pitch._count_flats(accidentals) + Pitch._count_sharps(accidentals)

    @staticmethod
    def _count_symbols(symbols: list[str], target: str) -> int:
        return len(list(re.finditer(rf"{'|'.join(symbols)}", target, re.IGNORECASE)))

    @staticmethod
    def _count_flats(accidentals: str):
        return -1 * Pitch._count_symbols(FLAT_SYMBOLS, accidentals)

    @staticmethod
    def _count_sharps(accidentals: str):
        return Pitch._count_symbols(SHARP_SYMBOLS, accidentals)
