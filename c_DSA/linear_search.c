#include <stdio.h>

int linearsearch(int arr[] , int size , int element){
    for(int i = 0 ; i < size ; i++){
        if(arr[i] == element){
            return i;
        }
    }
    return -1;
}

int binarysearch(int arr[] , int size , int element){
    int low = 0;
    int high = size - 1;
    while(low <= high){
        int mid = low + (high - low) / 2;
        if(arr[mid] == element){
            return mid;
        } else if(arr[mid] < element){
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return -1;
}
 
int main(){
    int arr[] = {10, 20, 30, 40, 50};
    int size = sizeof(arr) / sizeof(arr[0]);
    int element = 30;
    int result = linearsearch(arr, size, element);
    if(result != -1){
        printf("Element found at index %d\n", result);
    } else {
        printf("Element not found\n");
    }
    return 0;
}