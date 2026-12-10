"""Private learning as a connected, source-audited thirty-card chapter."""
from math import exp, log, log1p, expm1, sqrt, tanh

SOURCES = {
    'L': 'Lecture 29–30 · Differentially Private Learning · typed notes, 8 PDF pages',
    'A': 'Lecture 26–27–28 · Approximate Differential Privacy · Gaussian and composition theorems',
    'S': 'Balle, Barthe and Gaboardi (2018), Privacy Amplification by Subsampling: Tight Analyses via Couplings and Divergences · Theorem 9, PDF p. 8 · https://proceedings.neurips.cc/paper_files/paper/2018/file/3b5020bb891119b9f5130f1fea9bd773-Paper.pdf',
    'CMS': 'Chaudhuri, Monteleoni and Sarwate (2011), Differentially Private Empirical Risk Minimization · objective-perturbation scope · https://www.jmlr.org/papers/volume12/chaudhuri11a/chaudhuri11a.pdf',
}
BOX_LABELS = {
    'population-risk': 'Population risk · Eq. (1), L p. 1',
    'empirical-risk': 'Empirical risk · Eq. (2), L p. 2',
    'erm': 'Empirical risk minimization · Eq. (3), L p. 2',
    'generalization-gap': 'Generalization gap · Eq. (4), L p. 2',
    'projected-gd': 'Algorithm 1 · Private Projected Gradient Descent · L p. 4',
    'dpsgd': 'Algorithm 2 · Differentially Private Stochastic Gradient Descent · L p. 6',
    'subsampling': 'Lemma 1 · Amplification by subsampling · L p. 6',
}
SOURCE_INTRO = r'''<p>This chapter develops the learning setup, the three noise placements, and the complete privacy argument for the fixed-size sampling version of DP-SGD in lectures 29–30. The source map tracks four formal learning definitions, both numbered algorithms, and the subsampling lemma. The squared-loss example is an original teaching example; it is not an additional exam question.</p>'''
SOURCE_CONTEXT = r'''<p>One record is one training example, and neighbors differ by replacement of at most one record. Sampling uses fresh, uniformly random fixed-size batches without replacement within a batch. Sample identities remain internal. This convention is retained when applying the amplification theorem and composing steps. The underlying sampler of a real implementation must match its accountant. Lecture p. 7 names Rényi DP and moment-based accounting; their full formulas are outside this source block, so the chapter explains the accountant’s role and assumptions without asserting an unsupported improved numerical bound. Core explanations and derivations are visible by default; the five labs evaluate their stated formulas rather than simulate a privacy proof.</p>'''
SOURCE_ISSUES = [
    r'Convexity does not imply a unique minimizer. The toy quadratic has a unique minimizer because its squared-distance coefficient is positive; a constant convex function supplies a counterexample to the broader claim.',
    r'Nonconvexity does not imply nonsmoothness. Smoothness controls how a gradient changes with parameters for a fixed example; it does not by itself bound gradient size or a change between different records.',
    r'The source cites CMS11 for Gaussian objective perturbation, but the original CMS11 mechanism uses a different, radial Laplace-type perturbation and additional assumptions. This chapter proves Gaussian objective perturbation only for its explicit one-dimensional quadratic by equivalence to calibrated output noise.',
    r'The source initialization arrow is interpreted as a fixed or well-defined data-independent initialization. There is no uniform probability distribution over all of an unbounded Euclidean parameter space.',
    r'The source excess-risk shorthand omits dataset size and other assumptions. The chapter retains the exact sample-size dependence in its toy mean/noise calculation and does not assert an unconditional excess-risk theorem for neural networks.',
    r'Per-step replacement sensitivity is \(2C/m\) only after clipping each individual gradient and holding the current parameters fixed. Adaptive composition fixes the same earlier transcript in both neighboring worlds.',
    r'The lecture adds Gaussian noise to the mean gradient. A standard deviation used on the sum must be divided by the batch size to obtain the equivalent mean-noise standard deviation; variance divides by its square.',
    r'The advanced-composition shorthand on L p. 6 omits the additional additive allowance and positive accumulation term. The exact supplied theorem is stated with both terms.',
    r'The subsampling lemma is used with the exact formula, fixed-size uniform sampling, substitution adjacency and hidden sample identities. It is not silently replaced by Poisson sampling or a deterministic epoch schedule.',
    r'The historical benchmark percentages on L p. 7 are omitted. Practical discussion explains clipping, sampling, pretraining scope and per-example computation without presenting dated accuracy numbers as current results.',
    r'The sample-mean comparison assumes independent draws from the stated population and fixed privacy parameters. A lower-order privacy-noise term for this bounded mean is not a universal claim that private learning has no accuracy cost.',
]

CARDS = []
REASONING_AUDIT = {}
ALIASES = {}


