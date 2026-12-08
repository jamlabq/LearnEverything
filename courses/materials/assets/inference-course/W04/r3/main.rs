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
fn matvec(input: &[f32], weights: &[f32], cols: usize) -> Vec<f32> {
    let mut result = Vec::new();
    for row in weights.chunks_exact(cols) {
        result.push(dot(input, row).unwrap());
    }
    result
}

fn main() {
    let input = [2.0_f32, -1.0, 0.0];
    let weights = [4.0, 3.0, 100.0, 1.0, 4.0, 1.0];
    println!("{:?}", matvec(&input, &weights, 3));
}
