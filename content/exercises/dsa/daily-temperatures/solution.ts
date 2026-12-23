export function dailyTemperatures(temperatures: number[]): number[] {
  const answer = new Array<number>(temperatures.length).fill(0);
  const waiting: number[] = [];
  for (let day = 0; day < temperatures.length; day++) {
    while (
      waiting.length > 0 &&
      temperatures[waiting[waiting.length - 1]] < temperatures[day]
    ) {
      const earlier = waiting[waiting.length - 1];
      waiting.pop();
      answer[earlier] = day - earlier;
    }
    waiting.push(day);
  }
  return answer;
}
