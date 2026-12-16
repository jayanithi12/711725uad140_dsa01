
FIRST_BAD = 4  # The tests may change this value

def is_bad_version(version):
    # Returns True if the version is bad
    return version >= FIRST_BAD


def first_bad_version(n):
    low = 1
    high = n

    while low < high:
        mid = (low + high) // 2

        if is_bad_version(mid):
            high = mid
        else:
            low = mid + 1

    return low


# Test
print(first_bad_version(5))
