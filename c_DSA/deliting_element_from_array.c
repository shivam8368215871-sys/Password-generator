#include <stdio.h>
#include <stdlib.h>

void display(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int inddelition(int arr[], int size, int index) {
    if (size <= 0) {
        printf("Array is empty. Cannot delete element.\n");
        return size;
    }
    if (index < 0 || index >= size) {
        printf("Invalid index. Cannot delete element.\n");
        return size;
    }
    for (int i = index; i < size - 1; i++) {
        arr[i] = arr[i + 1];
    }
    size--;
    display(arr, size);
    return size;
}

int main() {
    int arr[100] = {1, 4, 7, 19, 3, 5, 6, 8, 9, 10};
    int size = 10;
    int element = 2;
    int capacity = 100;
    int index = 3;
    display(arr, size);
    inddelition(arr , size , index);
    return 0;

}