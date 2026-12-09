<template>
  <TheorySection
    eyebrow="ALGORITHM PRIMER · REINFORCEMENT LEARNING"
    title="在试错中，学会选择"
    lead="强化学习没有现成的“正确答案”，只有环境给出的奖励。智能体在 GridWorld 中执行动作，观察下一个状态和奖励，再用 Q-Learning 不断修正每个“状态—动作”的价值，最终学会一条高回报路径。"
    tag="THEORY 03"
    accent="violet"
  >
    <div class="rl-elements">
      <div class="rl-element">
        <span class="rl-code">AG</span>
        <h4>Agent 智能体</h4>
        <p>做决策的“玩家”，在每一步选择一个动作。</p>
      </div>
      <div class="rl-element">
        <span class="rl-code">EV</span>
        <h4>Environment 环境</h4>
        <p>10×10 GridWorld，包含障碍、起点和终点。</p>
      </div>
      <div class="rl-element">
        <span class="rl-code">ST</span>
        <h4>State 状态</h4>
        <p>智能体当前的位置；100 个格子对应 100 个状态。</p>
      </div>
      <div class="rl-element">
        <span class="rl-code">AC</span>
        <h4>Action 动作</h4>
        <p>上、右、下、左四个动作，共 4 种选择。</p>
      </div>
      <div class="rl-element">
        <span class="rl-code">RW</span>
        <h4>Reward 奖励</h4>
        <p>普通步 −1，撞墙 −5，到达终点 +100。</p>
      </div>
    </div>

    <div class="theory-layout">
      <div class="theory-narrative">
        <article class="theory-idea">
          <span class="theory-index">01</span>
          <div>
            <h3>Q-Learning：给每个“状态—动作”打分</h3>
            <p>
              Q(s, a) 表示“在状态 s 选择动作 a 后，未来可能拿到的折扣回报”。
              本页的 Q 表有 100 个状态 × 4 个动作；训练得越充分，Q 值越能区分好动作和坏动作。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">02</span>
          <div>
            <h3>用“下一步的估计”修正“当前估计”</h3>
            <p>
              智能体走一步后得到奖励 r 和下一个状态 s′。它用
              <span class="theory-inline-formula">r + γ max<sub>a′</sub> Q(s′, a′)</span>
              作为 TD 目标，把当前 Q(s, a) 往目标方向移动一小步。方括号里的差值就是 TD 误差。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">03</span>
          <div>
            <h3>ε-greedy：什么时候探索，什么时候利用</h3>
            <p>
              以 1 − ε 的概率选择当前 Q 值最高的动作，利用已有经验；
              以 ε 的概率随机选一个动作，探索还没试过的路。默认 ε=0.20，意味着大约 20% 的动作是随机探索。
            </p>
          </div>
        </article>

        <article class="theory-idea">
          <span class="theory-index">04</span>
          <div>
            <h3>一个 episode：从起点走到终点或超时</h3>
            <p>
              每次从起点出发，最多走 200 步；到达终点或超时，这一轮结束。
              重复很多轮后，Q 表逐渐积累经验。最后关闭探索，每一步选 Q 值最高的动作，就得到最终路径。
            </p>
          </div>
        </article>
      </div>

      <aside class="theory-side">
        <div class="rl-loop-card">
          <div class="rl-loop-head">
            <p class="theory-formula-label violet-label">AGENT–ENVIRONMENT LOOP</p>
            <span class="rl-loop-badge">反复试错</span>
          </div>

          <div class="rl-loop-grid">
            <div class="rl-node agent">
              <span>AGENT</span>
              <strong>智能体</strong>
              <p>选择动作 a</p>
            </div>
            <div class="rl-arrow">
              <span>动作</span>
              <b>→</b>
            </div>
            <div class="rl-node env">
              <span>ENVIRONMENT</span>
              <strong>GridWorld</strong>
              <p>执行动作</p>
            </div>
          </div>

          <div class="rl-feedback">
            <b>←</b>
            <span>状态 s′ · 奖励 r</span>
          </div>

          <p class="rl-loop-note">
            智能体不是一次就学会，而是在“动作 → 新状态 → 奖励 → 更新 Q”的循环中逐渐变聪明。
          </p>
        </div>

        <div class="theory-formula-card">
          <p class="theory-formula-label">Q-LEARNING UPDATE · 时序差分更新</p>
          <div class="theory-formula">
            Q(s, a) ← Q(s, a) + α [<br />
            &nbsp;&nbsp;r + γ max<sub>a′</sub> Q(s′, a′) − Q(s, a)<br />
            ]
          </div>
          <p class="theory-formula-note">
            α 控制每次更新走多远，γ 控制未来奖励的权重。
            目标值 r + γ max Q(s′, a′) 是“这一步奖励 + 下一步的最好估计”。
          </p>
        </div>
      </aside>
    </div>

    <div>
      <div class="theory-section-title">三个参数分别在控制什么？</div>
      <div class="theory-mini-grid param-grid">
        <div class="theory-mini-card param-card">
          <span class="param-symbol alpha">α</span>
          <h4>学习率 Learning rate</h4>
          <p>新经验覆盖旧 Q 值的比例。太小学习慢，太大容易震荡；本页默认 0.10。</p>
          <span class="param-range">范围 0.01 – 1.00</span>
        </div>
        <div class="theory-mini-card param-card">
          <span class="param-symbol gamma">γ</span>
          <h4>折扣因子 Discount factor</h4>
          <p>未来奖励折算到今天的权重。越接近 1，越重视长期回报；本页默认 0.950。</p>
          <span class="param-range">范围 0.500 – 0.999</span>
        </div>
        <div class="theory-mini-card param-card">
          <span class="param-symbol epsilon">ε</span>
          <h4>探索率 Exploration rate</h4>
          <p>随机尝试新动作的概率。越高越爱探索，越低越依赖已有经验；本页默认 0.20。</p>
          <span class="param-range">范围 0.00 – 1.00</span>
        </div>
      </div>
    </div>

    <div class="rl-learning-strip">
      <div class="rl-strip-title">
        <span class="theory-section-title">从随机尝试到最优路径</span>
        <span class="mono">1500 episodes · max 200 steps</span>
      </div>
      <div class="rl-steps">
        <div class="rl-step">
          <span>01</span>
          <h4>尝试</h4>
          <p>以 ε 概率随机走，积累不同状态—动作的经验。</p>
        </div>
        <div class="rl-step">
          <span>02</span>
          <h4>收奖励</h4>
          <p>普通步 −1、撞墙 −5、到终点 +100。</p>
        </div>
        <div class="rl-step">
          <span>03</span>
          <h4>更新 Q</h4>
          <p>用 TD 目标修正当前 Q 值，让好动作越来越突出。</p>
        </div>
        <div class="rl-step">
          <span>04</span>
          <h4>利用</h4>
          <p>训练后每步选 max Q，得到最终贪心路径。</p>
        </div>
      </div>
    </div>

    <div class="theory-callout">
      <span>i</span>
      <p>
        <strong>和前面的模型有什么不同？</strong>
        监督学习有标签，无监督学习没有标签但有固定数据；强化学习连“下一步对不对”都不会立刻知道，
        只能通过奖励和长期回报慢慢学习。因此 Q-Learning 的关键不是一次预测，而是许多次尝试后的策略改进。
      </p>
    </div>
  </TheorySection>
