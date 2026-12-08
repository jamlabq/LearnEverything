fn dot(input: &[f32], weights: &[f32]) -> Result<f32, &'static str>{
    if input.len() == 0 && weights.len() == 0{
        return Ok(0.0);
    }
    if input.len() != weights.len() {
        return Err("err");
    }
    let mut total = 0.0;
    for (x, w) in input.iter().zip(weights) {
        total += x * w;
    }
    Ok(total)
}
fn main() {
    let input = [2.0_f32, -1.0, 0.0];
    let weights = [4.0_f32, 3.0, 100.0];
    //let row: &[f32] = &weights[..2];

    let total = dot(&input, &weights).unwrap();
    println!("{total}");
}
