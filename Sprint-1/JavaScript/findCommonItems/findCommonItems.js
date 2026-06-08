/**
 * Finds common items between two arrays.
 *
 * Time Complexity: O(n + m) - Where n is the length of firstArray and m is secondArray. Creating the Set takes O(m) and filtering takes O(n).
 * Space Complexity: O(m) - We store the unique items of the second array in a Set.
 * Optimal Time Complexity: O(n + m) - We must inspect both arrays to find intersections; linear time is the fastest possible.
 *
 * @param {Array} firstArray - First array to compare
 * @param {Array} secondArray - Second array to compare
 * @returns {Array} Array containing unique common items
 */
export const findCommonItems = (firstArray, secondArray) => {
  // Creating a Set from the second array takes O(m) time
  const secondArraySet = new Set(secondArray);

  // Filtering using Set.has() takes O(1) inside the O(n) filter loop, making this step O(n)
  const commonItems = firstArray.filter((item) => secondArraySet.has(item));

  // Removing duplicates from the result by using another Set
  return [...new Set(commonItems)];
};