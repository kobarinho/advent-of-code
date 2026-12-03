class Interval:
    def __init__(self, normed_tuple: tuple[int, int] = None):
        if normed_tuple is not None:
            self.start_value, self.end_value = normed_tuple
            self.length =  self.end_value - self.start_value - 1
        else:
            self.start_value = self.length = self.end_value = None

    def intersect(self, other: 'Interval') -> tuple['Interval', list['Interval']]:
        if self.end_value < other.start_value or other.end_value < self.start_value:
            return [self]
        result_list = []
        if self.start_value in range(other.start_value, other.end_value + 1):
            result_list.append(Interval(self.st))
        
        return Interval(max(self.start_value, other.start_value), min(self.end_value, other.end_value))

def get_correspondance (source_to_destination_map : list[tuple[int, int, int]], source_number : int) -> int:
    for destination_range_start, source_range_start, range_length in source_to_destination_map:
        difference_to_source_range_start : int = source_number - source_range_start
        if difference_to_source_range_start in range(range_length):
            return destination_range_start + difference_to_source_range_start
    return source_number


def get_interval_correspondance (source_to_destination_map : list[tuple[int, int, int]], source_interval_list : list[tuple[int, int]] ) -> int:
    for interval_start, interval_end in source_interval_list:
        for destination_range_start, source_range_start, range_length in source_to_destination_map:
            difference_start_start = interval_start - destination_range_start
            difference_start_end = interval_end -  destination_range_start
            range_range_length = range(range_length)
            if difference_start_start >= range




if __name__ == "__main__":
    test = Interval()
    print(test.start_value)

