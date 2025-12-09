import { readFileSync } from "fs";

const input = readFileSync("./test.txt", "utf8");

const list = input.split("\n");

let starting_point = 50;
const minimum = 0;
const maximum = 99;

const zero_list = [ ]
for (let i - 0 ; i < list.length; i++) {
    if (list[i][0] == "L") {
        starting_point -= parseInt(list[i][1]);

        if (starting_point < minimum) {
            const quotient = starting_point / 100;
            starting_point = starting_point % 100;
            zero_list.push(quotient);
        }

        if (starting_point == 0) {
            zero_list.push(starting_point);
        }

        if (starting_point > maximum) {
            const quotient = starting_point / 100;
            starting_point = starting_point % 100;
            zero_list.push(quotient);
        }

        if (starting_point == 0) {
            zero_list.push(starting_point);
        }
    } else if (list[i][0] == "R") {
            
}
}
