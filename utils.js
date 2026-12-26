function swap(arr, el1, el2) {
    let temp = arr[el1]
    arr[el1] = arr[el2]
    arr[el2] = temp
}

export {
    swap
}