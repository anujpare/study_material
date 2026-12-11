"""Private learning as a connected, forty-card chapter with explicit first-reading prerequisites."""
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
    r'The source writes projection onto a parameter set without specifying the geometric assumptions that make the nearest point unique. The teaching sequence explicitly supplies a nonempty closed convex set before applying that standard projection result.',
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



card('learn-a-rule-from-records', 'What does training a model actually choose?', 'Learning before privacy', r'''
<p>Suppose we want to predict a student's score from information available beforehand. Write \(x\) for that information and \(y\) for the observed score, called the <strong>label</strong>. A training record contains both. With \(n\) records, our dataset is</p>
\[\begin{gathered}D=\\ \bigl((x_1,y_1),\ldots,(x_n,y_n)\bigr).\end{gathered}\]
<p>The subscript \(i\) identifies a record. A model \(f_{\boldsymbol\theta}(x)\) uses adjustable numbers \(\boldsymbol\theta\) to produce a prediction. Here \(\boldsymbol\theta\in\mathbb R^d\) means a vector: a list of \(d\) real numbers. <strong>Training</strong> chooses these numbers from \(D\); prediction uses the chosen model on another input.</p>
<p>We will first study a model with just one adjustable number:</p>
\[f_\theta(x)=\theta.\]
<p>It predicts the same score for everyone, so it deliberately ignores \(x\). Predicting a numerical value is called regression. Assume scores lie in \([0,1]\), and use training labels \((0,0,1)\). The parameter \(\theta\) is one number, so it is not bold.</p>
<p>Which prediction best fits these records? Does it work on new records? Could publishing it reveal someone's training label? These questions will lead from ordinary learning to private learning.</p>
''', ['L p. 1'], ['Records, labels, models and parameter vectors', 'Constant-regression running example'], [
    ('Training selects parameters rather than a new input.', 'The dataset supplies observed input-label pairs; the chosen parameter list determines the function later evaluated on another input.'),
    ('The running example is scalar regression.', 'Its explicitly specified prediction is the single real number theta, independent of x, for labels in the interval [0,1].'),
])

card('measure-loss-in-the-population', 'Measure prediction error on a new example', 'Learning before privacy', r'''
<p>A <strong>loss</strong> \(\ell(\boldsymbol\theta,x,y)\) penalizes the model's prediction on a labeled example \((x,y)\). For our constant predictor, choose</p>
\[\ell(\theta,x,y)=\tfrac12(\theta-y)^2.\]
<p>Both overprediction and underprediction give positive squared error. The factor \(1/2\) will simplify a later derivative; scaling all losses by a positive constant keeps the best-fitting parameters the same. For classification, which predicts a category, another loss is \(1\) for a wrong answer and \(0\) for a correct one.</p>
<p>A <strong>distribution</strong> \(\mathcal P\) specifies the probabilities of possible examples. The notation \((X,Y)\sim\mathcal P\) means that a fresh example is randomly selected according to these probabilities. At a fixed parameter, define</p>
<section class="statement"><h2>Population risk · Eq. (1)</h2>
\[\begin{gathered}L(\boldsymbol\theta)\\
=\mathbb E_{(X,Y)\sim\mathcal P}[\ell(\boldsymbol\theta,X,Y)].\end{gathered}\]</section>
<p>The expectation \(\mathbb E\) is a probability-weighted average. For discrete examples, multiply each possible loss by its probability and add. If \(Y=0\) and \(Y=1\) each have probability \(1/2\), our predictor has</p>
\[L(\theta)=\tfrac14\theta^2+\tfrac14(\theta-1)^2.\]
<p>Each quarter combines probability \(1/2\) with the loss's factor \(1/2\).</p>
''', ['L p. 1, Eq. (1)'], ['Loss, distribution and expectation', 'Population risk'], [
    ('Population risk holds the parameter fixed and averages over a fresh example.', 'The distribution specifies example probabilities, and expectation is introduced as multiplying each resulting loss by its probability and adding.'),
    ('The two population-loss coefficients are one quarter.', 'Both label probabilities and the squared-loss coefficient equal one half, so each weighted coefficient is their product.'),
], requires=['learn-a-rule-from-records'], boxes=['population-risk'])

card('fit-the-observed-sample', 'Fit the observed sample', 'Learning before privacy', r'''
<p>We specified population probabilities to calculate our example. In practice, they are unknown. We instead have \(n\) records drawn independently from the same distribution: one draw does not change another's probabilities. This is <strong>independent and identically distributed</strong> (i.i.d.) sampling.</p>
<p>We estimate population risk by averaging the observed losses. The symbol \(\sum_{i=1}^n\) adds one term per record:</p>
<section class="statement"><h2>Empirical risk · Eq. (2)</h2>
\[\begin{gathered}\widehat L_D(\boldsymbol\theta)\\
=\frac1n\sum_{i=1}^n\ell(\boldsymbol\theta,x_i,y_i).\end{gathered}\]
<p>The hat marks a sample estimate; \(D\) identifies the sample.</p>
<h2>Empirical risk minimization · Eq. (3)</h2>
\[\boldsymbol\theta^\ast\in\arg\min_{\boldsymbol\theta\in\Theta}\widehat L_D(\boldsymbol\theta).\]</section>
<p>The set \(\Theta\) contains allowed parameters. The expression \(\arg\min\) returns parameters attaining the smallest loss, not the loss value. If several minimize it, a rule chooses one.</p>
<p>This procedure is <strong>ERM</strong>. For labels \((0,0,1)\), its objective is</p>
\[\widehat L_D(\theta)=\frac{2\theta^2+(\theta-1)^2}{6}.\]
<p>The denominator combines three records with the loss's factor \(1/2\). A small training loss does not guarantee small population loss.</p>
''', ['L p. 2, Eqs. (2)–(3)'], ['Independent sampling and empirical risk', 'Allowed parameters and ERM'], [
    ('The example empirical risk has denominator six.', 'The three half-squared losses are added and divided by three, yielding two zero-label terms and one unit-label term.'),
    ('Argmin specifies parameters rather than the smallest objective value.', 'The prose distinguishes the returned parameter set from its loss and requires a selection rule if several parameters attain the minimum.'),
], requires=['measure-loss-in-the-population'], boxes=['empirical-risk', 'erm'])

card('solve-the-small-erm-problem', 'Derive the best constant prediction', 'Learning before privacy', r'''
<p>Let \(\overline y=\frac1n\sum_i y_i\), the average training label. To see why this is the best constant prediction, write each error as \((\theta-\overline y)+(\overline y-y_i)\), then expand its square:</p>
\[\begin{gathered}(\theta-y_i)^2\\
=(\theta-\overline y)^2\\
+2(\theta-\overline y)(\overline y-y_i)\\
+(\overline y-y_i)^2.
\end{gathered}\]
<p>When we add over records, the middle terms cancel. Their common factor multiplies</p>
\[\begin{gathered}\sum_i(\overline y-y_i)\\=n\overline y-\sum_i y_i=0.\end{gathered}\]
<p>The first term occurs \(n\) times. Dividing the total by \(2n\), as the empirical loss requires, gives</p>
\[\widehat L_D(\theta)=\tfrac12(\theta-\overline y)^2+K_D,\]
<p>where \(K_D=\frac1{2n}\sum_i(\overline y-y_i)^2\) does not depend on \(\theta\). Only the first square changes when we choose another prediction. It is nonnegative and becomes zero exactly at \(\theta=\overline y\).</p>
<p>Therefore the unique unconstrained minimizer is \(\theta^\ast=\overline y\). For our labels, \(\overline y=1/3\), and substituting gives \([2/9+4/9]/6=1/9\) training loss. We obtained this result using algebra alone.</p>
''', ['L p. 2, original squared-loss derivation'], ['Explicit square expansion', 'Mean as the unique constant-regression optimum'], [
    ('Centering each error on the sample mean cancels the middle terms.', 'The full square expansion is shown, and its common cross-term factor multiplies n times the mean minus the label sum, which is zero.'),
    ('The best unconstrained constant prediction is the mean.', 'After division by 2n the sole parameter-dependent term is half a nonnegative square, which reaches zero only at the mean.'),
], requires=['fit-the-observed-sample'])

card('check-generalization-separately', 'Compare training and population loss', 'Learning before privacy', r'''
<p>The sample optimum is \(1/3\), with loss \(1/9\). Under the population's equal label weights, the same mean argument gives optimal prediction \(1/2\). Our training choice has population loss</p>
\[\begin{gathered}L(1/3)=\tfrac14(1/9+4/9)\\=5/36.\end{gathered}\]
<section class="statement"><h2>Generalization gap · Eq. (4)</h2>
\[\bigl|L(\boldsymbol\theta^\ast)-\widehat L_D(\boldsymbol\theta^\ast)\bigr|.\]</section>
<p>Absolute value measures the difference's size. Here it is \(5/36-4/36=1/36\). Extra zeros in the sample pulled the prediction below the population optimum.</p>
''' + risk_lab() + r'''
<p><strong>Overfitting</strong> means fitting sample-specific features that do not carry to new records. An independent test set is not used for training; its average loss estimates population performance. These curves illustrate our example, not a general error bound.</p>
''', ['L p. 2, Eq. (4)'], ['Training versus population performance', 'Generalization gap and test data'], [
    ('The example gap equals one thirty-sixth.', 'Evaluate population loss at the training mean and subtract the previously calculated training loss using a common denominator.'),
    ('The population optimum differs from the training optimum.', 'The previous weighted-mean minimization uses population label weights one half each, yielding one half rather than the sample mean one third.'),
], requires=['solve-the-small-erm-problem'], boxes=['generalization-gap'])

