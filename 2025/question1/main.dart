import 'dart:io';

void main() {
  var input = File("./test.txt").readAsLinesSync();
  var list = input.toList();

  int starting_point = 50;
  int minimum = 0;
  int maximum = 99;

  List<int> zero_list = [];
  for (var i = 0; i < list.length; i++) {
    if (list[i][0] == "L") {
      starting_point -= int.parse(list[i][1]);
      if (starting_point < minimum) {
        var quotient = starting_point ~/ 100;
        starting_point = starting_point % 100;
        zero_list.add(quotient);
      }
      if (starting_point == 0) {
        zero_list.add(starting_point);
      }
      if (starting_point > maximum) {
        var quotient = starting_point ~/ 100;
        starting_point = starting_point % 100;
        zero_list.add(quotient);
      }
      if (starting_point == 0) {
        zero_list.add(starting_point);
      }
    } else if (list[i][0] == "R") {}
  }
  print(zero_list);
}
