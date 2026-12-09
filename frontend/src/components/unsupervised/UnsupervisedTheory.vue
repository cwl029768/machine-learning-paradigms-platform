<template>
  <TheorySection
    eyebrow="ALGORITHM PRIMER · UNSUPERVISED LEARNING"
    title="没有标签，也能发现结构"
    lead="无监督学习只拿到特征，不拿到真实品种。K-Means 用“样本离哪个中心更近”来分组，再不断把中心移动到簇内平均位置；K 不是模型自动学出来的，而是使用者指定的超参数。"
    tag="THEORY 02"
    accent="cyan"
  >
    <div class="theory-layout">
      <div class="theory-narrative">
        <article class="theory-idea">
          <span class="theory-index">01</span>
          <div>
            <h3>无监督学习：只看特征，不看答案</h3>
            <p>
              监督学习有真实标签，无监督学习没有。模型只能根据四个特征的相似性，把“长得像”的样本放在一起。
              因此 K-Means 找到的是数据结构，不是真实品种；簇编号也不等于 setosa / versicolor / virginica。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">02</span>
          <div>
            <h3>K-Means 的循环：先分配，再更新</h3>
            <p>
              先选 K 个初始中心；每个样本归到最近的中心，形成 K 个簇；再把每个中心移动到簇内样本的均值；
              重复“分配—更新”，直到中心基本不再移动，或达到迭代上限。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">03</span>
          <div>
            <h3>欧氏距离：用直线距离衡量“像不像”</h3>
            <p>
              四个特征先标准化，再计算样本到每个中心的欧氏距离。距离越小，说明样本和这个中心越接近。
              中心不是某一条真实样本，而是簇内所有样本在特征空间中的平均位置。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">04</span>
          <div>
            <h3>PCA 只是“投影”，不是聚类本身</h3>
            <p>
              K-Means 在标准化后的四维特征上工作；PCA 只负责把四维结果投影到二维平面，方便在页面上观察。
              二维图上的远近是投影后的近似，不能代替四维空间里的真实距离。
            </p>
          </div>
        </article>
      </div>

      <aside class="theory-side">
        <div class="theory-formula-card">
          <p class="theory-formula-label">EUCLIDEAN DISTANCE · 欧氏距离</p>
          <div class="theory-formula">
            d(x, μ<sub>k</sub>) = √( Σ<sub>j</sub> (x<sub>j</sub> − μ<sub>kj</sub>)<sup>2</sup> )
          </div>
          <p class="theory-formula-note">
            x 是样本，μk 是第 k 个中心；对四个标准化特征分别求差、平方、求和，再开方。
          </p>
        </div>

        <div class="theory-formula-card">
          <p class="theory-formula-label">ASSIGN &amp; UPDATE · 分配与更新</p>
          <div class="theory-formula">
            c<sub>i</sub> = argmin<sub>k</sub> d(x<sub>i</sub>, μ<sub>k</sub>)<br />
            μ<sub>k</sub> = (1 / |C<sub>k</sub>|) Σ<sub>x<sub>i</sub>∈C<sub>k</sub></sub> x<sub>i</sub>
          </div>
          <p class="theory-formula-note">
            第一行把样本分配给最近中心；第二行把中心更新为簇内均值。两步交替执行。
          </p>
        </div>

        <div class="cluster-card">
          <div class="cluster-head">
            <div>
              <p class="theory-formula-label cluster-label">CENTERS &amp; ASSIGNMENT</p>
              <p class="cluster-title">样本归到最近的中心</p>
            </div>
            <span class="cluster-legend"><i class="legend-dot a" />簇 A <i class="legend-dot b" />簇 B</span>
          </div>

          <svg
            class="cluster-svg"
            viewBox="0 0 360 230"
            role="img"
            aria-label="两个簇的样本围绕各自聚类中心，虚线表示样本到中心的距离"
          >
            <title>K-Means 聚类中心与样本归属示意</title>
            <g class="cluster-grid">
              <line x1="30" y1="50" x2="330" y2="50" />
              <line x1="30" y1="100" x2="330" y2="100" />
              <line x1="30" y1="150" x2="330" y2="150" />
              <line x1="30" y1="200" x2="330" y2="200" />
              <line x1="90" y1="25" x2="90" y2="210" />
              <line x1="165" y1="25" x2="165" y2="210" />
              <line x1="240" y1="25" x2="240" y2="210" />
              <line x1="315" y1="25" x2="315" y2="210" />
            </g>

            <g class="distance-lines">
              <line x1="115" y1="95" x2="85" y2="70" />
              <line x1="115" y1="95" x2="140" y2="110" />
              <line x1="115" y1="95" x2="95" y2="60" />
              <line x1="258" y1="143" x2="220" y2="120" />
              <line x1="258" y1="143" x2="285" y2="155" />
              <line x1="258" y1="143" x2="300" y2="135" />
            </g>

            <g class="dots-a">
              <circle cx="85" cy="70" r="5" />
              <circle cx="100" cy="105" r="5" />
              <circle cx="125" cy="75" r="5" />
              <circle cx="140" cy="110" r="5" />
              <circle cx="70" cy="100" r="5" />
              <circle cx="150" cy="65" r="5" />
              <circle cx="110" cy="125" r="5" />
              <circle cx="95" cy="60" r="5" />
              <circle cx="130" cy="132" r="5" />
              <circle cx="155" cy="95" r="5" />
            </g>

            <g class="dots-b">
              <circle cx="220" cy="120" r="5" />
              <circle cx="240" cy="160" r="5" />
              <circle cx="270" cy="125" r="5" />
              <circle cx="285" cy="155" r="5" />
              <circle cx="230" cy="100" r="5" />
              <circle cx="265" cy="175" r="5" />
              <circle cx="300" cy="135" r="5" />
              <circle cx="245" cy="185" r="5" />
              <circle cx="215" cy="150" r="5" />
              <circle cx="275" cy="95" r="5" />
              <circle cx="310" cy="120" r="5" />
            </g>

            <g class="centers">
              <path d="M115 84 L126 95 L115 106 L104 95 Z" />
              <path d="M258 132 L269 143 L258 154 L247 143 Z" />
              <circle cx="115" cy="95" r="2.5" />
              <circle cx="258" cy="143" r="2.5" />
            </g>

            <text x="115" y="118" text-anchor="middle" class="center-label">μ₁</text>
            <text x="258" y="166" text-anchor="middle" class="center-label">μ₂</text>
            <text x="141" y="84" class="distance-label">d(x, μ₁)</text>
          </svg>

          <p class="cluster-note">
            菱形是聚类中心，圆点是样本；每个样本被分配给距离最近的中心。中心在迭代中不断移动到簇的均值位置。
          </p>
        </div>
      </aside>
    </div>

    <div>
      <div class="theory-section-title">K 值会怎样改变聚类结果？</div>
      <div class="theory-mini-grid">
        <div class="theory-mini-card k-card">
          <span class="k-badge">K 太小</span>
          <h4>欠分割</h4>
          <p>不同的结构被合并到一起，簇内差异变大，可能把本应分开的样本放进同一个簇。</p>
        </div>
        <div class="theory-mini-card k-card">
          <span class="k-badge good">K 合适</span>
          <h4>结构清晰</h4>
          <p>簇内较紧、簇间较远，轮廓系数通常更高，聚类结果也更符合数据本身的结构。</p>
        </div>
        <div class="theory-mini-card k-card">
          <span class="k-badge high">K 太大</span>
          <h4>过分割</h4>
          <p>一个自然的簇被拆成多个小簇，轮廓系数可能下降；簇很多也不代表模型更好。</p>
        </div>
      </div>
    </div>

    <div class="theory-lower-grid">
      <div class="theory-mini-card silhouette-card">
        <div class="theory-section-title">轮廓系数：簇内紧不紧，簇间远不远</div>
        <span class="theory-inline-formula">
          s(i) = (b(i) − a(i)) / max(a(i), b(i))
        </span>
        <p>
          a(i) 是样本 i 到同簇其他点的平均距离，b(i) 是它到最近其他簇的平均距离。
          整体轮廓系数是所有样本 s(i) 的平均，范围是 −1 到 1。
        </p>
        <div class="silhouette-scale">
          <span>−1 · 可能分错</span>
          <span>0 · 簇有重叠</span>
          <span>1 · 簇内紧、簇间远</span>
        </div>
        <p class="silhouette-note">
          本页一次实测：K=3 时轮廓系数 0.4599，K=5 时变为 0.3459。
          这说明 K 变大不一定更好；实际选择还要结合数据背景和业务解释。
        </p>
      </div>

      <div class="theory-callout cluster-callout">
        <span>i</span>
        <p>
          <strong>重要提醒：</strong>
          轮廓系数衡量的是几何上的簇内紧密度和簇间分离度，不是分类准确率；
          K-Means 也没有使用真实品种标签。PCA 二维图只帮助观察，真正的聚类在四维标准化特征空间中完成。
        </p>
      </div>
    </div>
  </TheorySection>