card('regularize-without-assuming-uniqueness', 'Penalize large parameter values', 'From fitting to private fitting', r'''
<p>To prefer smaller parameters as well as a good training fit, we can add a <strong>regularizer</strong>: a penalty on parameter values. The \(\ell_2\) penalty sums their squares. For our scalar model, choose a public penalty strength \(\lambda\ge0\) and set</p>
\[F_D(\theta)=\widehat L_D(\theta)+\tfrac\lambda2\theta^2.\]
<p>Expanding the empirical loss and collecting its quadratic and linear terms gives</p>
\[F_D(\theta)=\tfrac{1+\lambda}{2}\theta^2-\overline y\theta+K.\]
<p>Here \(K\) is independent of \(\theta\). Completing the square gives</p>
\[\begin{gathered}F_D(\theta)\\
=\tfrac{1+\lambda}{2}\left(\theta-\frac{\overline y}{1+\lambda}\right)^2\\+K',\\
K'=K-\frac{\overline y^2}{2(1+\lambda)}.
\end{gathered}\]
<p>Expanding this square recovers the preceding expression. Its positive coefficient makes the unique minimum \(\theta_\lambda^\ast=\overline y/(1+\lambda)\), closer to zero as \(\lambda\) grows.</p>
<p>A function is <strong>convex</strong> when the line segment joining any two graph points lies on or above its graph. Convexity alone does not ensure uniqueness: a constant function is convex and every parameter minimizes it. Here the positive square coefficient proves uniqueness. Regularization changes our preferred fit; privacy still needs its own guarantee.</p>
''', ['L pp. 2–3'], ['Regularization and its exact optimum', 'Convexity versus uniqueness'], [
    ('The regularized optimum is the sample mean divided by 1+lambda.', 'Collect the quadratic coefficient, display the completed square and its adjusted constant, and minimize the positive squared term.'),
    ('Convexity alone does not prove a unique optimum.', 'The graph-segment definition is followed by a constant-function counterexample.'),
], requires=['check-generalization-separately'])

card('randomized-training-probabilities', 'Read output probabilities', 'From fitting to private fitting', r'''
<p>With fixed records and a fixed fitting rule, exact fitting can return the same answer every time. A <strong>randomized</strong> algorithm makes random choices, so repeated runs may publish different models.</p>
<p>Write \(M(D)\) for the published model from dataset \(D\). Here we hold \(D\) fixed and randomize only the algorithm. We are not averaging over different training samples.</p>
<p>An <strong>event</strong> \(E\) is a set of outputs we could observe. For a scalar prediction, we might choose \(E=[0.6,1]\). Then</p>
\[\Pr[M(D)\in E]\]
<p>means the probability that randomized training publishes a value in this interval. More generally, an event can specify any measurable set of model parameters: a set to which the output distribution assigns a probability.</p>
<p>Privacy will compare this probability on two datasets that differ in one person's record. The event stays the same in both comparisons. If a particular observation is much more likely with one record than with its replacement, that observation can help distinguish those two possibilities.</p>
''', ['L pp. 2–3', 'A p. 2, privacy-definition prerequisite'], ['Fixed input versus algorithm randomness', 'Observable output events'], [
    ('Randomized privacy probabilities do not average over changing training datasets.', 'The prose explicitly fixes D and varies only the algorithm choices across hypothetical reruns.'),
    ('An event compares the same observable condition on both datasets.', 'The interval example is defined as a fixed set of model outputs before introducing a neighboring-data comparison.'),
], requires=['regularize-without-assuming-uniqueness'])

card('state-the-private-training-target', 'Protect the published model', 'From fitting to private fitting', r'''
<p>Call \(D,D'\) <strong>neighbors</strong>, written \(D\sim D'\), when they have the same size and differ by replacement of at most one complete record. A randomized trainer is \((\varepsilon,\delta)\)-differentially private when, for <em>every</em> neighboring pair and <em>every</em> output event \(E\),</p>
\[\begin{gathered}\Pr[M(D)\in E]\\
\le e^\varepsilon\Pr[M(D')\in E]+\delta.\end{gathered}\]
<p>The number \(e\approx2.718\) is the base of the exponential. The parameter \(\varepsilon\ge0\) allows a multiplicative factor \(e^\varepsilon\); \(0\le\delta<1\) adds a small absolute allowance to the probability bound. Smaller values require closer probabilities. Because every ordered neighboring pair is covered, the reverse inequality also applies. The parameter \(\delta\) does not mark individual executions as private or nonprivate.</p>
<p>For one training label, exact fitting publishes \(\theta^\ast=y_1\). Compare label zero with label one and choose \(E=\{0\}\). The event probabilities are one and zero, so privacy would require \(1\le\delta\), which fails.</p>
<p>A trusted trainer may access raw records; this guarantee concerns the released model. We will examine three places to introduce randomness: the fitted answer, the objective, and the updates used to optimize it.</p>
''', ['L pp. 2–3', 'A p. 2'], ['Exact record-level approximate DP', 'Why exact model fitting can disclose a record'], [
    ('The target controls every model event in both neighboring directions.', 'Both universal quantifiers and ordered-pair symmetry are stated, followed by separate meanings of the multiplicative and additive parameters.'),
    ('One-record exact fitting violates the stated guarantee.', 'The model equals the training label; the same singleton event has probabilities one and zero under the two explicit neighboring inputs.'),
], requires=['randomized-training-probabilities'])

card('understand-gaussian-noise', 'Describe the random number added to an answer', 'From fitting to private fitting', r'''
<p>To obscure an exact fitted value, we will add a random real number \(Z\). The notation</p>
\[Z\sim\mathcal N(0,\sigma^2),\qquad\sigma>0,\]
<p>means that \(Z\) follows a <strong>Gaussian</strong>, or normal, distribution centered at zero. Positive and negative noise have equal probability; small magnitudes occur more often than very large ones.</p>
<p>Gaussian noise can take any real value. Its <strong>density</strong> \(p(z)\) is not the probability of one exact value. Instead, the area under its curve across an interval gives the probability of landing in that interval. Here the density is</p>
\[p(z)=\frac1{\sigma\sqrt{2\pi}}\exp\left(-\frac{z^2}{2\sigma^2}\right).\]
<p>Here \(\exp(u)=e^u\). The squared exponent makes the curve symmetric, and makes its height decrease away from zero. The front factor makes its total area one.</p>
<p>Its mean is \(\mathbb E[Z]=0\). Its variance is \(\mathbb E[Z^2]=\sigma^2\), the average squared distance from that mean; the square root \(\sigma\) is its standard deviation. Multiplying \(Z\) by a positive number multiplies this distance scale by that number. We still need a theorem to choose a scale large enough for privacy.</p>
''', ['A p. 4, Definition 4', 'L pp. 3–4'], ['Gaussian sampling and density', 'Noise mean, variance and standard deviation'], [
    ('The Gaussian distribution treats positive and negative errors symmetrically.', 'Its density depends on z squared, so opposite values have equal density and larger magnitudes have smaller density.'),
    ('Standard deviation describes the noise scale rather than its variance.', 'Variance is the expected squared distance from the zero mean, and standard deviation is explicitly its square root.'),
], requires=['state-the-private-training-target'])

card('calibrate-output-perturbation', 'Turn output noise into a privacy guarantee', 'From fitting to private fitting', r'''
<p>Noise must cover the largest change one replaced record can cause. This maximum change is the fitted answer's <strong>sensitivity</strong>. Our regularized answer is \(\theta_\lambda^\ast=\overline y/(1+\lambda)\). When label \(y_j\) is replaced by \(y_j'\), unchanged labels cancel:</p>
\[\begin{gathered}
|\theta_\lambda^\ast(D)-\theta_\lambda^\ast(D')|\\
=\frac{|y_j-y_j'|}{n(1+\lambda)}\\
\le\frac1{n(1+\lambda)}=\Delta.
\end{gathered}\]
<p>The inequality uses \(y_j,y_j'\in[0,1]\). Replacing zero by one attains it, so \(\Delta\) is the exact sensitivity.</p>
<section class="statement"><h2>Supplied Gaussian-mechanism theorem</h2><p>For sensitivity at most \(\Delta\), \(0<\varepsilon\le1\), and \(0<\delta<1\), release</p>
\[\begin{gathered}\widetilde\theta=\theta_\lambda^\ast+Z,\\ Z\sim\mathcal N(0,\sigma^2),\\
\sigma=\frac\Delta\varepsilon\sqrt{2\ln(1.25/\delta)}.
\end{gathered}\]
<p>The release is \((\varepsilon,\delta)\)-DP.</p></section>
<p>The natural logarithm \(\ln(a)\) is the exponent giving \(e^{\ln(a)}=a\). We apply this supplied theorem to our proved sensitivity; we are not proving the theorem's calibration constant here.</p>
<p>This is <strong>output perturbation</strong>: fit, then add calibrated noise. For a larger model, finding the fitted parameters' sensitivity may be difficult even when fitting itself is possible.</p>
''', ['L p. 3', 'A p. 4, Gaussian mechanism theorem'], ['Output sensitivity for regularized ERM', 'Calibrated output perturbation'], [
    ('The fitted scalar has sensitivity 1/[n(1+lambda)].', 'The difference of two sample means cancels all unchanged labels; the remaining label difference is bounded by one and can equal one.'),
    ('The output release meets approximate DP.', 'Substitute the proved sensitivity into the supplied Gaussian theorem while stating its epsilon and delta conditions and the actual released quantity.'),
], requires=['understand-gaussian-noise'])

