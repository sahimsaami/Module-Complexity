// /**
//  * Calculate the sum and product of integers in a list
//  *
//  * Note: the "sum" is every number added together
//  * and the "product" is every number multiplied together
//  * so for example: [2, 3, 5] would return
//  * {
//  *   "sum": 10, // 2 + 3 + 5
//  *   "product": 30 // 2 * 3 * 5
//  * }
//  *
//  * Time Complexity:
//  * Space Complexity:
//  * Optimal Time Complexity:
//  *
//  * @param {Array<number>} numbers - Numbers to process
//  * @returns {Object} Object containing running total and product
//  */
// export function calculateSumAndProduct(numbers) {
//   let sum = 0;
//   for (const num of numbers) {
//     sum += num;
//   }

//   let product = 1;
//   for (const num of numbers) {
//     product *= num;
//   }

//   return {
//     sum: sum,
//     product: product,
//   };
// }

/**
 * Calculate the sum and product of integers in a list
 *
 * Note: the "sum" is every number added together
 * and the "product" is every number multiplied together
 * so for example: [2, 3, 5] would return
 * {
 * "sum": 10, // 2 + 3 + 5
 * "product": 30 // 2 * 3 * 5
 * }
 *
 * Time Complexity: O(n) - We iterate through the array exactly once.
 * Space Complexity: O(1) - We only store two primitive numbers regardless of input size.
 * Optimal Time Complexity: O(n) - We must examine each number at least once to find the sum and product.
 *
 * @param {Array<number>} numbers - Numbers to process
 * @returns {Object} Object containing running total and product
 */
export function calculateSumAndProduct(numbers) {
  // Handle empty array edge case based on test specifications (product should be 1)
  if (numbers.length === 0) {
    return { sum: 0, product: 1 };
  }

  let sum = 0;
  let product = 1;

  // By merging the two separate loops into one, we halve the CPU's array traversal overhead
  for (const num of numbers) {
    sum += num;
    product *= num;
  }

  return {
    sum: sum,
    product: product,
  };
}