</template>

<script setup>
import TheorySection from '../common/TheorySection.vue'
</script>

<style scoped>
.cluster-card {
  padding: 16px 17px 14px;
  border: 1px solid rgba(8, 145, 178, 0.14);
  border-radius: var(--radius-md);
  background:
    radial-gradient(220px 140px at 100% 0%, rgba(8, 145, 178, 0.08), transparent 70%),
    var(--surface);
}

.cluster-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
}

.cluster-label {
  color: var(--cyan);
}

.cluster-title {
  margin-top: 4px;
  color: var(--ink-soft);
  font-size: 12px;
  font-weight: 800;
}

.cluster-legend {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  flex-shrink: 0;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 8px;
}

.legend-dot {
  display: inline-block;
  width: 6px;
  height: 6px;
  border-radius: 50%;
}

.legend-dot.a {
  background: #2563eb;
}

.legend-dot.b {
  background: #0891b2;
}

.cluster-svg {
  width: 100%;
  height: auto;
  margin-top: 2px;
}

.cluster-grid line {
  stroke: #e2e8f0;
  stroke-width: 1;
  stroke-dasharray: 3 7;
}

.distance-lines line {
  stroke: #94a3b8;
  stroke-width: 1;
  stroke-dasharray: 3 4;
}

.dots-a circle {
  fill: #2563eb;
  fill-opacity: 0.8;
}