card('derive-a-derivative-from-a-change', 'Derive the loss derivative', 'Understanding optimization steps', r'''
<p>Larger models often require repeated improvements to a current guess. We need to know which small change reduces loss.</p>
<p>Hold an example \((x,y)\) fixed and change our scalar parameter by \(h\). Our predictor ignores \(x\), so only \(\theta\) and \(y\) appear inside the square. Expanding it gives</p>
\[\begin{gathered}(\theta+h-y)^2\\
=(\theta-y)^2\\+2h(\theta-y)+h^2.
\end{gathered}\]
<p>Multiply by \(1/2\), then subtract the old loss:</p>
\[\begin{gathered}\ell(\theta+h,x,y)-\ell(\theta,x,y)\\
=h(\theta-y)+\tfrac12h^2.\end{gathered}\]
<p>For \(h\ne0\), divide by \(h\). The loss change per unit parameter change is \((\theta-y)+h/2\). As \(h\) approaches zero, the extra term vanishes. The remaining rate is the <strong>derivative</strong>:</p>
\[\frac{\partial\ell}{\partial\theta}=\theta-y.\]
<p>A positive derivative means a sufficiently small increase raises the loss, while a decrease lowers it; a negative derivative reverses these directions. Averaging the derivatives gives</p>
\[\frac{\partial\widehat L_D}{\partial\theta}=\theta-\overline y.\]
<p>We used the fact that the derivative of a finite sum is the sum of its derivatives. This rate becomes zero at the mean, matching our earlier algebraic optimum.</p>
''', ['L pp. 3–4, calculus prerequisite'], ['Derivative from a difference quotient', 'Derivative of an empirical average'], [
    ('The squared-loss derivative is theta minus y.', 'Expand the changed square, subtract the original loss, divide by the nonzero increment and let the remaining h/2 term vanish.'),
    ('The empirical derivative is theta minus the sample mean.', 'Apply the finite-sum derivative rule to the n terms theta-y_i and divide their sum by n.'),
], requires=['calibrate-output-perturbation'])

card('choose-a-descent-step', 'Use the slope to improve a current prediction', 'Understanding optimization steps', r'''
<p>The training-loss slope at \(\theta\) is \(g=\theta-\overline y\). To move toward smaller loss, <strong>gradient descent</strong> subtracts this slope, multiplied by a chosen step size \(\eta\ge0\):</p>
\[\theta_{\mathrm{next}}=\theta-\eta g.\]
<p>The number \(\eta\) is the <strong>learning rate</strong>. To check when the step really helps, substitute \(g\) and subtract the optimum from both sides:</p>
\[\begin{gathered}
\theta_{\mathrm{next}}-\overline y\\
=\theta-\eta(\theta-\overline y)-\overline y\\
=(1-\eta)(\theta-\overline y).
\end{gathered}\]
<p>When \(0<\eta<2\), we have \(|1-\eta|<1\), so the distance to the optimum shrinks. The earlier formula \(\widehat L_D=\frac12(\theta-\overline y)^2+K_D\) then proves that loss decreases unless we are already optimal.</p>
''' + descent_lab() + r'''
<p>For this particular quadratic, \(\eta=1\) reaches the mean immediately. A value above two increases the distance instead. Thus the direction is useful, but a finite step still needs an appropriate size.</p>
''', ['L pp. 3–4, original exact descent example'], ['Learning rate and gradient-descent update', 'Exact decrease condition'], [
    ('The error contracts when the learning rate lies between zero and two.', 'The displayed substitution factors the next error as 1-eta times the old error; this factor has absolute value below one in that interval.'),
    ('Contracting the error reduces this training loss.', 'The proved objective is a positive multiple of the squared error plus a parameter-independent constant.'),
], requires=['derive-a-derivative-from-a-change'])

card('read-a-vector-gradient', 'Collect one slope for every parameter', 'Understanding optimization steps', r'''
<p>For a parameter vector \(\boldsymbol\theta\), the <strong>partial derivative</strong> \(\partial\ell/\partial\theta_j\) measures the loss change when coordinate \(j\) moves and all others stay fixed. Collect these rates into the <strong>gradient</strong>:</p>
\[\begin{gathered}\mathbf g=\nabla_{\boldsymbol\theta}\ell\\
=\left(\frac{\partial\ell}{\partial\theta_1},\ldots,
\frac{\partial\ell}{\partial\theta_d}\right).\end{gathered}\]
<p>For a differentiable loss, a small change \(\mathbf h\) gives approximate loss change \(\sum_jg_jh_j\): each coordinate contributes its slope times its movement. Choosing \(h_j=-\eta g_j\) gives \(-\eta\sum_jg_j^2\), which is negative for \(\eta>0\) unless every slope is zero. This explains the direction, without guaranteeing that an arbitrarily large step improves the loss.</p>
<p>The gradient's Euclidean <strong>norm</strong> is its length, obtained by adding squared coordinates and taking the square root:</p>
\[\|\mathbf g\|_2=\sqrt{g_1^2+\cdots+g_d^2}.\]
<p>At step \(t\), let \(\mathbf g_i=\nabla\ell(\boldsymbol\theta_t,x_i,y_i)\) be record \(i\)'s gradient. Differentiating the finite loss average coordinate by coordinate gives</p>
\[\nabla\widehat L_D(\boldsymbol\theta_t)=\frac1n\sum_i\mathbf g_i.\]
<p>Training will privatize this average of record contributions. The index \(t\) counts updates; \(i\) counts records.</p>
''', ['L pp. 3–4'], ['Partial derivatives, gradients and Euclidean norm', 'Gradient of a finite average'], [
    ('A negative-gradient movement predicts a decrease to first order.', 'Substitute each movement -eta g_j into the explicitly explained slope-times-movement sum, giving a negative sum of squares.'),
    ('The full gradient is the average of individual gradients.', 'Apply the previously stated finite-sum derivative rule separately to each parameter coordinate.'),
], requires=['choose-a-descent-step'])

card('perturb-the-objective-in-a-checkable-toy', 'Perturb the objective', 'Three locations for noise', r'''
<p>Could we randomize the fitting problem itself? <strong>Objective perturbation</strong> adds the lecture's linear term \(\mathbf b^\top\boldsymbol\theta=\sum_j b_j\theta_j\): multiply each parameter by a random coefficient, then add. The transpose \(\top\) turns the column \(\mathbf b\) into a row for this product.</p>
<p>For our scalar model, draw \(b\) independently of the records and minimize</p>
\[F_D(\theta)+b\theta.\]
<p>The added term has slope \(b\). The whole derivative is therefore \((1+\lambda)\theta-\overline y+b\). Setting it to zero and dividing by \(1+\lambda\) gives</p>
\[\begin{gathered}
(1+\lambda)\widetilde\theta=\overline y-b,\\
\widetilde\theta=\theta_\lambda^\ast-\frac b{1+\lambda}.
\end{gathered}\]
<p>The positive quadratic coefficient is unchanged, so this is the unique minimum. Choose \(b\sim\mathcal N(0,s^2)\), where</p>
\[s=\frac1{n\varepsilon}\sqrt{2\ln(1.25/\delta)}.\]
<p>Gaussian symmetry and scaling make the output noise's standard deviation \(s/(1+\lambda)\). This equals our calibrated output-perturbation scale, so the same privacy guarantee follows under the same conditions. For other objectives, the optimizer may depend differently on the random coefficient; their privacy needs a separate proof.</p>
''', ['L p. 3, explicit quadratic specialization', 'CMS, scope correction'], ['Meaning of a random linear objective term', 'Exact Gaussian objective perturbation for a quadratic'], [
    ('The perturbed optimizer equals the regularized mean plus scaled coefficient noise.', 'Using the lecture coefficient b directly, the derivative equation is solved by division by positive 1+lambda; the retained positive quadratic coefficient establishes the unique minimum.'),
    ('The chosen coefficient distribution gives the previously calibrated private output law.', 'Gaussian symmetry and scaling give standard deviation s/(1+lambda); the defined s includes 1/n and reproduces the proved output calibration.'),
], requires=['read-a-vector-gradient'])

card('project-onto-allowed-parameters', 'Keep an update inside the allowed parameter set', 'Three locations for noise', r'''
<p>An optimization problem may restrict its allowed parameters to a public set \(\Theta\). A noisy step can leave that set. <strong>Projection</strong> brings it back by choosing the allowed point closest to the proposed vector \(\mathbf v\):</p>
\[\begin{gathered}\Pi_\Theta(\mathbf v)\\
=\arg\min_{\boldsymbol\theta\in\Theta}\|\boldsymbol\theta-\mathbf v\|_2.\end{gathered}\]
<p>We already know \(\arg\min\) selects a minimizing parameter and the norm measures distance. For a scalar constraint \(\Theta=[0,1]\), a proposal \(1.2\) becomes \(1\), a proposal \(-0.3\) becomes \(0\), and \(0.6\) stays unchanged.</p>
<p>To make the nearest point unique, we assume a nonempty closed convex set. <strong>Nonempty</strong> means at least one point is allowed. <strong>Closed</strong> means the boundary is included. <strong>Convex</strong> means every line segment between allowed points stays in the set. This describes the allowed points, whereas convexity of a function describes its graph.</p>
<p>For such sets, nearest-point projection is well-defined and unique; this standard geometric fact is supplied here. Our interval example shows the operation directly. Projection enforces the parameter restriction. To protect data, the proposed direction must already have been made private.</p>
''', ['L p. 4, Algorithm 1 prerequisite'], ['Projection onto an allowed set', 'Closed convex sets versus convex functions'], [
    ('Projection enforces the public constraint by a nearest-point choice.', 'The displayed minimization specifies Euclidean distance, and three interval cases show exactly which value is selected.'),
    ('Projection alone is not a privacy mechanism.', 'It only restricts the proposed output to a public set; no randomization or neighboring-record sensitivity argument has yet been supplied.'),
], requires=['perturb-the-objective-in-a-checkable-toy'])

