from dj_assistant.constants import (
    SHARP_SYMBOLS,
    FLAT_SYMBOLS,
    PITCH_LETTERS,
    PITCH_NUMBERS,
)
import math

import re

from typing import Self


class Pitch:
    hz: float = 0

    def __init__(
        self,
        hz: float | None = None,
        key: str | None = None,
        midi: int | None = None,
        cents: int = 0,
        octave: int = 5,
    ):
        if hz is not None:
            self.hz = hz
        elif midi is not None:
            self.hz = self._midi_to_hz(midi, cents)
        elif key is not None:
            self.hz = self._midi_to_hz(self._key_to_midi(key, octave))

    @property
    def key(self) -> str:
        root = self.midi % 12 - 9
        print(root)
        if root in PITCH_NUMBERS:
            return PITCH_LETTERS[PITCH_NUMBERS.index(root)]
        for idx, pitch in enumerate(PITCH_NUMBERS):
            if pitch - root == 1:
                return PITCH_LETTERS[idx] + 'b'
        return ''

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
        return self._raw_midi[0] // 12

    @octave.setter
    def octave(self, octave) -> None:
        current_octave = self.octave
        new_octave = octave
        self.hz = self._midi_to_hz(self.midi - 12 * (current_octave - new_octave))

    def transpose(self, semitones, cents = 0) -> Self:
        self.hz = self._midi_to_hz(self.midi + semitones, cents)
        return self

    @property
    def _raw_cents(self) -> float:
        return self._raw_midi[1]

    @property
    def _raw_midi(self) -> tuple[int, float]:
        raw_note = 69 + (12 * math.log2(self.hz / 440))
        cents, note = math.modf(raw_note)
        return int(note), cents * 100

    @staticmethod
    def _midi_to_hz(midi: int, cents: float = 0) -> float:
        return 440 * 2 ** (((midi + (cents / 100)) - 69) / 12)

    @staticmethod
    def _key_to_midi(key: str, octave: int) -> int:
        return Pitch._index(key) + Pitch._count_accidentals(key[1:]) + 12 * octave

    @staticmethod
    def _index(key: str) -> int:
        if len(key) < 1:
            raise ValueError("Key cannot be an empty string")
        try:
            return PITCH_NUMBERS[PITCH_LETTERS.index(key[:1].upper())] + 9
        except Exception:
            raise ValueError(f"{key[:1]} not a recognized note name.")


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
        print(accidentals)
        return -1 * Pitch._count_symbols(FLAT_SYMBOLS, accidentals)

    @staticmethod
    def _count_sharps(accidentals: str):
        return Pitch._count_symbols(SHARP_SYMBOLS, accidentals)
