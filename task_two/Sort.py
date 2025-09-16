class Sort:
    def __init__(self):
        pass

    @staticmethod
    def qsort(arr: list, start: int, end: int, pivot_index: int = 0):

        def partition(arr: list, start: int, end: int, pivot_index: int) -> int:
            # Coloca o pivô no final
            arr[pivot_index], arr[end] = arr[end], arr[pivot_index]
            pivot = arr[end]

            i = start - 1
            for j in range(start, end):
                if arr[j] <= pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]

            # Coloca o pivô na posição correta
            arr[i + 1], arr[end] = arr[end], arr[i + 1]
            return i + 1  # posição final do pivô

        if start < end:
            pi = partition(arr, start, end, pivot_index)

            # quicksort na esquerda
            Sort.qsort(arr, start, pi - 1, start)
            # quicksort na direita
            Sort.qsort(arr, pi + 1, end, pi + 1)
    @staticmethod
    def heapsort(arr: list):
        n = len(arr)

        def heapify(arr, n, i):
           
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2

            if left < n and arr[left] > arr[largest]:
                largest = left

            if right < n and arr[right] > arr[largest]:
                largest = right

            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                heapify(arr, n, largest)

        for i in range(n // 2 - 1, -1, -1):
            heapify(arr, n, i)

        for i in range(n - 1, 0, -1):
            arr[0], arr[i] = arr[i], arr[0]  
            heapify(arr, i, 0)  


if __name__ == "__main__":
    lista = [_ for _ in range(999, -1, -1)]
    Sort.qsort(lista, start=0, end=len(lista) - 1, pivot_index=len(lista) // 2)
    print(lista)

    lista = [_ for _ in range(999, -1, -1)]
    Sort.heapsort(lista)
    print(lista)