card('project-a-noisy-gradient-step', 'Projected gradient descent', 'Three locations for noise', r'''
<p>The third noise placement is inside the optimization updates. Choose an initial parameter \(\boldsymbol\theta_0\) independently of protected records, a learning rate \(\eta\), a number of steps \(T\), and a noise scale \(\sigma\).</p>
<section class="statement"><h2>Algorithm 1 · Private Projected Gradient Descent</h2><p>For \(t=0,\ldots,T-1\), compute</p>
\[\begin{gathered}
\mathbf g_t=\frac1n\sum_i\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\
\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\mathbf v_t=\boldsymbol\theta_t-\eta(\mathbf g_t+\mathbf Z_t),\\
\boldsymbol\theta_{t+1}=\Pi_\Theta(\mathbf v_t).
\end{gathered}\]
<p>Use fresh independent noise at each step and release \(\boldsymbol\theta_T\).</p></section>
<p>The vector \(\mathbf0\) has only zero coordinates. The identity matrix \(\mathbf I_d\) has diagonal entries one and other entries zero. The Gaussian expression means \(d\) independent zero-mean noise coordinates, each with variance \(\sigma^2\). The vector \(\mathbf v_t\) is the proposed update before projection.</p>
<p>This recipe needs a valid sensitivity bound on \(\mathbf g_t\) to choose \(\sigma\). Updating, projecting, and combining steps also need privacy arguments. We will supply these arguments, and use <em>clipped</em> record gradients when raw gradients lack the required bound.</p>
''', ['L p. 4, Algorithm 1'], ['Full projected-gradient algorithm', 'Multivariate independent Gaussian noise'], [
    ('The displayed procedure averages gradients, adds noise, updates and projects in the lecture order.', 'All four operations are shown with their locally defined vectors and a data-independent initializer.'),
    ('The procedure is not certified private by the mere appearance of noise.', 'The text explicitly leaves calibration contingent on a valid raw-gradient sensitivity bound and distinguishes the later clipped variant.'),
], requires=['project-onto-allowed-parameters'], boxes=['projected-gd'])

card('bound-record-influence-not-just-curvature', 'Compare the two kinds of change', 'Bounding one update', r'''
<p>Privacy compares replacing a record at fixed current parameters. Smoothness compares moving the parameter while holding the record fixed.</p>
<p>Our squared-loss gradient is \(g(\theta,y)=\theta-y\). For a fixed label and two parameters,</p>
\[\begin{gathered}|g(\theta,y)-g(\theta',y)|\\=|\theta-\theta'|.\end{gathered}\]
<p>Thus moving the parameter by a small amount moves its gradient by the same amount. A bound on this rate of gradient change is what <strong>smoothness</strong> describes.</p>
<p>Now hold \(\theta=0\) fixed and change the record. The gradient becomes \(-y\). If we had not bounded the labels, arbitrarily large labels could produce arbitrarily large gradients despite the preceding smoothness property. Our earlier restriction \(y\in[0,1]\) was a separate assumption about records.</p>
<p>Similarly, a nonconvex objective violates the graph-segment condition introduced earlier; that statement alone does not say its derivatives are discontinuous. Neural networks need not have conveniently bounded record contributions. We will therefore enforce such a bound directly, by shortening each overly large gradient before averaging.</p>
''', ['L pp. 4–5, source clarification'], ['Parameter smoothness versus record influence', 'Reason for enforcing bounded contributions'], [
    ('Smoothness in the parameter does not imply bounded gradients across records.', 'The explicit theta-y example has unit gradient-change rate in theta but unbounded magnitude at theta=0 if labels are unrestricted.'),
    ('Clipping addresses the privacy comparison that is actually needed.', 'The next operation bounds each record contribution at every fixed current parameter, independently of whether optimization has a unique minimum.'),
], requires=['project-a-noisy-gradient-step'])

card('clip-each-gradient-before-averaging', 'Clip each record’s gradient', 'Bounding one update', r'''
<p>Choose a public length limit \(C>0\). <strong>Clipping</strong> leaves shorter gradients unchanged and shortens longer ones. Write \(\mathbf g_i^{\mathrm c}\) for the result on record \(i\):</p>
\[\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}}.\]
<p>The maximum selects the larger denominator. For length at most \(C\), the factors \(C\) cancel and the vector is unchanged. Otherwise \(C/\|\mathbf g_i\|_2\) multiplies every coordinate, preserving the direction and reducing the length to exactly \(C\).</p>
''' + clipping_lab() + r'''
<p>At \(C=2\), the original mean \((3,1)\) becomes \((1,1)\). The coordinate ratio changes from three to one, so the average direction changes. Bounding record influence can therefore alter the training updates.</p>
''', ['L p. 5, gradient-clipping figure'], ['Individual norm clipping', 'How clipping changes an average direction'], [
    ('Clipping guarantees every output gradient has norm at most C.', 'The two maximum-denominator cases are evaluated, using the fact that multiplying every coordinate by a positive factor multiplies Euclidean length by that factor.'),
    ('Clipping can change the mean direction rather than merely its length.', 'The numerical pair gives original mean (3,1) and clipped mean (1,1), whose coordinate ratios differ.'),
], requires=['bound-record-influence-not-just-curvature'])

card('prove-the-clipped-mean-sensitivity', 'Prove how much one replaced record can move the average', 'Bounding one update', r'''
<p>Fix the current parameter vector and average \(m\) clipped gradients:</p>
\[\overline{\mathbf g}(D)=\frac1m\sum_{i=1}^m\mathbf g_i^{\mathrm c}.\]
<p>For full-batch training, \(m=n\). Compare two size-\(m\) datasets differing only at record \(j\). All other records are evaluated at the same parameters, so their gradients are identical and cancel:</p>
\[\begin{gathered}\overline{\mathbf g}(D)-\overline{\mathbf g}(D')\\
=\frac{\mathbf g_j^{\mathrm c}-\mathbf g_j^{\mathrm c\prime}}m.\end{gathered}\]
<p>The prime marks the replacement record's gradient. The distance between two vectors cannot exceed the sum of their distances from zero. This is the <strong>triangle inequality</strong>: traveling through zero cannot shorten the direct distance. Therefore</p>
\[\begin{gathered}
\|\overline{\mathbf g}(D)-\overline{\mathbf g}(D')\|_2\\
\le\frac{\|\mathbf g_j^{\mathrm c}\|_2+\|\mathbf g_j^{\mathrm c\prime}\|_2}{m}\\
\le\frac{2C}{m}.
\end{gathered}\]
<p>Each of the two remaining norms is at most \(C\). Opposite contributions of length \(C\) explain the factor two: replacing one by the other moves the sum by \(2C\), before division by \(m\).</p>
''', ['L p. 6, sensitivity calculation'], ['Cancellation of unchanged contributions', 'Replacement sensitivity 2C/m'], [
    ('Only the replaced record survives in the difference of averages.', 'Both datasets are evaluated at one fixed parameter, so every unchanged record produces the same summand on each side.'),
    ('The average has Euclidean sensitivity at most 2C/m.', 'Apply the stated triangle inequality to the remaining vector difference, insert the two clipping bounds and divide by m.'),
], requires=['clip-each-gradient-before-averaging'])

card('do-not-clip-only-the-average', 'Why clipping after averaging gives a weaker bound', 'Bounding one update', r'''
<p>Could we save work by averaging first and clipping only that average? The result still has length at most \(C\), but one record can now move it by \(2C\), with no division by \(m\).</p>
<p>Consider scalar gradients from a model where individual values may be large. Let the \(m-1\) unchanged gradients be zero. In neighboring inputs, let the remaining gradient be \(-mC\) or \(mC\). Their raw averages are</p>
\[\begin{gathered}\frac{-mC}{m}=-C,\\
\frac{mC}{m}=C.\end{gathered}\]
<p>Both already satisfy the average's clipping limit, so clipping them changes nothing. Their difference is \(2C\). For example, with \(m=4,C=1\), changing the one gradient from \(-4\) to \(4\) changes the final answer from \(-1\) to \(1\).</p>
<p>If we clip <em>each record first</em>, that same changed contribution becomes \(-C\) or \(C\). Its effect after averaging is then</p>
\[\left|\frac{-C}{m}-\frac C m\right|=\frac{2C}{m}.\]
<p>This is why the order is part of the privacy mechanism. Bounding only the aggregate does not establish the stronger individual-contribution sensitivity bound.</p>
''', ['L pp. 5–6, original clipping-order counterexample'], ['Individual versus aggregate clipping', 'Explicit sensitivity counterexample'], [
    ('Clipping only the average permits sensitivity 2C.', 'A single raw gradient changing from -mC to mC produces averages -C and C, both unchanged by aggregate clipping.'),
    ('Clipping each contribution first restores the division by m.', 'The changed contribution is limited to -C or C before averaging, so the two final means differ by 2C/m.'),
], requires=['prove-the-clipped-mean-sensitivity'])

