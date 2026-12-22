const W1: [f32; 6] = [4.0, 3.0, 100.0, 1.0, 4.0, 1.0];
// 两课共用第一层。第二层从给一个结果打分，变为给每个候选打分。
const SCORE_W2: [f32; 2] = [1.4, 3.0];
const WORD_W2: [f32; 8] = [0.2, 0.0, 0.6, 0.0, 0.4, 1.5, 0.0, 2.0];
const INPUTS: [[f32; 3]; 3] = [[2.0, -1.0, 0.0], [1.0, 0.0, 0.0], [-2.0, 1.0, 0.0]];
const VOCAB: [&str; 4] = ["今天", "天气", "很好", "结束"];
const END: usize = 3;

fn dot(input: &[f32], weights: &[f32]) -> Result<f32, &'static str> {
    if input.len() != weights.len() {
        return Err("输入和权重的长度必须一致");
    }
    Ok(input.iter().zip(weights).map(|(x, w)| x * w).sum())
}

fn matvec(input: &[f32], weights: &[f32], cols: usize) -> Result<Vec<f32>, &'static str> {
    if cols == 0 || input.len() != cols {
        return Err("输入长度必须等于正列数");
    }
    if weights.len() % cols != 0 {
        return Err("权重数量必须是列数的整数倍");
    }
    weights
        .chunks_exact(cols)
        .map(|row| dot(input, row))
        .collect()
}

fn relu(input: &[f32]) -> Vec<f32> {
    input.iter().map(|&value| value.max(0.0)).collect()
}

fn softmax(logits: &[f32]) -> Vec<f32> {
    let max = logits.iter().copied().fold(f32::NEG_INFINITY, f32::max);
    let exp: Vec<f32> = logits.iter().map(|&value| (value - max).exp()).collect();
    let total: f32 = exp.iter().sum();
    exp.into_iter().map(|value| value / total).collect()
}

fn argmax(values: &[f32]) -> usize {
    let mut best = 0;
    for i in 1..values.len() {
        if values[i] > values[best] {
            best = i;
        }
    }
    best
}

fn compare(input: &[f32]) -> Result<(), &'static str> {
    let r1 = matvec(input, &W1, 3)?;
    let r2 = matvec(&r1, &SCORE_W2, 2)?;
    let r3 = relu(&r1);
    let r4 = matvec(&r3, &SCORE_W2, 2)?;
    println!("输入 {input:?}：激活前 {r1:?}，直接输出 {r2:?}，激活后 {r3:?}，再输出 {r4:?}");
    Ok(())
}

fn generate(start: usize, max_steps: usize) -> Result<String, &'static str> {
    if start >= INPUTS.len() || max_steps == 0 {
        return Err("起始词编号或步数上限无效");
    }
    let mut token = start;
    let mut output = String::new();
    output.push_str(VOCAB[token]);
    for _ in 0..max_steps {
        let input = &INPUTS[token];
        let h = relu(&matvec(input, &W1, 3)?);
        let scores = matvec(&h, &WORD_W2, 2)?;
        let next = argmax(&scores);
        println!("{} {input:?} → {h:?} → {scores:?}", VOCAB[token]);
        println!(
            "概率 {:.3?}，选择 {next}：{}",
            softmax(&scores),
            VOCAB[next]
        );
        if next == END {
            return Ok(output);
        }
        output.push_str(VOCAB[next]);
        token = next;
    }
    println!("已达到步数上限");
    Ok(output)
}

fn main() -> Result<(), &'static str> {
    println!("第一课：同一层，比较两条路径");
    compare(&INPUTS[0])?;
    compare(&INPUTS[2])?;
    println!("第二课：四个候选，逐步选词");
    println!("逐步输出 = {}", generate(0, 8)?);
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn opposite_inputs_and_shape_errors() {
        for (x, direct, activated) in [(INPUTS[0], 1., 7.), (INPUTS[2], -1., 6.)] {
            let h = matvec(&x, &W1, 3).unwrap();
            assert_eq!(matvec(&h, &SCORE_W2, 2).unwrap(), [direct]);
            assert_eq!(matvec(&relu(&h), &SCORE_W2, 2).unwrap(), [activated]);
        }
        assert!(matvec(&[0.; 6], &W1, 3).is_err());
        assert!(matvec(&[1., 2.], &[], 3).is_err());
    }

    #[test]
    fn probabilities_do_not_depend_on_a_common_offset() {
        let p = softmax(&[1001., 1003., 1002., 1000.]);
        assert_eq!(p, softmax(&[1., 3., 2., 0.]));
        assert!((p.iter().sum::<f32>() - 1.).abs() < 1e-6);
        assert!((p[1] - 0.6439143).abs() < 1e-6);
        assert_eq!(argmax(&[1., 3., 3., 0.]), 1);
    }

    #[test]
    fn scores_match_all_three_worked_examples() {
        let expected = [[1., 3., 2., 0.], [0.8, 2.4, 3.1, 2.], [0., 0., 3., 4.]];
        for (input, row) in INPUTS.iter().zip(expected) {
            let hidden = relu(&matvec(input, &W1, 3).unwrap());
            let actual = matvec(&hidden, &WORD_W2, 2).unwrap();
            assert_eq!(actual.len(), row.len());
            for (score, target) in actual.iter().zip(row) {
                assert!((score - target).abs() < 1e-6);
            }
        }
    }

    #[test]
    fn generation_stops_on_end_or_limit() {
        assert!(generate(END, 1).is_err());
        assert_eq!(generate(0, 8).unwrap(), "今天天气很好");
        assert_eq!(generate(1, 8).unwrap(), "天气很好");
        assert_eq!(generate(0, 1).unwrap(), "今天天气");
    }
}