</template>

<script setup>
import TheorySection from '../common/TheorySection.vue'
</script>

<style scoped>
.rl-elements {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 9px;
}

.rl-element {
  padding: 12px 12px 11px;
  border: 1px solid rgba(124, 58, 237, 0.13);
  border-radius: var(--radius-sm);
  background:
    linear-gradient(145deg, rgba(245, 243, 255, 0.8), rgba(255, 255, 255, 0.95)),
    var(--surface);
}

.rl-code {
  display: grid;
  place-items: center;
  width: 22px;
  height: 22px;
  border-radius: 7px;
  color: var(--violet);
  background: var(--violet-soft);
  font-family: var(--font-mono);
  font-size: 9px;
  font-weight: 800;
}

.rl-element h4 {
  margin-top: 8px;
  color: var(--ink-soft);
  font-size: 11px;
  font-weight: 800;
}

.rl-element p {
  margin-top: 5px;
  color: var(--muted);
  font-size: 10px;
  line-height: 1.65;
}

.rl-loop-card {
  padding: 16px 17px 14px;
  border: 1px solid rgba(124, 58, 237, 0.14);
  border-radius: var(--radius-md);
  background:
    radial-gradient(220px 140px at 100% 0%, rgba(124, 58, 237, 0.08), transparent 70%),
    var(--surface);
}