card('calibrate-noise-on-the-average', 'Choose noise for the average, with explicit units', 'Bounding one update', r'''
<p>Our clipped average has Euclidean sensitivity at most \(2C/m\). The vector Gaussian theorem uses this Euclidean bound and independent Gaussian noise in every coordinate. Choose per-batch privacy parameters \(0<\varepsilon_b\le1\) and \(0<\delta_b<1\). Its calibration is</p>
\[\begin{gathered}
\widetilde{\mathbf g}=\overline{\mathbf g}+\mathbf Z,\\
\mathbf Z\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\sigma=\frac{2C}{m\varepsilon_b}\sqrt{2\ln(1.25/\delta_b)}.
\end{gathered}\]
<p>Thus \(\sigma\) is the noise standard deviation in <em>each coordinate of the average</em>; its square is the variance. We add subscript \(b\) to the lecture's \(\varepsilon,\delta\) to identify the batch guarantee.</p>
<p>Some implementations add noise \(\mathbf W\) to the sum first:</p>
\[\widetilde{\mathbf g}=\frac{\sum_i\mathbf g_i^{\mathrm c}+\mathbf W}{m}.\]
<p>To obtain the same output, choose \(\mathbf W=m\mathbf Z\). Each coordinate then has standard deviation \(\tau=m\sigma\). Dividing by \(m\) restores standard deviation \(\tau/m\) and variance \(\tau^2/m^2\), because squared distances scale by the square of the multiplier.</p>
<p>If a <strong>noise multiplier</strong> is defined as \(\nu=\tau/C\), the equivalent average-noise standard deviation is \(\nu C/m\). These conventions describe the same mechanism only when the normalization is handled consistently.</p>
''', ['L p. 6', 'A p. 4, vector Gaussian theorem'], ['Gaussian calibration for a clipped mean', 'Sum/mean and noise multiplier conventions'], [
    ('The specified vector release is private for a fixed batch and parameter.', 'Use the supplied Gaussian theorem with the proved Euclidean sensitivity 2C/m, locally specified epsilon/delta ranges and independent coordinate noise.'),
    ('Equivalent sum noise has m times the standard deviation.', 'Set W=mZ and divide the entire noisy sum by m; ordinary distances scale linearly and their squares scale quadratically.'),
], requires=['do-not-clip-only-the-average'])

card('condition-on-the-training-history', 'Fix the earlier outputs', 'Bounding one update', r'''
<p>Our sensitivity proof fixed the current parameters. During training, however, they depend on earlier private updates. Two runs on neighboring datasets may reach different parameters, making even unchanged records produce different gradients.</p>
<p>The composition theorem resolves this by examining the next step for <strong>every fixed earlier history</strong>: the initializer and the noisy directions already produced. Regard those values as given inputs to the next-step algorithm.</p>
<p>For example, after one unprojected update,</p>
\[\boldsymbol\theta_1=\boldsymbol\theta_0-\eta\widetilde{\mathbf g}_0.\]
<p>Fixing the initializer and first noisy direction fixes \(\boldsymbol\theta_1\). Later updates and public projections are determined in the same way.</p>
<p>Now compare \(D\) and \(D'\) using the <em>same</em> history. They have the same current parameter, so unchanged records give equal gradients. The cancellation proving sensitivity \(2C/m\) is valid again. Fresh sampling and Gaussian noise occur after this history.</p>
<p>Actual runs may produce different histories with different probabilities. Adaptive composition accounts for this; its premise is a next-step guarantee for every given history.</p>
''', ['L pp. 4, 6', 'A pp. 2, 6, adaptive composition premise'], ['Conditioning on an output history', 'Why unchanged gradients cancel during adaptive training'], [
    ('The sensitivity proof applies after any common specified history.', 'Data-independent initialization and the same prior noisy directions determine one current parameter, making unchanged records produce identical gradients.'),
    ('Conditioning is a proof requirement rather than equality of actual runs.', 'The prose explicitly allows different history probabilities while checking the next mechanism for each specified common history.'),
], requires=['calibrate-noise-on-the-average'])

card('preserve-privacy-through-an-update', 'Post-process a private direction', 'Bounding one update', r'''
<p>A randomized initializer may be included in the fixed history if it is independent of protected records. Its distribution reveals nothing about those records; fixing its value gives the same starting point for both datasets.</p>
<p>Fix the history, hence the current parameter. Let \(M(D)\) release the private noisy gradient, with update rule</p>
\[U(\mathbf v)=\boldsymbol\theta_t-\eta\mathbf v.\]
<p>For an output event \(E\), define the directions whose updates land there:</p>
\[G_E=\{\mathbf v:U(\mathbf v)\in E\}.\]
<p>An update lies in \(E\) exactly when its direction lies in \(G_E\). Apply the direction's guarantee:</p>
\[\begin{gathered}
\Pr[U(M(D))\in E]\\
=\Pr[M(D)\in G_E]\\
\le e^{\varepsilon_b}\Pr[M(D')\in G_E]\\+\delta_b.
\end{gathered}\]
<p>The last probability is \(\Pr[U(M(D'))\in E]\), proving update privacy. Including public projection in \(U\) gives the same argument.</p>
<p>This is <strong>post-processing</strong>: a fixed function of a private release preserves privacy. It may use public or fixed earlier information, but additional raw-data access needs a separate guarantee.</p>
''', ['L p. 4', 'A p. 2, post-processing'], ['Post-processing proved by corresponding events', 'Privacy of updates and projection'], [
    ('A parameter-update event inherits the noisy-gradient event inequality.', 'Define the exact set of directions mapped into that event, substitute it into the gradient guarantee and identify the same set on the neighboring dataset.'),
    ('Public projection preserves this argument.', 'It can be included in the same fixed map U; the corresponding direction set remains the same for both neighboring inputs.'),
], requires=['condition-on-the-training-history'])

card('choose-a-uniform-minibatch', 'Select a small random set of records', 'From gradient descent to DP-SGD', r'''
<p>Full-batch training processes all \(n\) records at every update. To reduce work, <strong>stochastic gradient descent</strong> selects a smaller random batch. In this chapter, choose an index set \(S\) of size \(m\), uniformly among all such subsets of \(\{1,\ldots,n\}\).</p>
<p>For \(n=4,m=2\), the six possibilities are</p>
\[\begin{gathered}
\{1,2\},\ \{1,3\},\ \{1,4\},\\
\{2,3\},\ \{2,4\},\ \{3,4\}.
\end{gathered}\]
<p>Each has probability \(1/6\). Record one appears in three possibilities, so its inclusion probability is \(3/6=m/n\). In general, symmetry gives every record the same inclusion rate; because each batch contains exactly \(m\) of \(n\) records, that rate is</p>
\[\rho=m/n.\]
<p>Sampling is <strong>without replacement within a batch</strong>: no record appears twice in the same index set. Each new training step draws a fresh batch independently, so records may return at later steps.</p>
<p>We will first show what this batch average estimates, then analyze its privacy. These arguments use this particular sampler; selecting batches by another rule requires checking its assumptions again.</p>
''', ['L pp. 5–6, Algorithm 2 sampler'], ['Uniform fixed-size sampling', 'Inclusion probability and repeated sampling'], [
    ('Every record is included with probability m/n.', 'The six-batch example counts occurrences explicitly; the general symmetry argument uses equal inclusion rates and exactly m inclusions per batch.'),
    ('Within-batch nonreplacement does not prevent later reuse.', 'The chapter distinguishes one subset, which has no duplicates, from fresh independently selected subsets at successive steps.'),
], requires=['preserve-privacy-through-an-update'])

card('estimate-a-gradient-with-a-random-batch', 'Find the expected batch average', 'From gradient descent to DP-SGD', r'''
<p>Fix the current parameters and each record contribution \(\mathbf v_i\). Only the sampled index set \(S\) is random. Define an <strong>indicator</strong> \(I_i\): it equals one when record \(i\) is selected and zero otherwise. Then</p>
\[\begin{gathered}\frac1m\sum_{i\in S}\mathbf v_i\\
=\frac1m\sum_{i=1}^n I_i\mathbf v_i.\end{gathered}\]
<p>Multiplication by \(I_i\) keeps selected terms and removes the others. Since its probability of being one is \(\rho=m/n\),</p>
\[\begin{gathered}\mathbb E[I_i]\\=1\cdot\rho+0\cdot(1-\rho)\\=\rho=m/n.\end{gathered}\]
<p>Averaging a sum equals summing the averages: distributing each batch's probability weight over its summands produces identical terms. This is <strong>linearity of expectation</strong>. Thus</p>
\[\begin{gathered}
\mathbb E\!\left[\frac1m\sum_{i\in S}\mathbf v_i\right]\\
=\frac1m\sum_i\mathbb E[I_i]\mathbf v_i\\
=\frac1n\sum_i\mathbf v_i.
\end{gathered}\]
<p>This is an <strong>unbiased</strong> estimate: its expected value equals the full average. Indicator independence was not needed.</p>
''', ['L pp. 5–6, minibatch prerequisite'], ['Indicators and linearity of expectation', 'Expected clipped-batch gradient'], [
    ('A sampled sum equals a full sum with indicator multipliers.', 'Each indicator is explicitly zero or one, removing exactly the records absent from the sample.'),
    ('The expected batch average is the full contribution average.', 'Compute each indicator expectation as m/n, explain linearity through the shared probability-weighted sum, and cancel m in the resulting expression.'),
], requires=['choose-a-uniform-minibatch'])

