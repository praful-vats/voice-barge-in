"""Half-open, positive source coverage. Time alone never certifies a word."""
from bisect import bisect_right
from dataclasses import dataclass, field


@dataclass
class Coverage:
    epoch: int
    end: int
    ranges: list[tuple[int, int]] = field(default_factory=list)

    def accept(self, epoch, ranges):
        if epoch != self.epoch:
            return False
        if any(not (0 <= a < b <= self.end) for a, b in ranges):
            raise ValueError("Receipt exceeds the source response")
        merged = []
        for a, b in sorted(self.ranges + list(ranges)):
            if merged and a <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
            else:
                merged.append((a, b))
        self.ranges = merged
        return True

    @property
    def prefix(self):
        return self.ranges[0][1] if self.ranges and self.ranges[0][0] == 0 else 0

    def words(self, upper_ends):
        return bisect_right(upper_ends, self.prefix)
