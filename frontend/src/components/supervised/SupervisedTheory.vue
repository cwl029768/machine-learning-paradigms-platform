<template>
  <TheorySection
    eyebrow="ALGORITHM PRIMER · SUPERVISED LEARNING"
    title="先看答案，再学规律"
    lead="监督学习不是把分类规则写死，而是让模型从“输入特征 + 正确答案”的样本中学习。Iris 的 150 条样本被分为 120 条训练集和 30 条测试集；模型只从训练集学习，再用测试集评价。"
    tag="THEORY 01"
    accent="blue"
  >
    <div class="theory-layout">
      <div class="theory-narrative">
        <article class="theory-idea">
          <span class="theory-index">01</span>
          <div>
            <h3>监督学习：给模型看“题目 + 答案”</h3>
            <p>
              每条训练样本都有四个测量特征和一个真实品种标签。模型学习的是从特征到标签的映射；
              测试集不参与训练，只用来估计模型面对新样本时的表现。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">02</span>
          <div>
            <h3>Logistic Regression：先打分，再把分数变成概率</h3>
            <p>
              模型为每个类别计算一个线性分数 <span class="theory-inline-formula">z = w<sup>T</sup>x + b</span>，
              再用 Softmax 把三个分数转换成和为 1 的概率。训练过程就是调整权重，让正确类别的概率尽量大。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">03</span>
          <div>
            <h3>预测概率：模型对每个类别有多“偏向”</h3>
            <p>
              页面上的 96.9% 表示模型给 setosa 的概率，不是“96.9% 保证正确”。
              三类概率相加为 1，概率最大的类别就是最终预测结果。概率越高，模型越偏向该类别，但仍可能犯错。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">04</span>
          <div>
            <h3>标准化：让四个特征处在可比较的尺度</h3>
            <p>
              花萼长度和花瓣宽度的数值范围不同，StandardScaler 先把每个特征缩放到相近尺度，
              再交给 Logistic Regression。这样权重不会被量纲更大的特征单方面主导。
            </p>
          </div>
        </article>
      </div>

      <aside class="theory-side">
        <div class="theory-formula-card">
          <p class="theory-formula-label">LINEAR SCORE · 线性打分</p>
          <div class="theory-formula">
            z = w<sup>T</sup>x + b
          </div>
          <p class="theory-formula-note">
            x 是四个特征，w 是每个类别的权重，b 是偏置。三个类别各有一套参数。
          </p>
        </div>

        <div class="theory-formula-card">
          <p class="theory-formula-label">SOFTMAX · 三类概率</p>
          <div class="theory-formula">
            P(y=k | x) = e<sup>z<sub>k</sub></sup><br />
            &nbsp;&nbsp;&nbsp;&nbsp;/ Σ<sub>j=1…3</sub> e<sup>z<sub>j</sub></sup>
          </div>
          <p class="theory-formula-note">
            指数运算放大分数差异，再除以总和做归一化，因此三类概率都大于 0 且相加为 1
            （j 取 1、2、3）。训练时使用交叉熵损失，鼓励正确类别的概率变大。
          </p>
        </div>

        <div class="sigmoid-card">
          <div class="sigmoid-head">
            <div>
              <p class="theory-formula-label blue-label">SIGMOID · 二分类</p>
              <p class="sigmoid-formula theory-inline-formula">
                σ(z) = 1 / (1 + e<sup>−z</sup>)
              </p>
            </div>
            <span class="sigmoid-legend">P(y = 1)</span>
          </div>

          <svg
            class="sigmoid-svg"
            viewBox="0 0 360 200"
            role="img"
            aria-label="Sigmoid 曲线，z 大于 0 时概率大于 0.5，z 小于 0 时概率小于 0.5"
          >
            <title>Sigmoid 函数曲线</title>
            <line x1="36" y1="170" x2="330" y2="170" stroke="#cbd5e1" stroke-width="1" />
            <line x1="36" y1="24" x2="36" y2="170" stroke="#cbd5e1" stroke-width="1" />
            <line
              x1="36"
              y1="97"
              x2="330"
              y2="97"
              stroke="#94a3b8"
              stroke-width="1"
              stroke-dasharray="4 5"
            />
            <line
              x1="183"
              y1="24"
              x2="183"
              y2="170"
              stroke="#94a3b8"
              stroke-width="1"
              stroke-dasharray="4 5"
            />

            <polygon
              points="36,170 36,169.6 60.5,169 85,167.4 109.5,163.1 134,152.6 158.5,130.7 183,97 207.5,63.3 232,41.4 256.5,30.9 281,26.6 305.5,25 330,24.4 330,170"
              fill="rgba(37, 99, 235, 0.08)"
            />
            <polyline
              points="36,169.6 60.5,169 85,167.4 109.5,163.1 134,152.6 158.5,130.7 183,97 207.5,63.3 232,41.4 256.5,30.9 281,26.6 305.5,25 330,24.4"
              fill="none"
              stroke="#2563eb"
              stroke-width="2.6"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
            <circle cx="183" cy="97" r="4.5" fill="#2563eb" stroke="#ffffff" stroke-width="2" />

            <text x="348" y="174" text-anchor="end">z</text>
            <text x="20" y="30" text-anchor="middle">σ(z)</text>
            <text x="25" y="101" text-anchor="end">0.5</text>
            <text x="183" y="188" text-anchor="middle">0</text>
            <text x="40" y="188" text-anchor="middle">−6</text>
            <text x="326" y="188" text-anchor="middle">6</text>
            <text x="192" y="88" fill="#2563eb">决策边界</text>
          </svg>

          <p class="sigmoid-note">
            z &gt; 0 时概率大于 0.5，z &lt; 0 时概率小于 0.5。
            二分类用 Sigmoid；本页 Iris 是三分类，所以使用 Softmax。
          </p>
        </div>
      </aside>
    </div>

    <div>
      <div class="theory-section-title">四个评价指标分别在回答什么？</div>
      <div class="theory-metrics">
        <div class="theory-metric-card">
          <h4>准确率 Accuracy</h4>
          <span class="theory-inline-formula">(TP + TN) / N</span>
          <p>所有测试样本中，预测正确的比例。最直观，但在类别不平衡时可能掩盖问题。</p>
        </div>
        <div class="theory-metric-card">
          <h4>精确率 Precision</h4>
          <span class="theory-inline-formula">TP / (TP + FP)</span>
          <p>被模型预测为某类的样本里，真正属于该类的比例。关心“预测得准不准”。</p>
        </div>
        <div class="theory-metric-card">
          <h4>召回率 Recall</h4>
          <span class="theory-inline-formula">TP / (TP + FN)</span>
          <p>真实属于某类的样本里，被模型找出来的比例。关心“有没有漏掉”。</p>
        </div>
        <div class="theory-metric-card">
          <h4>F1-score</h4>
          <span class="theory-inline-formula">2PR / (P + R)</span>
          <p>精确率和召回率的调和平均，适合同时关注误报和漏报的场景。</p>
        </div>
      </div>
    </div>

    <div class="theory-callout">
      <span>i</span>
      <p>
        <strong>读图提示：</strong>
        混淆矩阵的对角线是预测正确的样本，非对角线是错分样本。Iris 三类使用“一对多”的方式计算每类
        Precision / Recall / F1，再取宏平均；准确率 93.3% 表示 30 条测试样本中有 28 条预测正确。
      </p>
    </div>
  </TheorySection>
</template>

<script setup>
import TheorySection from '../common/TheorySection.vue'
</script>

<style scoped>
.sigmoid-card {
  padding: 16px 17px 14px;
  border: 1px solid rgba(37, 99, 235, 0.14);
  border-radius: var(--radius-md);
  background:
    radial-gradient(220px 140px at 100% 0%, rgba(37, 99, 235, 0.08), transparent 70%),
    var(--surface);
}

.sigmoid-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
}

.blue-label {
  color: var(--primary);
}

.sigmoid-formula {
  margin-top: 5px;
  color: var(--ink);
  font-size: 15px;
  font-weight: 700;
}

.sigmoid-legend {
  flex-shrink: 0;
  padding: 3px 7px;
  border-radius: 999px;
  color: var(--muted);
  background: var(--surface-muted);
  font-family: var(--font-mono);
  font-size: 9px;
}

.sigmoid-svg {
  width: 100%;
  height: auto;
  margin-top: 4px;
}

.sigmoid-svg text {
  fill: var(--muted-light);
  font-family: var(--font-sans);
  font-size: 8px;
}

.sigmoid-note {
  margin-top: 2px;
  color: var(--muted);
  font-size: 10px;
  line-height: 1.65;
}
</style>