def card(ident, title, section, body, sources, concepts, reasoning, requires=(), boxes=()):
    CARDS.append(dict(id=ident, title=title, section=section, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[ident] = [dict(claim=c, justification=j) for c, j in reasoning]


def curve_path(fn, xmin=0, xmax=1, ymax=0.36):
    points = []
    for i in range(101):
        x = xmin + (xmax-xmin)*i/100
        points.append(('M' if i == 0 else 'L') + f'{18+264*i/100:.2f},{126-110*fn(x)/ymax:.2f}')
    return ' '.join(points)


def risk_lab():
    return r'''<div class="lab pl-lab" data-course-lab="risk">
<label>Prediction \(\theta\): <output data-value="theta">0.40</output><input type="range" min="0" max="1" step="0.01" value="0.4" data-param="theta" aria-label="Constant prediction"></label>
<p class="pl-plot-label">Loss, from \(0\) to \(0.36\)</p>
<svg class="pl-plot" viewBox="0 0 300 140" role="img" aria-label="Exact population and training squared-loss curves"><path class="pl-axis" d="M18 10V126H282"/><path class="pl-curve" d="''' + curve_path(lambda x:(2*x*x+(x-1)**2)/6) + r'''"/><path class="pl-curve pl-second" d="''' + curve_path(lambda x:(x*x+(x-1)**2)/4) + r'''"/><path class="pl-marker" data-mark="theta" d="M123.6 10V126"/></svg>
<div class="pl-ticks"><span>\(0\)</span><span>Prediction \(\theta\)</span><span>\(1\)</span></div>
<p class="pl-legend"><span>Training \(\widehat L_D\)</span><span>Population \(L\)</span></p>
<p>\(\widehat L_D(\theta)=\) <output data-value="empirical">0.1133</output>; \(L(\theta)=\) <output data-value="population">0.1300</output>.<br>Gap: <output data-value="gap">0.0167</output>.</p></div>'''


def descent_lab():
    return r'''<div class="lab pl-lab" data-course-lab="descent">
<label>Current \(\theta\): <output data-value="theta">0.80</output><input type="range" min="-0.5" max="1.5" step="0.05" value="0.8" data-param="theta" aria-label="Current parameter"></label>
<label>Step size \(\eta\): <output data-value="eta">0.50</output><input type="range" min="0" max="2.5" step="0.1" value="0.5" data-param="eta" aria-label="Gradient descent step size"></label>
<p>Gradient: <output data-value="gradient">0.4667</output>; next parameter: <output data-value="next">0.5667</output>.<br>Loss before: <output data-value="before">0.2200</output>; after: <output data-value="after">0.1383</output>.</p><p data-value="verdict">This step decreases the training loss.</p></div>'''


def clipping_lab():
    return r'''<div class="lab pl-lab" data-course-lab="clipping">
<label>Clipping bound \(C\): <output data-value="C">2.0</output><input type="range" min="0.5" max="7" step="0.5" value="2" data-param="C" aria-label="Individual gradient norm bound"></label>
<p>Example gradients: \(\mathbf g_1=(6,0)\), \(\mathbf g_2=(0,2)\).</p>
<svg class="pl-vector-plot" viewBox="0 0 300 130" role="img" aria-label="First gradient coordinate horizontally, second vertically, with equal unit scales"><defs><marker id="pl-vector-tip" markerWidth="5" markerHeight="5" refX="4.5" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="context-stroke"/></marker></defs><path class="pl-axis" d="M30 12V110H280"/><path class="pl-original" d="M30 110L270 110 M30 110L30 30"/><path class="pl-average" d="M30 110L150 70"/><path class="pl-curve" data-vector="clipped1" d="M30 110L110 110"/><path class="pl-curve" data-vector="clipped2" d="M30 110L30 30"/><path class="pl-mean" data-vector="mean" d="M30 110L70 70"/></svg>
<p class="pl-plot-label">Horizontal: first coordinate. Vertical: second coordinate. Gray marks the originals.</p>
<p class="pl-legend"><span>Clipped gradients</span><span>Their mean</span></p>
<p>Clipped \(\mathbf g_1\): (<output data-value="c1x">2.00</output>, <output data-value="c1y">0.00</output>); clipped \(\mathbf g_2\): (<output data-value="c2x">0.00</output>, <output data-value="c2y">2.00</output>).<br>Their mean: (<output data-value="meanx">1.00</output>, <output data-value="meany">1.00</output>).</p></div>'''


def update_lab():
    return r'''<div class="lab pl-lab" data-course-lab="update">
<label>Current \(\theta_t\): <output data-value="theta">0.80</output><input type="range" min="0" max="1" step="0.05" value="0.8" data-param="theta" aria-label="Current model parameter"></label>
<label>Possible Gaussian draw \(z\): <output data-value="noise">0.10</output><input type="range" min="-0.5" max="0.5" step="0.05" value="0.1" data-param="noise" aria-label="One possible noise realization"></label>
<table><thead><tr><th>Label</th><th>Gradient</th><th>Clipped</th></tr></thead><tbody><tr><td>\(0\)</td><td data-value="raw1">0.8000</td><td data-value="clip1">0.5000</td></tr><tr><td>\(1\)</td><td data-value="raw2">−0.2000</td><td data-value="clip2">−0.2000</td></tr></tbody></table>
<p>\(\overline g_t=\) <output data-value="mean">0.1500</output>; \(\overline g_t+z=\) <output data-value="noisy">0.2500</output>.<br>Next parameter \(\theta_{t+1}=\) <output data-value="next">0.7000</output>.</p></div>'''


def budget_lab():
    return r'''<div class="lab pl-lab" data-course-lab="budget">
<label>Batch size \(m\): <output data-value="m">100</output><input type="range" min="20" max="500" step="20" value="100" data-param="m" aria-label="Uniform batch size"></label>
<label>Steps \(T\): <output data-value="T">1000</output><input type="range" min="100" max="2000" step="100" value="1000" data-param="T" aria-label="Number of gradient steps"></label>
<p>\(\rho=\) <output data-value="rho">0.0100</output>; mean-noise \(\sigma=\) <output data-value="sigma">0.21195</output>.<br>Sampled-step \(\varepsilon_s=\) <output data-value="step_epsilon">0.006466</output>.</p>
<p>Basic \(\varepsilon=\) <output data-value="basic">6.466</output>; advanced \(\varepsilon=\) <output data-value="advanced">1.002</output>.<br>Advanced total \(\delta=\) <output data-value="total_delta">0.0000200</output>.</p></div>'''


card('learn-a-rule-from-records', 'The goal is a useful rule for new examples', 'Learning before privacy', r'''
<p>A university wants to predict a score \(y\) from information \(x\) available before the score is known. A training record is a pair \((x_i,y_i)\), and the dataset is \(D=((x_1,y_1),\ldots,(x_n,y_n))\).</p>
<p>A model \(f_{\boldsymbol\theta}(x)\) turns an input into a prediction. Its adjustable parameters form a vector \(\boldsymbol\theta\in\mathbb R^d\), meaning a list of \(d\) real numbers. Training chooses this list using \(D\); deployment uses the resulting rule on new inputs.</p>
<p>We will start with the smallest regression model: predict the same number for everyone,</p>
\[f_\theta(x)=\theta,\qquad\theta\in\mathbb R.\]
<p>This toy deliberately ignores \(x\). Its single parameter is scalar, so it is written without boldface. Assume normalized labels \(y_i\in[0,1]\), and use the sample labels \((0,0,1)\) throughout our calculations.</p>
<p>Even this model raises the central questions: which prediction fits the sample, will it also work on new examples, and how can we publish the trained parameter while protecting one training record? Larger models retain these questions, but have many parameters.</p>
''', ['L p. 1'], ['Model, parameter vector and training record', 'A constant-regression running example'], [
    ('Training and prediction are different operations.', 'The model family is fixed; training selects its parameter from the dataset, and prediction evaluates the selected function on a new input.'),
    ('The running example is a one-parameter regression model.', 'Its explicitly specified function ignores x and returns the scalar parameter theta for every input.'),
])

card('measure-loss-in-the-population', 'A loss measures one prediction; risk averages over new examples', 'Learning before privacy', r'''
<p>We need a number measuring prediction quality. A loss \(\ell(\boldsymbol\theta,x,y)\) assigns a penalty to the model’s prediction on the labeled example \((x,y)\). For our constant predictor, choose squared loss</p>
\[\ell(\theta,x,y)=\tfrac12(\theta-y)^2.\]
<p>Squaring makes either sign of error costly. The factor \(1/2\) will simplify its derivative; multiplying all losses by the same positive constant does not change which parameter minimizes them. In classification, another possible loss is \(1\) for a wrong label and \(0\) for a correct label.</p>
<section class="statement"><h2>Population risk · Eq. (1)</h2><p>Let \(\mathcal P\) be the population distribution of labeled examples. Define</p>
\[\begin{gathered}L(\boldsymbol\theta)\\=\mathbb E_{(X,Y)\sim\mathcal P}[\ell(\boldsymbol\theta,X,Y)].\end{gathered}\]</section>
<p>The expectation \(\mathbb E\) is the probability-weighted average loss for a fresh example. For a finite population of possible examples, multiply each loss by its probability and add.</p>
<p>For a concrete population, suppose \(Y=0\) and \(Y=1\) each occur with probability \(1/2\). Our model ignores \(X\), so its risk is \(L(\theta)=\tfrac14\theta^2+\tfrac14(\theta-1)^2\). Each coefficient combines an outcome’s probability with the loss’s factor \(1/2\).</p>
''', ['L p. 1, Eq. (1)'], ['Loss and expectation', 'Population risk'], [
    ('Risk is a weighted average over fresh population examples.', 'The expectation is defined locally as the sum of loss times outcome probability, or the corresponding average for general distributions.'),
    ('The toy risk has coefficients one quarter.', 'Each of the two label outcomes has probability one half, and its squared loss contains another factor one half.'),
], requires=['learn-a-rule-from-records'], boxes=['population-risk'])

card('fit-the-observed-sample', 'Empirical risk replaces unknown population probabilities with data', 'Learning before privacy', r'''
<p>The population law \(\mathcal P\) is usually unknown. We can compute losses on the observed training examples, however. Assume those examples are independent draws from the same population; this is what “i.i.d.” means.</p>
<section class="statement"><h2>Empirical risk · Eq. (2)</h2>
\[\begin{gathered}\widehat L_D(\boldsymbol\theta)\\=\frac1n\sum_{i=1}^n\ell(\boldsymbol\theta,x_i,y_i).\end{gathered}\]
<p>The hat marks a sample-based quantity; the subscript identifies the dataset.</p>
<h2>Empirical risk minimization · Eq. (3)</h2>
\[\boldsymbol\theta^\ast\in\arg\min_{\boldsymbol\theta\in\Theta}\widehat L_D(\boldsymbol\theta).\]
<p>The public set \(\Theta\) lists allowed parameters. The expression \(\arg\min\) means the parameters attaining the smallest objective value. If several minimize it, a rule must choose one.</p></section>
<p>ERM therefore optimizes the average <em>training</em> loss. For our sample \((0,0,1)\),</p>
\[\widehat L_D(\theta)=\frac{2\theta^2+(\theta-1)^2}{6}.\]
<p>The denominator is \(3\) examples times the loss factor’s denominator \(2\). We will first solve this optimization exactly, then compare its answer with the population objective. No assumption yet says that minimizing one average minimizes the other.</p>
''', ['L p. 2, Eqs. (2)–(3)'], ['Empirical risk and independent sampling', 'ERM and the meaning of argmin'], [
    ('The displayed training objective is the sample average loss.', 'Substitute two zero labels and one unit label into the squared-loss definition and divide their sum by three.'),
    ('ERM need not select a unique parameter without further conditions.', 'Argmin denotes all minimizers; the construction explicitly requires a choice rule when this set has several elements.'),
], requires=['measure-loss-in-the-population'], boxes=['empirical-risk', 'erm'])

card('solve-the-small-erm-problem', 'The best constant prediction is the sample mean', 'Learning before privacy', r'''
<p>Write \(\overline y=n^{-1}\sum_i y_i\), the sample mean. We can locate the minimum without calculus by expanding each squared error around this mean:</p>
\[\begin{gathered}(\theta-y_i)^2\\=\bigl((\theta-\overline y)+(\overline y-y_i)\bigr)^2.\end{gathered}\]
<p>The expansion has a squared-distance term, a cross term, and a term independent of \(\theta\). When added over examples, the cross terms vanish because</p>
\[\begin{gathered}\sum_i(\overline y-y_i)\\=n\overline y-\sum_i y_i=0.\end{gathered}\]
<p>After dividing by \(2n\), the objective becomes</p>
\[\widehat L_D(\theta)=\tfrac12(\theta-\overline y)^2+K_D,\]
<p>where \(K_D=(2n)^{-1}\sum_i(\overline y-y_i)^2\) does not depend on the chosen parameter. The square is nonnegative and becomes zero exactly at \(\theta=\overline y\). Thus the unique ERM solution over \(\mathbb R\) is \(\theta^\ast=\overline y\).</p>
<p>For our three labels, \(\overline y=1/3\). Substituting it into the objective gives \(\widehat L_D(1/3)=1/9\). This derivation also exposes the sensitivity question we will need for privacy: how much can changing one label move the fitted mean?</p>
''', ['L p. 2, original squared-loss derivation'], ['Completing the square', 'Exact constant-regression ERM'], [
    ('The cross terms cancel when the loss is centered on the sample mean.', 'Their sum contains sum_i(ybar-y_i)=n ybar-sum_i y_i=0.'),
    ('The unique unconstrained minimizer is ybar.', 'The remaining parameter-dependent term is one half times a nonnegative square, zero only at ybar.'),
    ('The sample objective at one third equals one ninth.', 'Substitute theta=1/3 into [2 theta squared+(theta-1) squared]/6.'),
], requires=['fit-the-observed-sample'])

card('check-generalization-separately', 'Compare training and population loss', 'Learning before privacy', r'''
<p>The fitted parameter is \(\theta^\ast=1/3\), with training loss \(1/9\). On the fair-label population, its risk is</p>
\[\begin{gathered}L(1/3)=\tfrac14\left(\tfrac19+\tfrac49\right)\\=\frac5{36}.\end{gathered}\]
<section class="statement"><h2>Generalization gap · Eq. (4)</h2><p>For a fitted model, the gap compares its population and training losses:</p>
\[\bigl|L(\boldsymbol\theta^\ast)-\widehat L_D(\boldsymbol\theta^\ast)\bigr|.\]</section>
<p>Here the gap is \(5/36-1/9=1/36\). The sample contains more zeros than the population’s proportions, so optimizing the sample shifts the prediction below the population-optimal \(1/2\).</p>
''' + risk_lab() + r'''
<p>Overfitting means fitting sample-specific features that do not generalize. Absolute value measures the difference’s size. An independent test sample estimates population performance.</p>
''', ['L p. 2, Eq. (4)'], ['Generalization versus training fit', 'Concrete gap calculation'], [
    ('The toy generalization gap at the ERM parameter is one thirty-sixth.', 'Evaluate the population and training objectives at one third and subtract 5/36-4/36.'),
    ('The population optimum is one half.', 'Apply the same squared-distance calculation to the equal-weight population mean, (0+1)/2.'),
    ('The lab compares exact objective functions, not a measured generalization guarantee.', 'Its two curves are the explicitly defined training and fair-population quadratics evaluated at the selected parameter.'),
], requires=['solve-the-small-erm-problem'], boxes=['generalization-gap'])

card('regularize-without-assuming-uniqueness', 'A regularizer changes the optimization objective', 'From fitting to private fitting', r'''
<p>ERM can be modified to penalize large parameters. An \(\ell_2\) regularizer adds \(\lambda\|\boldsymbol\theta\|_2^2/2\), where \(\lambda\ge0\) is public and the squared norm sums squared coordinates. For our scalar toy, write</p>
\[F_D(\theta)=\widehat L_D(\theta)+\tfrac\lambda2\theta^2.\]
<p>Expand the quadratic and complete its square:</p>
\[\begin{gathered}F_D(\theta)\\=\tfrac{1+\lambda}{2}\theta^2-\overline y\theta+K\\=\tfrac{1+\lambda}{2}\left(\theta-\frac{\overline y}{1+\lambda}\right)^2\\\quad+K'.\end{gathered}\]
<p>The constants \(K,K'\) do not depend on \(\theta\). The positive squared-distance coefficient proves that the unique minimizer is \(\theta_\lambda^\ast=\overline y/(1+\lambda)\). Increasing \(\lambda\) pulls this fitted value toward zero.</p>
<p>Convexity alone would not prove uniqueness. For a convex function, the graph lies below the line segment joining any two graph points; a constant function satisfies this condition and every parameter minimizes it. Our quadratic has the stronger positive-curvature property shown explicitly above.</p>
<p>Regularization changes which solution we prefer. Its effect on population performance still depends on the learning problem; the penalty by itself is not a privacy mechanism.</p>
''', ['L pp. 2–3'], ['Regularized objective', 'Convexity does not imply uniqueness'], [
    ('The regularized toy minimizer is ybar/(1+lambda).', 'Collect the theta-squared and linear coefficients, complete the square, and use its strictly positive coefficient.'),
    ('Convexity alone does not ensure uniqueness.', 'The constant function satisfies the stated line-segment condition and has every parameter as a minimizer.'),
], requires=['check-generalization-separately'])

card('state-the-private-training-target', 'Protect the published model', 'From fitting to private fitting', r'''
<p>Let \(M(D)\) be the parameter vector published by a randomized training algorithm. Neighbors \(D\sim D'\) have the same number of examples and differ by replacement of at most one entire record \((x_i,y_i)\).</p>
<p>An event \(E\) is a set of possible published models. The privacy target requires, for every neighboring pair and every measurable event,</p>
\[\begin{gathered}\Pr[M(D)\in E]\\\le e^\varepsilon\Pr[M(D')\in E]+\delta.\end{gathered}\]
<p>Here \(\varepsilon\ge0\), \(0\le\delta<1\), and the probability comes from training randomness. The raw training data may be available to a trusted trainer; the published result receives the guarantee.</p>
<p>Exact fitting need not satisfy this target. With one toy training label, \(\theta^\ast=y_1\) releases that label exactly. Two different labels give a model event with probabilities one and zero. The inequality would require \(1\le\delta\), contradicting our range.</p>
<p>We will introduce randomness at three possible locations: after fitting the parameters, inside the objective being minimized, or during the numerical updates. In each case, the location of noise must be accompanied by a privacy argument.</p>
''', ['L pp. 2–3', 'A p. 2'], ['Record-level central privacy', 'Output, objective and gradient perturbation roles'], [
    ('Exact one-record toy ERM violates meaningful approximate DP.', 'The fitted parameter equals the label; choose the singleton model event realized in one neighboring dataset and not the other, giving 1<=delta.'),
    ('The desired guarantee is about randomized training on each fixed dataset.', 'The event inequality quantifies over fixed neighboring inputs and attributes probability to the algorithm’s coins.'),
], requires=['regularize-without-assuming-uniqueness'])

card('calibrate-output-perturbation', 'A sensitivity calculation turns output noise into a guarantee', 'From fitting to private fitting', r'''
<p>Sensitivity is the largest possible change between neighboring inputs. For our toy, \(\theta_\lambda^\ast=\overline y/(1+\lambda)\), with \(y_i\in[0,1]\). If one label changes, all others cancel:</p>
\[\begin{gathered}|\theta_\lambda^\ast(D)-\theta_\lambda^\ast(D')|\\=\frac{|y_j-y_j'|}{n(1+\lambda)}\\\le\frac1{n(1+\lambda)}=\Delta.\end{gathered}\]
<p>Changing a zero label to one attains this bound. We can therefore apply the supplied Gaussian mechanism theorem. For \(0<\varepsilon\le1\), \(0<\delta<1\), release</p>
\[\begin{gathered}\widetilde\theta=\theta_\lambda^\ast+Z,\\Z\sim\mathcal N(0,\sigma^2),\\\sigma=\frac\Delta\varepsilon\sqrt{2\ln(1.25/\delta)}.\end{gathered}\]
<p>The Gaussian is centered at zero. Its standard deviation \(\sigma\) measures noise scale; \(\sigma^2\) is its variance, the expected squared noise. The theorem makes this release \((\varepsilon,\delta)\)-DP.</p>
<p>This is output perturbation: first optimize, then perturb the fitted answer. For a complicated model, the difficult part is establishing a bound like \(\Delta\) for its fitted parameters. The existence of an optimizer alone supplies no such sensitivity bound.</p>
''', ['L p. 3', 'A p. 4, Gaussian theorem'], ['Output sensitivity for regularized mean ERM', 'Gaussian calibration assumptions'], [
    ('The fitted scalar has sensitivity 1/[n(1+lambda)].', 'Cancel the unchanged labels in the mean, bound the replaced-label difference by one, and exhibit a zero-to-one replacement.'),
    ('The noisy fitted parameter is approximate DP.', 'Apply the named Gaussian theorem to the proved sensitivity with epsilon in (0,1] and delta in (0,1), using the displayed standard deviation.'),
], requires=['state-the-private-training-target'])

card('derive-a-derivative-from-a-change', 'The derivative measures how the loss responds to a small move', 'Understanding optimization steps', r'''
<p>Larger optimization problems cannot usually be solved by completing a square. We need a direction for improving the current parameter. For one toy label \(y\), omit the unused input \(x\) and compare \(\ell(\theta,y)\) with \(\ell(\theta+h,y)\), where \(h\) is a proposed change.</p>
<p>Expand the new square and subtract the old one:</p>
\[\begin{aligned}\ell(\theta+h,y)-\ell(\theta,y)\\
=h(\theta-y)+\tfrac12h^2.\end{aligned}\]
<p>For \(h\ne0\), divide by \(h\). The change in loss per unit change in the parameter is \((\theta-y)+h/2\). As \(h\) approaches zero, the extra term vanishes. The resulting local rate is the derivative:</p>
\[\frac{\partial\ell}{\partial\theta}=\theta-y.\]
<p>If \(\theta>y\), the positive derivative says a sufficiently small increase raises the loss, while a small decrease lowers it. If \(\theta<y\), the direction reverses.</p>
<p>Averaging the derivatives over the sample gives \(\partial\widehat L_D/\partial\theta=\theta-\overline y\): each example contributes \(\theta-y_i\). This derivative vanishes at the mean, agreeing with our earlier exact minimization.</p>
''', ['L pp. 3–4, calculus prerequisite for Algorithm 1'], ['Derivative as local change', 'Derivative of the toy empirical risk'], [
    ('The squared-loss derivative is theta-y.', 'Expand the loss change, divide by the nonzero increment h, and let its remaining h/2 term approach zero.'),
    ('The empirical derivative is theta-ybar.', 'Average the n individual expressions theta-y_i; their labels average to ybar.'),
], requires=['calibrate-output-perturbation'])

card('choose-a-descent-step', 'Subtracting the gradient can improve the fit; the step size matters', 'Understanding optimization steps', r'''
<p>For our unregularized toy, the current derivative is \(g=\theta-\overline y\). Gradient descent takes a step in the opposite direction:</p>
\[\theta_{\mathrm{next}}=\theta-\eta g.\]
<p>The learning rate \(\eta\ge0\) determines the step size. Subtract the optimum \(\overline y\) from both sides and substitute \(g\):</p>
\[\theta_{\mathrm{next}}-\overline y=(1-\eta)(\theta-\overline y).\]
<p>For \(0<\eta<2\), the factor has magnitude less than one. The distance to the optimum shrinks, and the squared-distance expression for the loss proves that the loss decreases unless we were already at the optimum.</p>
''' + descent_lab() + r'''
<p>For this quadratic, \(\eta=1\) reaches the mean in one step; \(\eta>2\) increases the distance. These particular thresholds come from this objective, not every model. They explain why “move against the gradient” needs a suitable step size before it becomes an optimization guarantee.</p>
''', ['L pp. 3–4, exact toy gradient-descent calculation'], ['Gradient-descent direction', 'Learning rate and overshoot'], [
    ('The toy step contracts its error when eta lies between zero and two.', 'Subtract ybar and obtain multiplication by 1-eta, whose absolute value is then below one; apply the previous squared-distance loss identity.'),
    ('The lab’s before/after losses are exact.', 'Apply the displayed update to the sample mean one third, then evaluate the explicitly known sample quadratic at both parameters.'),
], requires=['derive-a-derivative-from-a-change'])

card('read-a-vector-gradient', 'A gradient collects one local rate for each parameter', 'Understanding optimization steps', r'''
<p>A model with \(d\) parameters needs \(d\) local rates. The partial derivative \(\partial\ell/\partial\theta_j\) changes coordinate \(j\) while holding the others fixed. The gradient collects these rates into a vector:</p>
\[\nabla_{\boldsymbol\theta}\ell=\left(\frac{\partial\ell}{\partial\theta_1},\ldots,\frac{\partial\ell}{\partial\theta_d}\right).\]
<p>Write this vector as \(\mathbf g\). For a differentiable loss, coordinate \(j\)’s small change \(h_j\) contributes approximately \(g_jh_j\) to the loss change. Adding these first-order contributions gives \(\sum_jg_jh_j\). Choosing \(\mathbf h=-\eta\mathbf g\) makes this predicted change \(-\eta\sum_jg_j^2\), negative unless the gradient is zero. This explains the direction; finite-step and noisy optimization need additional analysis.</p>
<p>The gradient’s Euclidean norm measures its length:</p>
\[\|\mathbf g\|_2=\sqrt{\sum_jg_j^2}.\]
<p>Since the empirical objective averages per-example losses, its derivative averages their derivatives. At the current parameters \(\boldsymbol\theta_t\), define</p>
\[\begin{gathered}\mathbf g_i=\nabla_{\boldsymbol\theta}\ell(\boldsymbol\theta_t,x_i,y_i),\\\nabla\widehat L_D(\boldsymbol\theta_t)=\frac1n\sum_i\mathbf g_i.\end{gathered}\]
<p>The subscript \(t\) counts training steps; \(i\) counts examples. This average is the data-dependent quantity we will privatize.</p>
''', ['L pp. 3–4'], ['Partial derivatives and vector gradients', 'Gradient of an average'], [
    ('The negative gradient predicts a local decrease.', 'Insert h_j=-eta g_j into the stated first-order change approximation and obtain a negative sum of squares.'),
    ('The empirical gradient is the average per-example gradient.', 'Differentiate the finite sum coordinate by coordinate; differentiation preserves addition and fixed scalar multiplication.'),
], requires=['choose-a-descent-step'])

card('perturb-the-objective-in-a-checkable-toy', 'Perturb a quadratic objective', 'Three locations for noise', r'''
<p>Objective perturbation changes the function before minimizing it. For our regularized scalar example, draw a data-independent coefficient \(B\) and optimize</p>
\[F_D(\theta)+\frac Bn\theta\quad\text{over }\theta\in\mathbb R.\]
<p>The regularized derivative is \((1+\lambda)\theta-\overline y\), and the added linear term contributes \(B/n\). Setting their sum to zero gives</p>
\[\begin{aligned}(1+\lambda)\widetilde\theta&=\overline y-B/n,\\\widetilde\theta&=\theta_\lambda^\ast-\frac{B}{n(1+\lambda)}.\end{aligned}\]
<p>The quadratic coefficient stays positive, making this point the unique minimum. If \(B\sim\mathcal N(0,s^2)\), the result is output perturbation with noise standard deviation \(s/[n(1+\lambda)]\).</p>
<p>Our output calibration therefore proves privacy when</p>
\[s=\frac1\varepsilon\sqrt{2\ln(1.25/\delta)},\]
<p>under the same parameter conditions. Dividing \(s\) by \(n(1+\lambda)\) reproduces that noise scale.</p>
<p>For general objectives, the coefficient-to-minimizer map changes with the dataset. Privacy then needs a theorem with the corresponding loss, regularization and noise assumptions.</p>
''', ['L p. 3; explicit quadratic specialization', 'CMS, scope correction'], ['Objective perturbation by a linear term', 'Exact equivalence to output noise in a quadratic'], [
    ('The perturbed toy minimizer is theta_lambda_star-B/[n(1+lambda)].', 'Differentiate the quadratic plus linear term, set the derivative to zero, divide by positive 1+lambda, and use positive curvature for uniqueness.'),
    ('The specified coefficient noise gives a valid private toy algorithm.', 'Its minimizer has exactly the Gaussian output distribution already proved private, with sensitivity 1/[n(1+lambda)].'),
], requires=['read-a-vector-gradient'])

card('project-a-noisy-gradient-step', 'Project a noisy gradient step', 'Three locations for noise', r'''
<p>The third approach perturbs each gradient during optimization. Here is the full-batch algorithm from the lecture. Its noise scale still needs a sensitivity bound; the following cards supply one.</p>
<section class="statement"><h2>Algorithm 1 · Private Projected Gradient Descent</h2><p>Choose \(\boldsymbol\theta_0\in\Theta\) independently of the protected data. For \(t=0,\ldots,T-1\), compute</p>
\[\begin{gathered}\mathbf g_t=\frac1n\sum_i\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\\mathbf v_t=\boldsymbol\theta_t-\eta(\mathbf g_t+\mathbf Z_t),\\\boldsymbol\theta_{t+1}=\Pi_\Theta(\mathbf v_t).\end{gathered}\]
<p>Here \(\mathbf I_d\) is the identity matrix: the noise has \(d\) independent zero-mean coordinates, each of variance \(\sigma^2\). Use fresh noise each step and publish the final parameters.</p></section>
<p>Projection \(\Pi_\Theta\) chooses the closest allowed parameter vector in a fixed public nonempty closed convex set \(\Theta\). For \(\Theta=[0,1]\), it replaces a value below zero by zero, a value above one by one, and leaves interior values unchanged.</p>
<p>The update and projection use the noisy direction and existing parameters. Once that direction has a conditional DP guarantee, these operations preserve it by post-processing. Projection enforces the parameter restriction; it does not supply the missing gradient-sensitivity bound.</p>
''', ['L p. 4, Algorithm 1'], ['Private projected gradient descent', 'Projection as nearest allowed point'], [
    ('The displayed procedure reproduces the full-batch source algorithm.', 'It lists data-independent initialization, full gradient averaging, fresh Gaussian noise, negative-gradient update and projection for each public step.'),
    ('Projection preserves an already valid conditional privacy guarantee.', 'It is a fixed function of the noisy update and public set; final events pull back to events of the private direction.'),
], requires=['perturb-the-objective-in-a-checkable-toy'], boxes=['projected-gd'])

card('bound-record-influence-not-just-curvature', 'Smoothness does not bound record influence', 'Bounding one update', r'''
<p>Before calibrating noise, fix the current parameter and ask how replacing one record can change its gradient. This is different from asking how the gradient varies when the parameter moves.</p>
<p>For squared loss, \(g(\theta,y)=\theta-y\). For the same label, two parameters satisfy</p>
\[\begin{gathered}|g(\theta,y)-g(\theta',y)|\\=|\theta-\theta'|.\end{gathered}\]
<p>The gradient varies smoothly with the parameter. At fixed \(\theta=0\), its magnitude is \(|y|\). Unbounded labels could therefore give arbitrarily large gradients despite smoothness. Our toy’s bounded labels are an extra assumption.</p>
<p>Likewise, nonconvexity describes an objective’s global shape; it does not by itself say that derivatives are discontinuous. Neural-network optimization may be difficult without making every model nonsmooth.</p>
<p>For privacy, we will enforce a bound directly on each example’s gradient. Once every contribution has bounded length, replacing one example has a bounded effect on their average. This argument works at any current parameter, without requiring the training objective to have a unique global minimum.</p>
''', ['L pp. 4–5'], ['Smoothness versus bounded gradient', 'Privacy without an optimization convergence claim'], [
    ('Smoothness in the parameter does not imply bounded record sensitivity.', 'The explicit derivative theta-y is Lipschitz in theta with constant one, while its magnitude at theta=0 is unbounded over unrestricted y.'),
    ('A direct bound on each contribution enables an average-sensitivity argument.', 'The next construction bounds each summand’s norm uniformly, allowing the triangle inequality after unchanged contributions cancel.'),
], requires=['project-a-noisy-gradient-step'])

card('clip-each-gradient-before-averaging', 'Clipping bounds each example’s contribution', 'Bounding one update', r'''
<p>Choose a public clipping threshold \(C>0\). Replace each per-example gradient by</p>
\[\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}}.\]
<p>If its norm is at most \(C\), the denominator is \(C\), so the vector is unchanged. Otherwise the multiplier is \(C/\|\mathbf g_i\|_2\), which preserves direction and makes its length exactly \(C\). Thus every clipped norm is at most \(C\), including a zero gradient.</p>
''' + clipping_lab() + r'''
<p>At \(C=2\), the example’s original mean is \((3,1)\), while its clipped mean is \((1,1)\). Their coordinate ratios differ, so their directions differ. Clipping is therefore not merely adding centered random noise: it can systematically alter the update.</p>
''', ['L p. 5, gradient-clipping figure'], ['Per-example norm clipping', 'Clipping bias and noise tradeoff'], [
    ('Every clipped gradient has norm at most C.', 'Check the two denominator cases; scaling a vector by C/norm gives norm C, and C>0 makes the zero case defined.'),
    ('Clipping can change the average direction.', 'The worked pair averages to (3,1) before clipping and (1,1) at C=2; these vectors are not scalar multiples.'),
], requires=['bound-record-influence-not-just-curvature'])

card('prove-the-clipped-mean-sensitivity', 'Only one bounded summand changes at a fixed parameter', 'Bounding one update', r'''
<p>Fix the current parameter vector and consider an average of \(m\) clipped example gradients:</p>
\[\overline{\mathbf g}(D)=\frac1m\sum_{i=1}^m\mathbf g_i^{\mathrm c}.\]
<p>For full-batch descent, \(m=n\). Later we will choose a smaller random batch. Compare two size-\(m\) inputs differing only at record \(j\). At the same fixed parameters, every unchanged example has the same gradient and cancels. Therefore</p>
\[\begin{aligned}\|\overline{\mathbf g}(D)-\overline{\mathbf g}(D')\|_2\\
=\frac1m\|\mathbf g_j^{\mathrm c}-\mathbf g_j^{\mathrm c\prime}\|_2\\
\le\frac1m\bigl(\|\mathbf g_j^{\mathrm c}\|_2+\|\mathbf g_j^{\mathrm c\prime}\|_2\bigr)\\
\le\frac{2C}{m}.\end{aligned}\]
<p>The middle step is the triangle inequality. The final step uses the two individual clipping bounds. Opposite contributions of length \(C\) show why replacement can cost \(2C\), rather than \(C\).</p>
<p>Clipping only the final average would not establish this bound. In one dimension, let all unchanged gradients be zero and the replaced gradient switch from \(-mC\) to \(mC\). The average switches from \(-C\) to \(C\) even after clipping it, a change of \(2C\). Individual clipping is what supplies the division by \(m\).</p>
''', ['L p. 6, sensitivity calculation'], ['Replacement sensitivity of a clipped average', 'Why clipping order matters'], [
    ('The clipped average has sensitivity at most 2C/m.', 'At a fixed parameter, cancel unchanged gradients, apply the triangle inequality to the one remaining difference, and use both norm bounds C.'),
    ('Clipping only the average can have sensitivity 2C.', 'With unchanged gradients zero, a changed gradient of plus or minus mC gives clipped averages plus or minus C.'),
], requires=['clip-each-gradient-before-averaging'])

card('calibrate-noise-on-the-average', 'Specify whether the noise scale belongs to the sum or the mean', 'Bounding one update', r'''
<p>We have proved the batch-average sensitivity \(\Delta_2\le2C/m\). Give this batch computation a privacy budget \((\varepsilon_b,\delta_b)\), with \(0<\varepsilon_b\le1\) and \(0<\delta_b<1\). The Gaussian theorem gives</p>
\[\begin{gathered}\widetilde{\mathbf g}=\overline{\mathbf g}+\mathbf Z,\\\mathbf Z\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\\sigma=\frac{2C}{m\varepsilon_b}\sqrt{2\ln(1.25/\delta_b)}.\end{gathered}\]
<p>This \(\sigma\) is the standard deviation of noise added to <em>each coordinate of the average</em>. The source’s variance formula is its square.</p>
<p>An equivalent implementation first adds noise \(\mathbf W\) to the sum and then divides everything by \(m\):</p>
\[\widetilde{\mathbf g}=\frac{\sum_i\mathbf g_i^{\mathrm c}+\mathbf W}{m}.\]
<p>Choose \(\mathbf W=m\mathbf Z\), so its coordinates are independent Gaussians with standard deviation \(\tau=m\sigma\). Dividing by \(m\) returns standard deviation \(\tau/m=\sigma\); variance becomes \(\tau^2/m^2\).</p>
<p>A “noise multiplier” often describes the sum-noise ratio \(\nu=\tau/C\). Under that convention, average-noise standard deviation is \(\nu C/m\). A parameter named noise scale is ambiguous until its location and normalization are specified.</p>
''', ['L p. 6', 'A p. 4, Gaussian theorem'], ['Gaussian noise calibrated to replacement sensitivity', 'Sum/mean and variance/standard-deviation conventions'], [
    ('The displayed average-noise scale makes a fixed-batch step private.', 'Apply the Gaussian theorem to sensitivity 2C/m under its epsilon and delta conditions.'),
    ('Sum noise with standard deviation tau gives average noise tau/m.', 'Every noise realization is divided by m, so distances scale by 1/m and squared distances by 1/m squared.'),
], requires=['prove-the-clipped-mean-sensitivity'])

card('condition-on-the-training-history', 'Fix the history before comparing gradients', 'Bounding one update', r'''
<p>The parameters at step \(t\) depend on earlier noisy updates. For composition, fix the <em>same initialization value and earlier sequence of private outputs</em> in both worlds. A random initialization is independent of the protected data, so it can be included in this history at no privacy cost.</p>
<p>The update rules now determine one common \(\boldsymbol\theta_t\). Unchanged records give equal gradients at this parameter. The \(2C/m\) bound therefore applies for every fixed history, which is exactly the conditional guarantee composition requires.</p>
<p>Once \(\widetilde{\mathbf g}_t\) has been privatized, the update</p>
\[\boldsymbol\theta_{t+1}=\boldsymbol\theta_t-\eta\widetilde{\mathbf g}_t\]
<p>is a fixed function of that release and the fixed history. For any chosen model event, consider the set of noisy gradients whose update lands in that event. Applying the gradient’s DP inequality to this set proves post-processing privacy. A public projection has the same property.</p>
<p>Without fixing the common history, different parameters can change every record’s gradient. Unchanged records then no longer cancel. This is why the analysis conditions on prior releases; successive training steps need not be independent.</p>
''', ['L pp. 4, 6', 'A pp. 2, 6'], ['Fixed-history sensitivity', 'Post-processing each gradient update'], [
    ('Adaptive iteration retains the per-step sensitivity guarantee.', 'Fix the same past private transcript; data-independent initialization and deterministic update rules then produce the same current parameter in both worlds.'),
    ('The update preserves its conditional privacy guarantee.', 'Translate an event about the updated parameters into its inverse-image event about the privatized gradient.'),
], requires=['calibrate-noise-on-the-average'])

card('estimate-a-gradient-with-a-random-batch', 'A uniform minibatch estimates the full average', 'From gradient descent to DP-SGD', r'''
<p>Full-batch descent processes all \(n\) examples at every step. Stochastic gradient descent instead selects a smaller batch \(S\), here uniformly among all size-\(m\) subsets of \(\{1,\ldots,n\}\), without replacement within a batch.</p>
<p>Fix the current parameters and write \(\mathbf v_i\) for each example’s contribution. Let \(I_i=1\) when index \(i\) is sampled and zero otherwise. Every index has inclusion probability \(m/n\), so \(\mathbb E[I_i]=m/n\). The batch average can be written using these indicators:</p>
\[\begin{aligned}\mathbb E\!\left[\frac1m\sum_{i\in S}\mathbf v_i\right]\\
=\frac1m\sum_i\mathbb E[I_i]\mathbf v_i\\
=\frac1n\sum_i\mathbf v_i.\end{aligned}\]
<p>The expectation averages over the random batch. Its linearity allows the sum to move outside; it does not require the inclusion indicators to be independent.</p>
<p>For DP-SGD, the contributions are clipped gradients. Thus sampling estimates the <em>full clipped average</em>, which may differ from the original gradient because of clipping. Fresh batch randomness creates variability around that clipped average; fresh Gaussian noise will add another source of variability.</p>
''', ['L pp. 5–6'], ['Uniform fixed-size minibatches', 'Expectation of a sampled average'], [
    ('A uniform minibatch average is unbiased for the full contribution average.', 'Write the sample sum with inclusion indicators, use each inclusion probability m/n, and apply linearity of expectation.'),
    ('Sampling does not remove clipping’s systematic effect.', 'Apply the expectation identity to already clipped contributions; its target is their full average, not the original unbounded gradient.'),
], requires=['condition-on-the-training-history'])

card('put-the-dpsgd-steps-together', 'DP-SGD clips, averages, adds noise, then updates', 'From gradient descent to DP-SGD', r'''
<p>We now have every component of the lecture’s second algorithm. Fix public \(m,C,\eta,T\), choose a data-independent initialization, and calibrate the noise as described earlier.</p>
<section class="statement"><h2>Algorithm 2 · DP-SGD</h2><p>For each \(t=0,\ldots,T-1\), draw a fresh independent uniform size-\(m\) batch \(S_t\). Compute each gradient for \(i\in S_t\), then aggregate:</p>
\[\begin{gathered}\mathbf g_i=\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}},\\\overline{\mathbf g}_t=\frac1m\sum_{i\in S_t}\mathbf g_i^{\mathrm c},\\\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\\boldsymbol\theta_{t+1}=\boldsymbol\theta_t-\eta(\overline{\mathbf g}_t+\mathbf Z_t).\end{gathered}\]
<p>Use fresh independent Gaussian noise and publish \(\boldsymbol\theta_T\).</p></section>
<p>The trainer keeps the sampled indices and individual gradients internal. A batch is processed as a collection; its internal ordering has no effect on the average. Unlike Algorithm 1, the displayed DP-SGD procedure has no projection step.</p>
<p>One update has a conditional privacy guarantee from clipping and Gaussian calibration. Repeating the updates still needs a privacy analysis for the entire training run. First we will work through one numerical step, then combine the guarantees and exploit random sampling.</p>
''', ['L p. 6, Algorithm 2'], ['Complete DP-SGD procedure', 'Internal information and released output'], [
    ('The displayed DP-SGD matches the lecture sampler and normalization.', 'It lists uniform fixed-size batches, individual clipping, division by m, Gaussian noise on that average and the parameter update.'),
    ('The final-model claim requires composition rather than only a one-step bound.', 'Its parameters depend on all T accesses to the records, so the complete adaptive sequence must receive a guarantee.'),
], requires=['estimate-a-gradient-with-a-random-batch'], boxes=['dpsgd'])

card('work-through-one-noisy-update', 'Calculate one noisy update', 'From gradient descent to DP-SGD', r'''
<p>Use the sample \((0,0,1)\) and suppose this step draws indices \(S_t=\{1,3\}\), whose labels are \(0,1\). Fix \(C=0.5\) and \(\eta=0.4\). The derivative for each selected example is \(g_i=\theta_t-y_i\).</p>
<p>At \(\theta_t=0.8\), the two derivatives are \(0.8,-0.2\). Clipping gives \(0.5,-0.2\), and their average is \((0.5-0.2)/2=0.15\). For a possible Gaussian noise realization \(z=0.1\),</p>
\[\begin{gathered}\theta_{t+1}\\=0.8-0.4(0.15+0.1)\\=0.7.\end{gathered}\]
''' + update_lab() + r'''
<p>The algorithm samples calibrated noise; these controls inspect a possible draw. Privacy concerns the complete output distribution, established by the earlier proof.</p>
''', ['L p. 6, worked Algorithm 2 instance'], ['Numerical DP-SGD update', 'Distinct clipping, averaging, noise and learning-rate operations'], [
    ('The default update gives theta_next=.7.', 'Compute (.8-.0,.8-1), clip each at .5, average to .15, add .1, multiply by .4 and subtract from .8.'),
    ('The interactive controls are not empirical privacy verification.', 'They choose individual noise realizations, whereas the privacy guarantee proved earlier compares full output laws on all neighboring records.'),
], requires=['put-the-dpsgd-steps-together'])

card('compose-the-conditional-releases', 'Compose the training steps', 'Accounting for the full run', r'''
<p>Suppose each step has the fixed-batch guarantee \((\varepsilon_b,\delta_b)\) for every fixed earlier history. Even before using sampling amplification, this bounds the random-batch step: fix a sampled index set, apply the batch guarantee, then average the inequalities over the same sampling probabilities.</p>
<p>The supplied basic composition theorem therefore gives the entire sequence of \(T\) noisy directions the guarantee</p>
\[(T\varepsilon_b,\ T\delta_b)\text{-DP}.\]
<p>The directions need not be published. If their complete sequence is private, then the final model computed from it is private by post-processing.</p>
<p>For example, \(T=1000\) steps each satisfying \((0.5,10^{-6})\)-DP give the valid but large bound \((500,0.001)\). To keep a fixed total budget under basic composition, we would instead need much smaller per-step parameters; the Gaussian calibration would then increase the required noise.</p>
<p>We will sharpen this bound using advanced composition and the privacy amplification from random batch selection.</p>
''', ['L p. 6', 'A p. 2, basic composition'], ['Fixed-history sequential composition', 'Private transcript implies private final model'], [
    ('An unamplified batch guarantee also bounds the full-data random-batch mechanism.', 'For each fixed index set, neighboring full datasets induce equal or neighboring batches; average the same event inequality over data-independent set probabilities.'),
    ('Basic composition yields the displayed total parameters.', 'Invoke the supplied conditional composition theorem and sum the uniform step parameters T times.'),
    ('The final parameters inherit the transcript guarantee.', 'They are computed solely from data-independent initialization and the sequence of privatized update directions.'),
], requires=['work-through-one-noisy-update'])

card('retain-both-advanced-composition-terms', 'Use both terms of advanced composition', 'Accounting for the full run', r'''
<p>Advanced composition can bound the accumulated privacy loss more tightly. It uses an additional allowance \(\delta_a\), beyond the additive allowances already assigned to the steps.</p>
<section class="statement"><h2>Supplied advanced-composition theorem</h2><p>For \(T\) conditional \((\varepsilon_b,\delta_b)\)-DP steps, \(\varepsilon_b>0\), and \(0<\delta_a<1\), define</p>
\[\begin{aligned}\varepsilon_{\mathrm{adv}}
&=\varepsilon_b\sqrt{2T\ln(1/\delta_a)}\\
&\quad+T\varepsilon_b\frac{e^{\varepsilon_b}-1}{e^{\varepsilon_b}+1},\\
\delta_{\mathrm{adv}}&=T\delta_b+\delta_a.\end{aligned}\]
<p>These are valid total parameters; require \(\delta_{\mathrm{adv}}<1\) for a meaningful additive bound.</p></section>
<p>We may use this theorem because the per-step guarantee was proved for every fixed history. Independence between successive model parameters is not an assumption.</p>
<p>The first term grows as \(\sqrt T\), but the second grows as \(T\) when \(\varepsilon_b\) stays fixed. The full bound cannot generally be replaced by its square-root term. Likewise, dropping \(\delta_a\) would omit part of the theorem’s guarantee.</p>
<p>Basic composition also holds at \(\delta_{\mathrm{adv}}\), because enlarging the additive allowance weakens the inequality. Compare the two \(\varepsilon\) bounds at that common allowance.</p>
''', ['L p. 6, corrected composition shorthand', 'A p. 6, Theorem 3'], ['Exact adaptive advanced composition', 'Comparing basic and advanced guarantees'], [
    ('The advanced parameters apply to training.', 'The earlier fixed-history argument verifies the adaptive theorem’s per-step premise; substitute T and the uniform batch parameters.'),
    ('Neither the positive drift term nor extra delta may be discarded.', 'Both occur explicitly in the supplied theorem, and the second epsilon term is linear in T for fixed positive epsilon_b.'),
    ('Basic and advanced epsilon may be compared at the larger delta.', 'A DP event inequality remains true when the right-hand additive allowance is increased.'),
], requires=['compose-the-conditional-releases'])

card('pair-uniform-batches-for-amplification', 'Uniform sampling connects the included and excluded cases', 'Why hidden sampling helps', r'''
<p>Let \(1\le m\le n\), \(\rho=m/n\), \(\varepsilon_b\ge0\), and \(0\le\delta_b<1\). Suppose \(M\) is \((\varepsilon_b,\delta_b)\)-DP on size-\(m\) batches under replacement. Its sampled version chooses a uniform batch, forgets its indices, and publishes only \(M\)’s output.</p>
<section class="statement"><h2>Lemma 1 · Amplification by subsampling</h2><p>For uniform fixed-size sampling without replacement,</p>
\[\begin{gathered}\varepsilon_s=\ln\bigl(1+\rho(e^{\varepsilon_b}-1)\bigr),\\\delta_s=\rho\delta_b.\end{gathered}\]</section>
<p>We will prove this event bound. For \(m<n\), fix neighbors differing at one row and fix an output event. Write \(p_0\) for its probability conditional on excluding that row, common to both datasets. Write \(p_1,p_1'\) for the included-row probabilities before and after replacement. Set \(a=e^{\varepsilon_b}\).</p>
<p>Pairing included batches with the same other \(m-1\) rows gives \(p_1\le ap_1'+\delta_b\). For \(p_1\le ap_0+\delta_b\), start with a uniform excluded batch, remove a uniformly chosen member, and insert the changed row. Every retained \((m-1)\)-subset has the same \(n-m\) possible removed members, hence equal probability. This produces the included-batch law. Each paired batch differs once, permitting the second DP inequality.</p>
''', ['L p. 6, Lemma 1', 'S Theorem 9'], ['Exact fixed-size amplification statement', 'Coupling included and excluded batches'], [
    ('The included old/new event probabilities satisfy p1<=a p1prime+delta_b.', 'Pair batches using the same uniform set of m-1 unchanged records; each pair is a batch-level replacement neighbor.'),
    ('The included and excluded event probabilities satisfy p1<=a p0+delta_b.', 'Draw a uniform m-subset of common records, remove one uniformly selected record, and insert the changed record; symmetry gives the required uniform included distribution and paired batches differ once.'),
], requires=['retain-both-advanced-composition-terms'], boxes=['subsampling'])

card('derive-the-amplified-event-bound', 'Derive the amplified event bound', 'Why hidden sampling helps', r'''
<p>The two inequalities from the preceding card imply</p>
\[\begin{gathered}p_1-p_1'\\\le(a-1)\min\!\{p_0,p_1'\}+\delta_b.\end{gathered}\]
<p>If \(p_1'\le p_0\), subtract \(p_1'\) from the bound using \(ap_1'\). Otherwise use \(ap_0+\delta_b\): subtracting \(p_1'\), which exceeds \(p_0\), leaves at most \((a-1)p_0+\delta_b\). These are the minimum’s two cases.</p>
<p>Let \(P,Q\) be the event probabilities in the complete sampled mechanisms. The changed record is included with probability \(\rho\), so</p>
\[\begin{gathered}P=(1-\rho)p_0+\rho p_1,\\Q=(1-\rho)p_0+\rho p_1'.\end{gathered}\]
<p>The weighted average \(Q\) is at least \(\min\!\{p_0,p_1'\}\). Since \(a\ge1\), replacing the minimum by \(Q\) preserves the upper bound. Subtract the mixtures:</p>
\[\begin{aligned}P-Q&=\rho(p_1-p_1')\\&\le\rho(a-1)Q+\rho\delta_b.\end{aligned}\]
<p>Add \(Q\) to both sides. The multiplier becomes \(1+\rho(a-1)\), with allowance \(\rho\delta_b\). Naming the multiplier \(e^{\varepsilon_s}\) gives the lemma’s logarithm. Exchanging the neighbors proves the reverse direction. When \(m=n\), the formula reduces to the original guarantee.</p>
<p>Publishing indices would expose the inclusion branch and let observers condition on it. This two-branch mixture proof requires those indices to remain hidden.</p>
''', ['L p. 6, expanded amplification proof', 'S Theorem 9'], ['All-event amplification proof', 'Why sampling alone and revealed indices are different'], [
    ('The minimum bound follows from the two coupled DP inequalities.', 'Split on the smaller of p0 and p1prime and subtract p1prime from the appropriate bound.'),
    ('The mixture has the exact amplified epsilon and delta.', 'Subtract the common excluded branch, bound the remaining difference by rho(a-1)Q+rho delta, rearrange, and take the logarithm of the positive multiplicative coefficient.'),
    ('The proof relies on the sampled branch remaining hidden.', 'Its event probabilities average over inclusion; a view containing the indices can instead isolate the included branch.'),
], requires=['pair-uniform-batches-for-amplification'])

card('calculate-an-amplified-training-budget', 'Calculate the training budget', 'Accounting for the full run', r'''
<p>Fix \(n=10{,}000\), \(C=1\), batch guarantee \(\varepsilon_b=0.5\), \(\delta_b=10^{-6}\), and extra composition allowance \(\delta_a=10^{-5}\). For \(m=100\), we have \(\rho=0.01\). The exact lemma gives</p>
\[\begin{gathered}\varepsilon_s=\\\ln\bigl(1+0.01(e^{0.5}-1)\bigr)\\\approx0.006466,\\\delta_s=10^{-8}.\end{gathered}\]
<p>Substitute \(\varepsilon_s,\delta_s\) into the composition formulas. At \(T=1000\), the lab shows both bounds. Advanced composition’s total \(\delta\) is \(1000(10^{-8})+10^{-5}\), or \(2\cdot10^{-5}\).</p>
''' + budget_lab() + r'''
<p>The batch privacy parameters stay fixed. Changing \(m\) changes the sampling fraction, the mean-noise standard deviation \(\sigma\) (proportional to \(1/m\)), and the amplified additive allowance. Thus the lab compares training choices with different noise and final \(\delta\).</p>
''', ['L p. 6; exact numerical substitution', 'A p. 6'], ['Combining amplification with adaptive composition', 'Tracking the quantities held fixed'], [
    ('The sampled-step default epsilon is approximately .006466 and delta is 1e-8.', 'Substitute rho=.01, epsilon_b=.5 and delta_b=1e-6 into the exact amplification formula.'),
    ('The default advanced total is approximately (1.002,2e-5).', 'Substitute the amplified pair and T=1000 into the full advanced-composition theorem with extra delta 1e-5.'),
    ('Changing batch size in the lab changes both noise and total privacy.', 'Hold the base batch epsilon and delta fixed, recompute sigma from 2C/m, then recompute rho and the amplified composition parameters.'),
], requires=['derive-the-amplified-event-bound'])

card('separate-sampling-error-from-privacy-noise', 'Separate sampling error from privacy noise', 'Utility and implementation', r'''
<p>Return to the unregularized constant predictor and a fair population of zero-or-one labels. Its target is the population mean \(1/2\). There are now two sources of error: the sampled training mean \(\overline Y\), and independent output noise \(Z\).</p>
<p>Each label has variance \(1/4\): its deviation from \(1/2\) is always \(\pm1/2\). Independence makes cross terms between centered labels average to zero, so</p>
\[\begin{aligned}\operatorname{Var}(\overline Y)&=\frac1{n^2}\sum_i\operatorname{Var}(Y_i)\\&=\frac1{4n}.\end{aligned}\]
<p>The square root, \(1/(2\sqrt n)\), is the root mean squared sampling error: square the error, average it, then take the square root.</p>
<p>For the fitted mean, our output-noise calibration has \(\Delta=1/n\). At fixed \(\varepsilon,\delta\), its standard deviation is proportional to \(1/n\), so its variance is proportional to \(1/n^2\). The independent, centered noise adds variances:</p>
\[\operatorname{Var}(\overline Y+Z)=\frac1{4n}+\sigma^2.\]
<p>The privacy-noise contribution therefore becomes smaller than sampling error asymptotically. This comparison is specific to the bounded mean and fixed privacy parameters.</p>
''', ['L pp. 1, 4, quantitative toy specialization'], ['Population sampling error versus privacy noise', 'Explicit sample-size dependence of utility'], [
    ('The sample mean has variance 1/(4n).', 'Each fair bit has squared centered value 1/4; independence cancels off-diagonal centered products when the mean is squared.'),
    ('The independent output-noise variance adds to sampling variance.', 'The cross term between the centered sample mean and independent centered Gaussian noise has expectation zero.'),
], requires=['calculate-an-amplified-training-budget'])

card('understand-what-an-accountant-certifies', 'An accountant matches a mechanism to a privacy bound', 'Utility and implementation', r'''
<p>Our calculation is a privacy accountant: it converts sampling, noise and step-count parameters into a total bound. More precise methods retain information discarded by one chosen per-step \((\varepsilon,\delta)\) pair.</p>
<p>Let \(p_D(y)\) be a noisy-gradient transcript’s density at \(y\) under \(D\). Density is probability per unit output volume: its value times a tiny region’s volume approximates that region’s probability. The privacy loss is \(\ln(p_D(y)/p_{D'}(y))\). Joint densities factor into conditional densities; dividing the products and taking logarithms gives a sum of per-step losses.</p>
<p>An accountant can track bounds on that whole loss distribution, then convert them to a final \((\varepsilon,\delta)\) guarantee. The lecture names advanced methods but does not supply their full formulas; a sharper numerical claim needs the corresponding theorem.</p>
<p>The theorem must match replacement adjacency, the actual sampler, clipping, noise normalization and all training accesses. A different sampling schedule changes the mechanism. Parameters entered into an accountant cannot substitute for checking those assumptions.</p>
''', ['L p. 7', 'A pp. 3, 6'], ['Privacy accounting as a theorem application', 'Scope of moment-based accounting'], [
    ('Log privacy losses add over an adaptive transcript.', 'The probability chain rule factors the joint law into conditional laws, and taking a logarithm turns the product ratio into a sum.'),
    ('An accountant’s result depends on the specified training mechanism.', 'The proved sensitivity, sampling amplification and composition steps each require their stated parameters and assumptions; changing the mechanism changes those premises.'),
], requires=['separate-sampling-error-from-privacy-noise'])

card('state-what-pretraining-is-protected', 'Public pretraining changes the starting point', 'Utility and implementation', r'''
<p>A practical strategy starts with parameters pretrained on separate public data, then applies DP-SGD to the protected dataset. Learned features can give the private optimization a useful starting point.</p>
<p>If pretraining is independent of protected records, its parameters are fixed in the neighboring comparison. The conditional update proof therefore still applies and protects the fine-tuning records.</p>
<p>If initialization was trained nonprivately on those same protected records, it can instead change between neighboring datasets. The required common starting point is missing, so this privacy argument cannot simply be reused.</p>
<p>The guarantee remains central: a trusted trainer computes individual gradients and privatizes their aggregate. In our toy at \(\theta=0,C=1\), the clipped gradient is \(-y\). Sending it to an untrusted collector reveals the label exactly. The proved interface releases the randomized aggregate or final model, while those individual computations remain internal.</p>
''', ['L p. 7, central learning and pretraining'], ['Data-independent initialization and pretraining scope', 'Central versus local protection'], [
    ('Independent public pretraining can be fixed in the neighboring comparison.', 'Its parameters are unchanged by replacing a protected fine-tuning record, satisfying the initialization premise of the conditional proof.'),
    ('The analysis does not make raw per-example gradients locally private.', 'Those gradients are deterministic private-data computations; privacy was proved only after clipping, averaging and Gaussian randomization inside a trusted trainer.'),
], requires=['understand-what-an-accountant-certifies'])

card('connect-the-proof-to-implementation', 'Implement the mechanism the proof analyzes', 'Utility and implementation', r'''
<p>DP-SGD needs each example’s norm before averaging. Clipping only the average computes a different function, as our counterexample showed.</p>
<p>Naively storing \(m\) gradients of \(d\) coordinates uses \(md\) numbers; their aggregate uses only \(d\). This explains one source of overhead. More efficient computation must still preserve individual clipping and the calibrated noisy aggregate.</p>
<p>A lower \(C\) changes more gradients; a higher \(C\) enlarges the sensitivity bound and required noise. This creates a utility tradeoff, without a universally best threshold.</p>
<p>The proof uses public clipping and step-size rules and a fixed maximum step count. Stopping early using private outputs stays within that accounted maximum. Inspecting additional raw private losses to choose settings adds a data access requiring its own argument. Post-processing covers choices based solely on saved private releases.</p>
''', ['L p. 7, implementation and utility discussion'], ['Per-example computational overhead', 'Tuning and stopping within the analyzed interface'], [
    ('Naively storing per-example gradients uses md scalar entries.', 'There are m examples and each gradient has d coordinates; their average has only d coordinates.'),
    ('Raw-data-based tuning is not automatically post-processing.', 'Its choices use information beyond the saved private release, violating the premise used to preserve privacy through a fixed output transformation.'),
], requires=['state-what-pretraining-is-protected'])
