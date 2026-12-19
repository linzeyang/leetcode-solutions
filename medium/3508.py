"""
3508. Implement Router

https://leetcode.com/problems/implement-router/

Weekly Contest 444
"""

from bisect import bisect_left, bisect_right
from collections import deque

# a deque keeps FIFO order, a set detects duplicates, and a per-destination list of
# timestamps answers getCount with binary search. When a packet leaves the router
# only an offset pointer moves, so nothing is reindexed.


class Router:
    def __init__(self, memoryLimit: int):
        self.limit: int = memoryLimit
        self.packets: deque[tuple[int, int, int]] = deque()
        self.present: set[tuple[int, int, int]] = set()
        self.timestamps: dict[int, list[int]] = {}
        self.offsets: dict[int, int] = {}

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        packet: tuple[int, int, int] = (source, destination, timestamp)

        if packet in self.present:
            return False

        if len(self.packets) == self.limit:
            self._discard_oldest()

        self.packets.append(packet)
        self.present.add(packet)
        self.timestamps.setdefault(destination, []).append(timestamp)

        return True

    def forwardPacket(self) -> list[int]:
        if not self.packets:
            return []

        return list(self._discard_oldest())

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        timestamps: list[int] | None = self.timestamps.get(destination)

        if timestamps is None:
            return 0

        offset: int = self.offsets.get(destination, 0)

        return bisect_right(timestamps, endTime, offset) - bisect_left(
            timestamps, startTime, offset
        )

    def _discard_oldest(self) -> tuple[int, int, int]:
        """Remove and return the oldest stored packet."""

        packet: tuple[int, int, int] = self.packets.popleft()
        self.present.discard(packet)

        destination: int = packet[1]
        self.offsets[destination] = self.offsets.get(destination, 0) + 1

        return packet


# Your Router object will be instantiated and called as such:
# obj = Router(memoryLimit)
# param_1 = obj.addPacket(source,destination,timestamp)
# param_2 = obj.forwardPacket()
# param_3 = obj.getCount(destination,startTime,endTime)