card('put-the-dpsgd-steps-together', 'Put DP-SGD together', 'From gradient descent to DP-SGD', r'''
<p>We can now assemble <strong>differentially private stochastic gradient descent</strong>, abbreviated DP-SGD. Fix public batch size \(m\), clipping limit \(C\), learning rate \(\eta\), and step count \(T\). Choose \(\boldsymbol\theta_0\) independently of the records, and use the calibrated average-noise scale \(\sigma\).</p>
<section class="statement"><h2>Algorithm 2 · DP-SGD</h2><p>At step \(t\), draw a fresh uniform size-\(m\) index set \(S_t\). This is the lecture's \(S\), indexed by step. For each \(i\in S_t\), calculate and clip its gradient:</p>
\[\begin{gathered}
\mathbf g_i=\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\
\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}},\\
\overline{\mathbf g}_t=\frac1m\sum_{i\in S_t}\mathbf g_i^{\mathrm c},\\
\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\boldsymbol\theta_{t+1}=\boldsymbol\theta_t-\eta(\overline{\mathbf g}_t+\mathbf Z_t).
\end{gathered}\]
<p>Repeat for \(t=0,\ldots,T-1\), then publish \(\boldsymbol\theta_T\).</p></section>
<p>The lecture overwrites \(\mathbf g_i\) after clipping; here superscript \(\mathrm c\) distinguishes the two values. The sampled average estimates the full <em>clipped</em> average, which may differ from the original gradient. Noise is fresh and independent of sampling and earlier noise. Batch indices and individual gradients remain internal. This algorithm has no projection step.</p>
''', ['L p. 6, Algorithm 2'], ['Complete DP-SGD procedure', 'Internal values and released model'], [
    ('The algorithm uses the mechanism previously analyzed component by component.', 'The equations place individual clipping before averaging, add independent coordinate noise to that average and perform the parameter update.'),
    ('The final model requires a sequence-level privacy analysis.', 'It depends on all T data accesses even though individual gradients and batch identities are not released.'),
], requires=['estimate-a-gradient-with-a-random-batch'], boxes=['dpsgd'])

card('work-through-one-noisy-update', 'Calculate every part of one DP-SGD update', 'From gradient descent to DP-SGD', r'''
<p>Return to labels \((0,0,1)\). Suppose the chosen batch is \(S_t=\{1,3\}\), giving labels zero and one. Let \(\theta_t=0.8\), \(C=0.5\), and \(\eta=0.4\).</p>
<p>Each scalar gradient is \(g_i=\theta_t-y_i\). They are \(0.8\) and \(-0.2\). Clipping limits the first to \(0.5\) and leaves the second unchanged. Their average is \((0.5-0.2)/2=0.15\). If the Gaussian draw is \(z=0.1\), the update is</p>
\[\begin{gathered}\theta_{t+1}\\
=0.8-0.4(0.15+0.1)\\=0.7.
\end{gathered}\]
''' + update_lab() + r'''
<p>The control lets us inspect possible noise values; the actual algorithm selects its noise from the calibrated distribution. One chosen execution explains the arithmetic. Its privacy guarantee comes from comparing whole output distributions on every neighboring input pair.</p>
''', ['L p. 6, original worked Algorithm 2 instance'], ['Explicit sampling-to-update calculation', 'Noise realization versus output distribution'], [
    ('The default update equals 0.7.', 'The prose calculates each derivative, clips it separately, averages the results, adds the selected noise, scales by the learning rate and subtracts from the current parameter.'),
    ('The slider is an arithmetic demonstration rather than a privacy test.', 'It selects one possible noise realization, whereas the previously stated definition compares full event probabilities for all neighboring inputs.'),
], requires=['put-the-dpsgd-steps-together'])

card('compose-the-conditional-releases', 'Compose the training steps', 'Accounting for the full run', r'''
<p>The final model depends on repeated accesses to the records, so the complete run needs its own privacy budget.</p>
<p>Our batch guarantee \((\varepsilon_b,\delta_b)\) holds for every fixed history. It also bounds a random-batch step: fix the sampled indices, so neighboring full datasets induce equal or neighboring batches, then apply batch privacy. Averaging over the same sampling probabilities preserves that inequality.</p>
<section class="statement"><h2>Supplied basic-composition theorem</h2><p>If each step's guarantee holds for every earlier history, the full sequence has the sum of its step parameters. For \(T\) identical guarantees:</p>
\[(T\varepsilon_b,\ T\delta_b)\text{-DP}.\]</section>
<p>The noisy directions may remain internal. Computing the final parameter from their private sequence and the initializer is post-processing.</p>
<p>For \(T=1000\) steps each satisfying \((0.5,10^{-6})\)-DP, this gives \((500,0.001)\)-DP. A smaller total budget would require smaller per-step \(\varepsilon_b\) and therefore more Gaussian noise. We next apply a stronger theorem.</p>
''', ['L p. 6', 'A p. 2, Theorem 1'], ['Adaptive basic composition', 'Private internal sequence implies private final model'], [
    ('The unsampled batch guarantee also bounds the random-batch step.', 'For every fixed index set, neighboring full datasets induce equal or replacement-neighbor batches; averaging the same inequality over data-independent set probabilities preserves its parameters.'),
    ('The final model inherits the composed sequence guarantee.', 'The supplied theorem sums the conditional step parameters, and the final parameter is a fixed computation from that private sequence and independent initialization.'),
], requires=['work-through-one-noisy-update'])

card('retain-both-advanced-composition-terms', 'Use advanced composition', 'Accounting for the full run', r'''
<p>Advanced composition can give a smaller total \(\varepsilon\). It uses another additive allowance \(\delta_a\), in addition to those assigned to individual steps.</p>
<section class="statement"><h2>Supplied advanced-composition theorem</h2><p>For \(T\) conditional \((\varepsilon_b,\delta_b)\)-DP steps, \(\varepsilon_b>0\), and \(0<\delta_a<1\), valid total parameters are</p>
\[\begin{aligned}
\varepsilon_{\mathrm{adv}}
&=\varepsilon_b\sqrt{2T\ln(1/\delta_a)}\\
&\quad+T\varepsilon_b\frac{e^{\varepsilon_b}-1}{e^{\varepsilon_b}+1},\\
\delta_{\mathrm{adv}}&=T\delta_b+\delta_a.
\end{aligned}\]</section>
<p>Require \(\delta_{\mathrm{adv}}<1\) for an informative bound. The theorem applies because our next-step guarantee holds for every fixed history. Successive parameter values need not be independent.</p>
<p>With the per-step parameters fixed, the first term grows as \(\sqrt T\), but the second grows as \(T\). We must retain both, as well as \(\delta_a\). The lecture supplies this theorem without its full proof; here we establish its premises and will evaluate its formula.</p>
<p>Basic composition remains valid if we enlarge its additive allowance from \(T\delta_b\) to \(\delta_{\mathrm{adv}}\), since increasing the right side weakens a probability inequality. We can therefore compare both \(\varepsilon\) bounds at that common allowance.</p>
''', ['L p. 6, corrected shorthand', 'A p. 6, Theorem 3'], ['Full adaptive advanced-composition bound', 'Comparing guarantees at the same delta'], [
    ('The supplied theorem can be applied to the adaptive training sequence.', 'The earlier common-history argument verifies exactly the theorem’s conditional per-step premise.'),
    ('Neither the linear accumulation term nor extra additive allowance can be dropped.', 'Both are retained in the exact displayed theorem, and the text identifies their different dependence on step count.'),
], requires=['compose-the-conditional-releases'])

card('separate-included-and-excluded-batches', 'Separate the two ways a batch can be chosen', 'Why hidden sampling helps', r'''
<p>Random sampling can improve the guarantee further because a particular record is not accessed on every step. Fix neighbors differing at row \(j\), a size \(m<n\), and an event \(E\) about the batch mechanism's output. Let \(\rho=m/n\).</p>
<p>There are two cases. When the sampled batch excludes row \(j\), its records are identical on both datasets. Let \(p_0\) be the event probability conditional on this excluded case. When the batch includes the row, let \(p_1\) be the event probability on \(D\), and \(p_1'\) its probability on \(D'\).</p>
<p>The complete event probabilities, called \(P\) and \(Q\), average over these cases:</p>
\[\begin{aligned}
P&=(1-\rho)p_0+\rho p_1,\\
Q&=(1-\rho)p_0+\rho p_1'.
\end{aligned}\]
<p>For example, the included case occurs in a fraction \(\rho\) of runs; within that case, the event occurs in a fraction \(p_1\). Their joint fraction is \(\rho p_1\). Adding the excluded contribution accounts for every run. This is the <strong>law of total probability</strong>.</p>
<p>The observer receives only the mechanism's output. The sampled indices remain hidden, so we compare these mixtures rather than announcing which case occurred.</p>
''', ['L p. 6, amplification prerequisite', 'S Theorem 9'], ['Conditional branch probabilities', 'Total probability for sampled mechanisms'], [
    ('The excluded branch has the same event probability on both datasets.', 'Its sampled records all come from the unchanged common rows, with the same uniform selection law.'),
    ('The full probabilities are the displayed two-branch mixtures.', 'The prose explains each product as branch frequency times within-branch event frequency and adds the two mutually exclusive exhaustive cases.'),
], requires=['retain-both-advanced-composition-terms'])

