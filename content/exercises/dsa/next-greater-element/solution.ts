export function nextGreaterElement(nums1: number[], nums2: number[]): number[] {
  const nextGreater = new Map<number, number>();
  const waiting: number[] = [];
  for (const num of nums2) {
    while (waiting.length > 0 && waiting[waiting.length - 1] < num) {
      nextGreater.set(waiting[waiting.length - 1], num);
      waiting.pop();
    }
    waiting.push(num);
  }
  return nums1.map((num) => nextGreater.get(num) ?? -1);
}
