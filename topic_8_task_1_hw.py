import heapq


def min_cost(cable_len):
    if not cable_len:
        return 0

    heapq.heapify(cable_len)
    total_cost = 0

    while len(cable_len) > 1:
        first = heapq.heappop(cable_len)
        second = heapq.heappop(cable_len)

        union = first + second
        total_cost += union

        heapq.heappush(cable_len, union)

    return total_cost


def main():
    cables = [1, 2, 10, 3]
    result = min_cost(cables)
    print("Мінімальна вартість з'єднання кабелів:", result)


if __name__ == "__main__":
    main()
