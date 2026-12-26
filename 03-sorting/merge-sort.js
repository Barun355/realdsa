
let arr = Array.from({ length: 1000 }, () => Math.floor(Math.random() * 1000000) + 1);

let c = 0;

function mergeSort(arr, first = 0, last = arr.length - 1){
    c++;
    if (arr.length === 0) return []

    if (first >= last) {
        return [arr[first]]
    }

    let mid = Math.floor((first+last)/2)

    let leftSort = mergeSort(arr, first, mid)
    let rightSort = mergeSort(arr, mid+1, last)

    let leftCounter = 0;
    let rightCounter = 0;
    let mergedArray = [];

    while(true) {

        if (leftCounter > leftSort.length - 1) {
            mergedArray.push(...rightSort.slice(rightCounter))
            return mergedArray
        }

        if (rightCounter > rightSort.length - 1) {
            mergedArray.push(...leftSort.slice(leftCounter))
            return mergedArray
        }

        if (leftSort[leftCounter] < rightSort[rightCounter]) {
            mergedArray.push(leftSort[leftCounter])
            leftCounter++;
        } else if (rightSort[rightCounter] < leftSort[leftCounter]) {
            mergedArray.push(rightSort[rightCounter])
            rightCounter++;
        } else {
            mergedArray.push(leftSort[leftCounter])
            leftCounter++;

            mergedArray.push(rightSort[rightCounter])
            rightCounter++;
        }
    }
}

const start = performance.now();
const merged = mergeSort(arr)
const end = performance.now();


console.log(`Execution Time: ${(end-start)/1000}s ; Iteration: ${c}`)