card('pair-uniform-batches-for-amplification', 'First compare batches that include the changed row', 'Why hidden sampling helps', r'''
<p>Suppose the batch algorithm \(M\) is \((\varepsilon_b,\delta_b)\)-DP under replacement of one batch record. The complete sampled algorithm selects a uniform size-\(m\) batch from \(n\) records and publishes only \(M\)'s output.</p>
<section class="statement"><h2>Lemma 1 · Amplification by subsampling</h2><p>For \(1\le m\le n\), \(\rho=m/n\), \(\varepsilon_b\ge0\), and \(0\le\delta_b<1\), its guarantee is</p>
\[\begin{gathered}
\varepsilon_s=\ln\bigl(1+\rho(e^{\varepsilon_b}-1)\bigr),\\
\delta_s=\rho\delta_b.
\end{gathered}\]</section>
<p>The lecture writes the new pair as \((\varepsilon',\delta')\); the subscript \(s\) identifies the sampled step here. To derive it, set \(a=e^{\varepsilon_b}\ge1\). Compare included batches with the same \(m-1\) unchanged rows and either the old record or its replacement.</p>
<p>Each pair differs in exactly one record, so the batch privacy inequality applies. Average this inequality over the uniform choices of the other rows. The resulting conditional event probabilities satisfy</p>
\[p_1\le a p_1'+\delta_b.\]
<p>This comparison alone still uses the original multiplier \(a\). To obtain an improved multiplier, we also need to connect an included batch with an excluded one.</p>
''', ['L p. 6, Lemma 1', 'S Theorem 9'], ['Exact amplification statement', 'Pairing included neighboring batches'], [
    ('The included old-record and replacement-record branches obey the batch DP bound.', 'Pair batches with the identical other m-1 rows, apply replacement privacy to each pair and average over identical pairing probabilities.'),
    ('The exact amplification lemma concerns hidden uniform fixed-size sampling.', 'The statement specifies sampling without exposing indices, its replacement adjacency, the sampling fraction and both exact parameters.'),
], requires=['separate-included-and-excluded-batches'], boxes=['subsampling'])

card('connect-included-and-excluded-batches', 'Pair included and excluded batches', 'Why hidden sampling helps', r'''
<p>We also want \(p_1\le a p_0+\delta_b\). To compare these cases, start with a uniform excluded batch, remove one of its members uniformly, and insert the changed row. The two batches differ by one replacement.</p>
<p>The resulting included batch must be uniform. For \(n=4,m=2\), let row one change. The excluded batches are</p>
<table><thead><tr><th>Excluded batch</th><th>Possible retained row</th></tr></thead><tbody>
<tr><td>\(\{2,3\}\)</td><td>\(2\) or \(3\)</td></tr>
<tr><td>\(\{2,4\}\)</td><td>\(2\) or \(4\)</td></tr>
<tr><td>\(\{3,4\}\)</td><td>\(3\) or \(4\)</td></tr>
</tbody></table>
<p>The six removal choices are equally likely; each retained row appears twice. Inserting row one therefore gives a uniform included batch.</p>
<p>In general, fix any retained set of \(m-1\) unchanged rows. There are exactly \(n-m\) other unchanged rows that could have been added and then removed. This count is the same for every retained set, and every original-batch/removal choice is equally likely. The retained set is therefore uniform.</p>
<p>Apply batch privacy to each paired replacement, then average the inequalities. This establishes the second comparison:</p>
\[p_1\le a p_0+\delta_b.\]
''', ['L p. 6, expanded amplification proof', 'S Theorem 9'], ['Pairing included and excluded batches', 'Uniformity justified by equal counts'], [
    ('Removing a uniformly chosen member of a uniform excluded batch produces the required uniform retained set.', 'The small example counts all six choices; generally every retained m-1 subset has the same n-m possible removed members, each arising with equal probability.'),
    ('The included and excluded branches satisfy the displayed DP inequality.', 'Inserting the changed row after removal creates a one-record replacement pair, and averaging these correctly distributed pairs yields p1<=a p0+delta_b.'),
], requires=['pair-uniform-batches-for-amplification'])

card('derive-the-amplified-event-bound', 'Derive the smaller multiplier and additive allowance', 'Why hidden sampling helps', r'''
<p>We have \(p_1\le ap_1'+\delta_b\) and \(p_1\le ap_0+\delta_b\). Subtract \(p_1'\). If \(p_1'\le p_0\), use the first bound. Otherwise use the second, where subtracting \(p_1'\) removes at least \(p_0\). Together these cases give</p>
\[\begin{gathered}p_1-p_1'\\
\le(a-1)\min\{p_0,p_1'\}+\delta_b.\end{gathered}\]
<p>The minimum selects the smaller value. The weighted average \(Q=(1-\rho)p_0+\rho p_1'\) is at least that value. Since \(a-1\ge0\), replacing the minimum by \(Q\) preserves an upper bound.</p>
<p>Subtract the two complete event probabilities, then use this bound:</p>
\[\begin{gathered}
P-Q=\rho(p_1-p_1')\\
\le\rho(a-1)Q+\rho\delta_b,\\
P\le[1+\rho(a-1)]Q\\+\rho\delta_b.
\end{gathered}\]
<p>The last line adds \(Q\) to both sides. Comparing with the DP definition gives \(\delta_s=\rho\delta_b\) and \(e^{\varepsilon_s}=1+\rho(a-1)\). Taking the natural logarithm gives the lemma's exact \(\varepsilon_s\).</p>
<p>Exchange the neighbors to get the reverse bound. If \(m=n\), there is no excluded branch and the formula reduces to the original guarantee. Revealing the indices would expose the inclusion case, so this hidden-mixture improvement would no longer follow.</p>
''', ['L p. 6, expanded amplification proof', 'S Theorem 9'], ['Two-case event bound', 'Exact amplified privacy parameters'], [
    ('The difference of included probabilities is bounded using the smaller branch probability.', 'Split on whether p1prime or p0 is smaller and subtract p1prime from the corresponding proved inequality.'),
    ('The total mixture obeys the exact amplified event inequality.', 'Bound the smaller probability by the mixture Q, subtract the shared excluded branch, add Q back and identify the new multiplier and allowance.'),
], requires=['connect-included-and-excluded-batches'])

card('calculate-an-amplified-training-budget', 'Calculate a training budget', 'Accounting for the full run', r'''
<p>Let \(n=10{,}000\), \(C=1\), batch guarantee \(\varepsilon_b=0.5\), \(\delta_b=10^{-6}\), and extra composition allowance \(\delta_a=10^{-5}\). With \(m=100\), the sampling fraction is \(\rho=0.01\). The exact amplification formulas give</p>
\[\begin{gathered}
\varepsilon_s=\\\ln\bigl(1+0.01(e^{0.5}-1)\bigr)\\
\approx0.006466,\\\delta_s=0.01\cdot10^{-6}=10^{-8}.
\end{gathered}\]
<p>Use this sampled-step pair in the composition formulas. For \(T=1000\), advanced composition has allowance \(1000\cdot10^{-8}+10^{-5}\), which is \(2\cdot10^{-5}\).</p>
''' + budget_lab() + r'''
<p>First calibrate batch noise, then amplify through sampling, then compose the steps. The control fixes batch privacy parameters. Changing \(m\) changes both noise and inclusion probability, hence the final \(\delta\); the total allowance is not fixed.</p>
''', ['L p. 6, exact numerical substitution', 'A p. 6'], ['Amplification followed by composition', 'Tracking noise and all privacy parameters'], [
    ('The default sampled-step guarantee is approximately (0.006466,1e-8).', 'Substitute the explicitly listed sampling fraction and batch parameters into both exact amplification equations.'),
    ('The advanced total additive allowance is 2e-5.', 'Multiply the sampled-step delta by 1000 and add the separate advanced-composition allowance 1e-5.'),
    ('The controls change both noise scale and total allowance when batch size changes.', 'The per-batch parameters remain fixed while sensitivity 2C/m and sampling fraction m/n are recalculated.'),
], requires=['derive-the-amplified-event-bound'])

card('understand-variance-and-independence', 'Understand variance', 'Utility and implementation', r'''
<p>To compare sampling error with privacy noise, define the <strong>variance</strong> of a random number \(X\) with mean \(\mu=\mathbb E[X]\):</p>
\[\operatorname{Var}(X)=\mathbb E[(X-\mu)^2].\]
<p>It averages squared distances from the mean. The centered variable \(A=X-\mu\) has mean zero. For a fair zero-or-one label \(Y\), the deviation \(Y-1/2\) is always \(\pm1/2\), giving variance \(1/4\).</p>
<p>For independent centered labels \(A,B\), let \(p_a=\Pr[A=a]\) and \(q_b=\Pr[B=b]\). Independence gives joint probability \(p_aq_b\). Distributing the probability-weighted sum gives</p>
\[\begin{gathered}
\mathbb E[AB]=\sum_{a,b}abp_aq_b\\
=\left(\sum_a ap_a\right)\left(\sum_b bq_b\right)\\
=\mathbb E[A]\mathbb E[B]=0.
\end{gathered}\]
<p>The double sum covers every value pair. Both means are zero; without independence, the probabilities need not factor. This is the cross-term cancellation we will use when expanding a squared sample average.</p>
''', ['L p. 1, sampling-error prerequisite'], ['Variance and centered variables', 'Vanishing cross terms for independent centered labels'], [
    ('A fair zero-or-one label has variance one quarter.', 'Its mean is one half and either possible deviation has square one quarter.'),
    ('Independent centered labels have a zero expected product.', 'Factor their joint probabilities using independence, distribute the finite double sum into a product of expectations and use both zero means.'),
], requires=['calculate-an-amplified-training-budget'])

