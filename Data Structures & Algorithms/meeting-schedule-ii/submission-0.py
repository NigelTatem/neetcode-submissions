"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted(i.start for i in intervals)
        ends = sorted(i.end for i in intervals)

        start_pointer = 0
        end_pointer = 0
        curr_rooms, min_meeting_rooms = 0, 0

        while start_pointer < len(intervals):
            if starts[start_pointer] < ends[end_pointer]:
                start_pointer += 1
                curr_rooms += 1
            else:
                end_pointer += 1
                curr_rooms -= 1
            
            min_meeting_rooms = max(curr_rooms, min_meeting_rooms)

        return min_meeting_rooms