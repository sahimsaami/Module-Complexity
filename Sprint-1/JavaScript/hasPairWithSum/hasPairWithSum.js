/**
 * Find if there is a pair of numbers that sum to a given target value.
 *
 * Time Complexity: O(n) - We only iterate through the array once, and Set lookups take O(1) time.
 * Space Complexity: O(n) - In the worst case, we store all numbers in the Set.
 * Optimal Time Complexity: O(n) - A single pass is the fastest way to check for complements.
 *
 * @param {Array<number>} numbers - Array of numbers to search through
 * @param {number} target - Target sum to find
 * @returns {boolean} True if pair exists, false otherwise
 */
export function hasPairWithSum(numbers, target) {
  // A Set to store the numbers we have already seen
  const seenNumbers = new Set();

  for (const num of numbers) {
    const complement = target - num;

    // If the complement exists in our Set, we found a pair!
    if (seenNumbers.has(complement)) {
      return true;
    }

    // Otherwise, add the current number to the Set and keep moving
    seenNumbers.add(num);
  }

  return false;
}