.rl-loop-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 10px;
}

.violet-label {
  color: var(--violet);
}

.rl-loop-badge {
  flex-shrink: 0;
  padding: 3px 7px;
  border-radius: 999px;
  color: var(--violet);
  background: var(--violet-soft);
  font-family: var(--font-mono);
  font-size: 8px;
  font-weight: 700;
}

.rl-loop-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 54px minmax(0, 1fr);
  align-items: center;
  gap: 7px;
  margin-top: 14px;
}

.rl-node {
  padding: 11px 10px;
  border-radius: var(--radius-sm);
  text-align: center;
}

.rl-node.agent {
  border: 1px solid rgba(37, 99, 235, 0.18);
  background: var(--primary-soft);
}

.rl-node.env {
  border: 1px solid rgba(8, 145, 178, 0.18);
  background: var(--cyan-soft);
}

.rl-node span {
  display: block;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 7px;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.rl-node strong {
  display: block;
  margin-top: 4px;
  color: var(--ink-soft);
  font-size: 12px;
}

.rl-node p {
  margin-top: 3px;
  color: var(--muted);
  font-size: 9px;
}

.rl-arrow {
  display: flex;
  align-items: center;
  flex-direction: column;
  gap: 2px;
  color: var(--muted-light);
  font-size: 8px;
}

.rl-arrow b {
  color: var(--theory-accent);
  font-size: 17px;
  line-height: 1;
}

.rl-feedback {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  margin-top: 8px;
  padding-top: 8px;
  border-top: 1px dashed var(--line);
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 9px;
}

.rl-feedback b {
  color: var(--cyan);
  font-size: 15px;
}

.rl-loop-note {
  margin-top: 8px;
  color: var(--muted);
  font-size: 10px;
  line-height: 1.7;
}

.param-grid {
  align-items: stretch;
}

.param-card {
  position: relative;
  padding-top: 15px;
}

.param-symbol {
  display: grid;
  place-items: center;
  width: 25px;
  height: 25px;
  border-radius: 8px;
  font-family: var(--font-mono);
  font-size: 14px;
  font-weight: 800;
}

.param-symbol.alpha {
  color: var(--primary);
  background: var(--primary-soft);
}

.param-symbol.gamma {
  color: var(--cyan);
  background: var(--cyan-soft);
}

.param-symbol.epsilon {
  color: var(--violet);
  background: var(--violet-soft);
}

.param-card h4 {
  margin-top: 7px;
}

.param-range {
  display: block;
  margin-top: 8px;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 8px;
}

.rl-learning-strip {
  padding: 15px 16px;
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  background: var(--surface-muted);
}

.rl-strip-title {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.rl-strip-title > .mono {
  color: var(--muted-light);
  font-size: 8px;
}

.rl-steps {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 9px;
  margin-top: 12px;
}

.rl-step {
  padding: 10px 11px;
  border-left: 2px solid rgba(124, 58, 237, 0.25);
  background: var(--surface);
}

.rl-step > span {
  color: var(--violet);
  font-family: var(--font-mono);
  font-size: 8px;
  font-weight: 700;
}

.rl-step h4 {
  margin-top: 4px;
  color: var(--ink-soft);
  font-size: 10px;
  font-weight: 800;
}

.rl-step p {
  margin-top: 4px;
  color: var(--muted);
  font-size: 9.5px;
  line-height: 1.65;
}

@media (max-width: 1080px) {
  .rl-elements {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }

  .rl-elements > :last-child {
    grid-column: span 1;
  }
}

@media (max-width: 860px) {
  .rl-steps {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 720px) {
  .rl-elements {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 480px) {
  .rl-elements {
    grid-template-columns: 1fr;
  }

  .rl-steps {
    grid-template-columns: 1fr;
  }

  .rl-strip-title {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
