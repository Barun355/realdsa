
let c = 0
// 42, 33, 12 -> 0, 10, 20
// [12, 33, 42]: 0, 1, 2
function getPivot(arr, first, mid, end) {
    let sorted = [arr[first], arr[mid], arr[end]].sort((a, b) => a - b);

    if (sorted[1] === arr[first]) {
        return first;
    } else if (sorted[1] === arr[mid]) {
        return mid;
    } else {
        return end;
    }
}

function swap(arr, el1, el2, c) {
    let temp = arr[el1]
    arr[el1] = arr[el2]
    arr[el2] = temp
}

function partition(arr, low, high){

    let pivotIdx = getPivot(arr, low, Math.floor((low + high)/2), high)

    swap(arr, pivotIdx, high)

    let pivotBoundary = low - 1

    for (let i = low; i < high; i++){
        if (arr[i] < arr[high]) {
            pivotBoundary++;

            swap(arr, pivotBoundary, i)
        }
    }

    pivotBoundary++
    swap(arr, pivotBoundary, high)
    return pivotBoundary

}


//  [5, 12, 13, 14, 32, 22, 32]
function quickSort(arr, low = 0, high = arr.length - 1) {
    c++
    if (low <= high) {
        let pivotIdx = partition(arr, low, high)
        
        quickSort(arr, low, pivotIdx - 1)
        quickSort(arr, pivotIdx + 1, high)
    }
    
    return arr
}

// Array of numbers where each number is a positive random integer between 1 and 100 and the lenght of array is 1000
const arr = Array.from({ length: 1000 }, () => Math.floor(Math.random() * 1000000) + 1);

const start = performance.now()
const quick = quickSort(arr)
const end = performance.now()


console.log(`Execution ${(end - start) / 1000}s ; Iterration: ${c}`)