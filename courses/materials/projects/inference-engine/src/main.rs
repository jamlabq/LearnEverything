fn score(input: [f32; 2], weights: [f32; 2]) -> f32{
    input[0] * weights[0] + input[1] * weights[1]
}
fn main() {
    let a : [f32;2]= [5.0,1.0];
    let b : [f32;2]= [2.0,4.0];
    let input :[f32;2] = [1.0,0.0];
    let  a1 = score(input,a);
    let  a2 = score(input,b);
    println!("a1 = {a1} a2 = {a2}");
    if a1 > a2 {
        println!("world");
    }else if a1 < a2 {
        println!("!");
    }else {
        println!("same");
    }
    let input:[f32;2] = [0.0,1.0];
    let  a1 = score(input,a);
    let  a2 = score(input,b);
    println!("a1 = {a1} a2 = {a2}\n");
    if a1 > a2 {
        println!("world");
    }else if a1 < a2{
        println!("!");
    }else {
        println!("same");
    }
    let input: [f32;2] = [1.0,1.0];
    let  a1 = score(input,a);
    let  a2 = score(input,b);
    println!("a1 = {a1} a2 = {a2}\n");
    if a1 > a2 {
        println!("world");
    }else if a1 < a2 {
        println!("!");
    }else {
        println!("same");
    }
    let b : [f32;2]= [2.0,4.5];
    let  a1 = score(input,a);
    let  a2 = score(input,b);
    println!("a1 = {a1} a2 = {a2}\n");
    if a1 > a2 {
        println!("world");
    }else if a1 < a2 {
        println!("!");
    }else {
        println!("same");
    }
}
