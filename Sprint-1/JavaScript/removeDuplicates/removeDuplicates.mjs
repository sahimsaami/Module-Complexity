// /**
//  * Remove duplicate values from a sequence, preserving the order of the first occurrence of each value.
//  *
//  * Time Complexity:
//  * Space Complexity:
//  * Optimal Time Complexity:
//  *
//  * @param {Array} inputSequence - Sequence to remove duplicates from
//  * @returns {Array} New sequence with duplicates removed
//  */
// export function removeDuplicates(inputSequence) {
//   const uniqueItems = [];

//   for (
//     let currentIndex = 0;
//     currentIndex < inputSequence.length;
//     currentIndex++
//   ) {
//     let isDuplicate = false;
//     for (
//       let compareIndex = 0;
//       compareIndex < uniqueItems.length;
//       compareIndex++
//     ) {
//       if (inputSequence[currentIndex] === uniqueItems[compareIndex]) {
//         isDuplicate = true;
//         break;
//       }
//     }
//     if (!isDuplicate) {
//       uniqueItems.push(inputSequence[currentIndex]);
//     }
//   }

//   return uniqueItems;
// }


/**
 * Remove duplicate values from a sequence, preserving the order of the first occurrence of each value.
 *
 * Time Complexity: O(n) - Creating a Set from an array of size n takes linear time.
 * Space Complexity: O(n) - In the worst case, all elements are unique and stored in the Set.
 * Optimal Time Complexity: O(n) - We must visit every element at least once to know if it's a duplicate.
 *
 * @param {Array} inputSequence - Sequence to remove duplicates from
 * @returns {Array} New sequence with duplicates removed
 */
export function removeDuplicates(inputSequence) {
  // Creating a Set automatically filters out duplicates in O(n) time
  // Spreading it back into an array [...] preserves the original insertion order
  return [...new Set(inputSequence)];
}