.dots-b circle {
  fill: #0891b2;
  fill-opacity: 0.8;
}

.centers path {
  fill: #0b1220;
  stroke: #ffffff;
  stroke-width: 2;
}

.centers circle {
  fill: #7dd3fc;
}

.center-label {
  fill: #0f172a;
  font-family: var(--font-mono);
  font-size: 9px;
  font-weight: 700;
}

.distance-label {
  fill: #64748b;
  font-family: var(--font-mono);
  font-size: 8px;
}

.cluster-note {
  margin-top: 2px;
  color: var(--muted);
  font-size: 10px;
  line-height: 1.65;
}

.k-card {
  border-top: 3px solid rgba(8, 145, 178, 0.3);
}

.k-badge {
  display: inline-flex;
  padding: 3px 7px;
  border-radius: 999px;
  color: var(--warning);
  background: var(--warning-soft);
  font-family: var(--font-mono);
  font-size: 8px;
  font-weight: 700;
}

.k-badge.good {
  color: var(--success);
  background: var(--success-soft);
}

.k-badge.high {
  color: var(--violet);
  background: var(--violet-soft);
}

.k-card h4 {
  margin-top: 7px;
}

.theory-lower-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: 12px;
  align-items: stretch;
}

.silhouette-card {
  background:
    radial-gradient(220px 120px at 100% 0%, rgba(8, 145, 178, 0.07), transparent 70%),
    var(--surface);
}

.silhouette-card .theory-inline-formula {
  display: block;
  margin-top: 10px;
  color: var(--cyan);
  font-size: 14px;
}

.silhouette-card p {
  margin-top: 7px;
}

.silhouette-scale {
  display: flex;
  justify-content: space-between;
  gap: 8px;
  margin-top: 10px;
  padding-top: 9px;
  border-top: 1px dashed var(--line);
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 8px;
}

.silhouette-note {
  color: var(--muted) !important;
}

.cluster-callout {
  align-items: center;
  height: 100%;
}

@media (max-width: 860px) {
  .theory-lower-grid {
    grid-template-columns: 1fr;
  }

  .cluster-callout {
    align-items: flex-start;
  }
}

@media (max-width: 440px) {
  .cluster-head {
    flex-direction: column;
  }

  .silhouette-scale {
    flex-direction: column;
    gap: 4px;
  }
}
</style>