card('separate-sampling-error-from-privacy-noise', 'Compare sampling error and privacy noise', 'Utility and implementation', r'''
<p>Our \(n\) independent labels have mean \(1/2\). Their sample mean \(\overline Y=\frac1n\sum_iY_i\) also has expectation \(1/2\), by linearity. With deviations \(A_i=Y_i-1/2\), its squared error expands as</p>
\[\begin{gathered}(\overline Y-1/2)^2\\
=\frac1{n^2}\sum_i A_i^2\\+\frac2{n^2}\sum_{i<j}A_iA_j.
\end{gathered}\]
<p>The second sum covers each distinct pair once. Each squared term averages to \(1/4\); each cross term averages to zero by the preceding independence argument. Thus</p>
\[\operatorname{Var}(\overline Y)=\frac{n/4}{n^2}=\frac1{4n}.\]
<p>Taking the square root gives root mean squared sampling error \(1/(2\sqrt n)\): square, average, then take the square root.</p>
<p>Add independent centered Gaussian noise \(Z\). The new cross term averages to zero because the noise has mean zero for every fixed sample-mean error. Hence</p>
\[\operatorname{Var}(\overline Y+Z)=\frac1{4n}+\sigma^2.\]
<p>At fixed \(\varepsilon,\delta\), sensitivity \(1/n\) makes \(\sigma\) proportional to \(1/n\). Its variance therefore decreases as \(1/n^2\), faster than sampling variance. This comparison applies to the bounded mean, not every private model.</p>
''', ['L pp. 1, 4, explicit bounded-mean calculation'], ['Sampling variance derived from an expansion', 'Independent noise and sample-size dependence'], [
    ('The sample mean has variance 1/(4n).', 'Expand the square of the centered mean, count n diagonal terms with expectation one quarter and use the previously proved zero off-diagonal expectations.'),
    ('Independent output-noise variance adds to the sample-mean variance.', 'The expanded cross term averages to zero because independent noise has mean zero for every fixed sample-mean error.'),
    ('The privacy-noise variance decays faster in this example.', 'The calibrated standard deviation scales with sensitivity 1/n, so its square scales as 1/n squared while sampling variance is 1/(4n).'),
], requires=['understand-variance-and-independence'])

card('add-logarithmic-privacy-losses', 'Add successive privacy losses', 'Utility and implementation', r'''
<p>To improve on generic composition, we can examine how likely each output sequence is on neighboring datasets. Consider two scalar noisy directions with observed values \(u_1,u_2\).</p>
<p>Write \(p_D(u_1)\) for the first density and \(p_D(u_2\mid u_1)\) for the second after fixing the first. Their joint density is</p>
\[\begin{gathered}p_D(u_1,u_2)\\
=p_D(u_1)\,p_D(u_2\mid u_1).\end{gathered}\]
<p>This is the density version of multiplying a first event's probability by the second's probability within it. Conditional density is the joint density divided by the first density. Gaussian noise gives positive densities, so these divisions are defined.</p>
<p>Compare the same sequence on \(D\) and \(D'\). The logarithm of their density ratio is its <strong>privacy loss</strong>:</p>
\[\begin{gathered}
\ln\frac{p_D(u_1,u_2)}{p_{D'}(u_1,u_2)}\\
=\ln\frac{p_D(u_1)}{p_{D'}(u_1)}\\
+\ln\frac{p_D(u_2\mid u_1)}{p_{D'}(u_2\mid u_1)}.
\end{gathered}\]
<p>We used \(\ln(ab)=\ln a+\ln b\): multiplying exponentials adds exponents. Repeating the factorization shows why privacy losses add over more steps, even when those steps depend on earlier outputs.</p>
''', ['L p. 7', 'A pp. 3, 6'], ['Joint and conditional output densities', 'Why sequential privacy losses add'], [
    ('The joint likelihood factors into a first-output term and a conditional second-output term.', 'The prose defines the conditional density by division and explains the corresponding discrete branch-frequency multiplication.'),
    ('Logarithmic privacy loss adds across the sequence.', 'Substitute both neighboring density factorizations into the ratio and apply the locally explained logarithm product identity.'),
], requires=['separate-sampling-error-from-privacy-noise'])

card('understand-what-an-accountant-certifies', 'Use a privacy accountant', 'Utility and implementation', r'''
<p>A <strong>privacy accountant</strong> turns sampling, noise, and step-count settings into a total privacy bound. Our earlier calculation combines a Gaussian batch guarantee, sampling amplification, and composition.</p>
<p>The same Gaussian mechanism can satisfy a smaller \(\varepsilon\) with a larger \(\delta\), or a larger \(\varepsilon\) with a smaller \(\delta\). Keeping just one pair per step forgets the other valid tradeoffs. More precise accountants retain information about the privacy-loss distribution, combine losses, and choose a final pair afterward.</p>
<p>The lecture names <strong>Rényi DP</strong> and <strong>moment accounting</strong>. They bound probability-weighted exponentials of privacy loss to control its accumulation. Their full formulas are not supplied, so any sharper numerical bound needs the corresponding theorem.</p>
<p>Accounting must match one-record replacement, the actual sampler, individual clipping, noise normalization, and every protected-data access. Disjoint batches from a shuffled pass differ from fresh uniform subsets; our sampling lemma cannot automatically be reused for that different rule.</p>
''', ['L p. 7', 'A pp. 3, 6'], ['Privacy accounting and retained loss information', 'Scope of Gaussian-specific advanced methods'], [
    ('A more precise accountant may improve a bound by retaining more than one per-step privacy pair.', 'The text explains that a Gaussian mechanism has multiple simultaneous guarantees and that preserving the loss distribution avoids discarding information before composition.'),
    ('An accounting result is conditional on the actual implemented mechanism.', 'The explicit example distinguishes fresh uniform subsets from shuffled disjoint batches and identifies which sampler premise would change.'),
], requires=['add-logarithmic-privacy-losses'])

card('state-what-pretraining-is-protected', 'State which records are protected', 'Utility and implementation', r'''
<p><strong>Pretraining</strong> fits a model on one dataset; <strong>fine-tuning</strong> continues training on another. A useful starting model may help fitting, but privacy depends on which records influenced it.</p>
<p>If public pretraining is independent of protected fine-tuning records, replacing one protected record leaves the initializer unchanged. Our fixed-history proof then applies, so the analyzed DP-SGD procedure protects those fine-tuning records.</p>
<p>If initialization instead used the same protected records nonprivately, it can change between neighbors. The common-initializer premise fails; later private updates do not retrospectively privatize that earlier access.</p>
<p>This is <strong>central DP</strong>: a trusted trainer sees raw records and releases a private aggregate or model. Local DP would protect each participant's message before collection. At \(\theta=0,C=1\), our scalar model's clipped gradient equals \(-y\). Sending it to an untrusted collector reveals the label. Aggregate privacy therefore does not make raw contributions locally private.</p>
''', ['L p. 7, pretraining and central privacy'], ['Pretraining and fine-tuning scope', 'Central privacy versus disclosure of individual gradients'], [
    ('Independent public pretraining satisfies the initializer requirement for protected fine-tuning records.', 'Replacing a protected fine-tuning record leaves the pretrained parameters unchanged, giving the common starting value used in the conditional proof.'),
    ('Raw individual gradients do not inherit aggregate privacy.', 'The explicit theta=0 and C=1 example makes the clipped contribution exactly minus the label, so revealing that contribution reveals the label.'),
], requires=['understand-what-an-accountant-certifies'])

card('connect-the-proof-to-implementation', 'Implement the analyzed mechanism', 'Utility and implementation', r'''
<p>Individual clipping requires each record's gradient length before averaging. Ordinary training may compute only the aggregate, so DP-SGD needs additional work.</p>
<p>Storing \(m\) gradients of \(d\) coordinates requires \(md\) numbers; their average requires only \(d\). This explains extra memory use. Faster implementations may avoid storing them simultaneously, but must preserve the individually clipped, calibrated aggregate.</p>
<p>A smaller \(C\) alters more contributions. A larger \(C\) increases sensitivity \(2C/m\), requiring more Gaussian noise at the same batch privacy parameters. Neither choice guarantees better accuracy.</p>
<p>The proof uses public parameter rules and a maximum step count. Stopping early using already-private outputs stays within that accounted maximum. Inspecting additional raw losses to choose settings or stopping times is another private-data access needing its own guarantee. Decisions based solely on accounted private releases are post-processing.</p>
''', ['L p. 7, implementation and utility'], ['Per-example computation and memory cost', 'Clipping choices, stopping and additional data accesses'], [
    ('Naively materializing all record gradients costs md stored numbers.', 'There are m record gradients and d coordinates in each, whereas their single average has d coordinates.'),
    ('Clipping creates a concrete optimization/noise tradeoff.', 'Lower C changes more original contributions while higher C increases the proved sensitivity and hence the calibrated noise scale.'),
    ('Additional raw-data inspection is not automatically covered by post-processing.', 'Its input includes private information beyond the previously privatized outputs, so the event-map proof for a fixed function of those outputs does not apply.'),
], requires=['state-what-pretraining-is-protected'])
