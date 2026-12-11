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



card('learn-a-rule-from-records', 'Choosing a prediction', 'Learning before privacy', r'''
<p>Suppose a school wants to predict a student's next test score from information available beforehand. We write that information as \(x\), and the observed score as \(y\), called the <strong>label</strong>. Scores lie in \([0,1]\). After observing \(n\) students, the school has a training dataset</p>
\[\begin{gathered}D=\\\bigl((x_1,y_1),\ldots,(x_n,y_n)\bigr).\end{gathered}\]
<p>The subscript identifies a student. Training uses these completed examples to choose a prediction rule for someone whose score is unknown.</p>
<p>Begin with a restricted rule: predict the same number \(\theta\) for everyone, written \(f_\theta(x)=\theta\). For observed scores \((0,0,1)\), prediction \(\theta=0\) fits two students exactly but misses the third by a whole unit. An intermediate prediction spreads the errors. We need to decide which compromise is better.</p>
<p>A richer predictor adjusts several numbers, collected in a vector \(\boldsymbol\theta\in\mathbb R^d\): a list of \(d\) real parameters. Its prediction is \(f_{\boldsymbol\theta}(x)\). We will calculate with one parameter first, then extend the method to several. Predicting a numerical score is a <strong>regression</strong> problem.</p>
''', ['L p. 1'], ['Records, labels, models and parameter vectors', 'Constant-regression running example'], [
    ('Training selects parameters rather than a new input.', 'The dataset supplies observed input-label pairs; the chosen parameter list determines the function later evaluated on another input.'),
    ('The running example is scalar regression.', 'Its explicitly specified prediction is the single real number theta, independent of x, for labels in the interval [0,1].'),
])

card('measure-loss-in-the-population', 'Measuring prediction error', 'Learning before privacy', r'''
<p>To compare predictions, we need a cost for each error. For a student with score \(y\), use the squared-error <strong>loss</strong></p>
\[\ell(\theta,x,y)=\tfrac12(\theta-y)^2.\]
<p>Squaring the difference gives overprediction and underprediction the same cost and penalizes larger mistakes more heavily. The factor \(1/2\) simplifies a later derivative without changing the best prediction.</p>
<p>Our goal is low loss for the next student. Suppose, for a population we can calculate, their score is \(0\) or \(1\), each with probability \(1/2\). Weighting each possible loss by its probability gives</p>
\[L(\theta)=\tfrac14\theta^2+\tfrac14(\theta-1)^2.\]
<p>Each quarter combines the probability \(1/2\) with the loss's factor \(1/2\). This average is the <strong>population risk</strong>, whose general form is</p>
<section class="statement"><h2>Population risk</h2>
\[\begin{gathered}L(\boldsymbol\theta)\\=\mathbb E_{(X,Y)\sim\mathcal P}[\ell(\boldsymbol\theta,X,Y)].\end{gathered}\]</section>
<p>The distribution \(\mathcal P\) specifies the probabilities of fresh examples; \((X,Y)\sim\mathcal P\) means drawing one using those probabilities. Expectation \(\mathbb E\) instructs us to take the weighted average just illustrated. The prediction stays fixed while possible future students vary.</p>
''', ['L p. 1, Eq. (1)'], ['Loss, distribution and expectation', 'Population risk'], [
    ('Population risk holds the parameter fixed and averages over a fresh example.', 'The distribution specifies example probabilities, and expectation is introduced as multiplying each resulting loss by its probability and adding.'),
    ('The two population-loss coefficients are one quarter.', 'Both label probabilities and the squared-loss coefficient equal one half, so each weighted coefficient is their product.'),
], requires=['learn-a-rule-from-records'], boxes=['population-risk'])

card('fit-the-observed-sample', 'Learning from the sample', 'Learning before privacy', r'''
<p>Population risk would tell us which prediction to choose, but the school usually knows only its training records. It therefore substitutes the average loss on those records:</p>
<section class="statement"><h2>Empirical risk</h2>
\[\begin{gathered}\widehat L_D(\boldsymbol\theta)\\=\frac1n\sum_{i=1}^n\ell(\boldsymbol\theta,x_i,y_i).\end{gathered}\]</section>
<p>The sum adds the observed losses and division by \(n\) averages them. The hat marks an estimate from \(D\). We assume <strong>i.i.d.</strong> sampling: independent draws from the same distribution, so one draw does not change another's probabilities.</p>
<p>For scores \((0,0,1)\), the average is</p>
\[\widehat L_D(\theta)=\frac{2\theta^2+(\theta-1)^2}{6}.\]
<p>The two zeros supply the repeated term; three records and the loss's half give the denominator. <strong>Empirical risk minimization</strong> chooses parameters minimizing this average:</p>
<section class="statement"><h2>ERM</h2>
\[\boldsymbol\theta^\ast\in\arg\min_{\boldsymbol\theta\in\Theta}\widehat L_D(\boldsymbol\theta).\]</section>
<p>Here \(\Theta\) contains allowed parameters. The expression \(\arg\min\) returns minimizing parameters, not their loss value. If several attain the minimum, the fitting rule chooses one.</p>
''', ['L p. 2, Eqs. (2)–(3)'], ['Independent sampling and empirical risk', 'Allowed parameters and ERM'], [
    ('The example empirical risk has denominator six.', 'The three half-squared losses are added and divided by three, yielding two zero-label terms and one unit-label term.'),
    ('Argmin specifies parameters rather than the smallest objective value.', 'The prose distinguishes the returned parameter set from its loss and requires a selection rule if several parameters attain the minimum.'),
], requires=['measure-loss-in-the-population'], boxes=['empirical-risk', 'erm'])

card('solve-the-small-erm-problem', 'Why the average minimizes loss', 'Learning before privacy', r'''
<p>The sample average \(\overline y=\frac1n\sum_i y_i\) balances the observed scores. To test whether it minimizes loss, write the error as \((\theta-\overline y)+(\overline y-y_i)\), then expand its square:</p>
\[\begin{gathered}
(\theta-y_i)^2=(\theta-\overline y)^2\\
+2(\theta-\overline y)(\overline y-y_i)\\
+(\overline y-y_i)^2.
\end{gathered}\]
<p>When we add over students, the middle terms disappear because their common factor multiplies</p>
\[\begin{gathered}\sum_i(\overline y-y_i)\\=n\overline y-\sum_i y_i=0.\end{gathered}\]
<p>The first square occurs \(n\) times. Dividing by \(2n\), as the loss average requires, leaves</p>
\[\widehat L_D(\theta)=\tfrac12(\theta-\overline y)^2+K_D,\]
<p>where \(K_D=\frac1{2n}\sum_i(\overline y-y_i)^2\) depends only on the scores. Changing the prediction changes only the first square. It is smallest, and zero, exactly when \(\theta=\overline y\), proving the unique unconstrained optimum.</p>
<p>For \((0,0,1)\), the chosen prediction is \(1/3\). Substitution into the training loss gives \([2/9+4/9]/6=1/9\). This solves the fitting problem using algebra alone.</p>
''', ['L p. 2, original squared-loss derivation'], ['Explicit square expansion', 'Mean as the unique constant-regression optimum'], [
    ('Centering each error on the sample mean cancels the middle terms.', 'The full square expansion is shown, and its common cross-term factor multiplies n times the mean minus the label sum, which is zero.'),
    ('The best unconstrained constant prediction is the mean.', 'After division by 2n the sole parameter-dependent term is half a nonnegative square, which reaches zero only at the mean.'),
], requires=['fit-the-observed-sample'])

card('check-generalization-separately', 'Testing the fitted prediction', 'Learning before privacy', r'''
<p>The same squared-error argument selects the population mean \((0+1)/2=1/2\), because the scores are equally likely. Our sample instead favored \(1/3\), whose population loss is</p>
\[\begin{gathered}L(1/3)=\tfrac14(1/9+4/9)\\=5/36.\end{gathered}\]
<p>The training loss was \(1/9=4/36\). Their difference is the <strong>generalization gap</strong>:</p>
<section class="statement"><h2>Generalization gap</h2>
\[\bigl|L(\boldsymbol\theta^\ast)-\widehat L_D(\boldsymbol\theta^\ast)\bigr|.\]</section>
<p>Absolute value measures its size, here \(1/36\). The curves show why minimizing training loss need not minimize population loss.</p>
''' + risk_lab() + r'''
<p>Fitting sample-specific details is <strong>overfitting</strong>. An independent test sample, withheld from fitting, estimates how the chosen rule performs on new students.</p>
''', ['L p. 2, Eq. (4)'], ['Training versus population performance', 'Generalization gap and test data'], [
    ('The example gap equals one thirty-sixth.', 'Evaluate population loss at the training mean and subtract the previously calculated training loss using a common denominator.'),
    ('The population optimum differs from the training optimum.', 'The previous weighted-mean minimization uses population label weights one half each, yielding one half rather than the sample mean one third.'),
], requires=['solve-the-small-erm-problem'], boxes=['generalization-gap'])

card('regularize-without-assuming-uniqueness', 'Penalizing large parameters', 'From fitting to private fitting', r'''
<p><strong>Regularization</strong> expresses a preference for certain parameters. Preferring smaller predictions adds a squared-parameter penalty to our fitting objective:</p>
\[F_D(\theta)=\widehat L_D(\theta)+\tfrac\lambda2\theta^2,\]
<p>We choose \(\lambda\ge0\) before seeing the records. The squared-parameter penalty is called \(\ell_2\) regularization. Expanding our objective gives</p>
\[F_D(\theta)=\tfrac{1+\lambda}{2}\theta^2-\overline y\theta+K,\]
<p>where \(K\) is independent of \(\theta\). Completing the square exposes its minimum:</p>
\[\begin{gathered}
F_D(\theta)\\=\tfrac{1+\lambda}{2}\left(\theta-\frac{\overline y}{1+\lambda}\right)^2\\+K',\\
K'=K-\frac{\overline y^2}{2(1+\lambda)}.
\end{gathered}\]
<p>The adjusted constant removes the extra constant from the square. Its positive coefficient makes the unique minimum \(\theta_\lambda^\ast=\overline y/(1+\lambda)\). This pulls our prediction toward zero, away from the population optimum \(1/2\). A regularizer need not improve generalization.</p>
<p>These losses are <strong>convex</strong>: segments joining graph points lie on or above the graph. A constant function also has this property, so uniqueness requires our stronger positive-square argument.</p>
''', ['L pp. 2–3'], ['Regularization and its exact optimum', 'Convexity versus uniqueness'], [
    ('The regularized optimum is the sample mean divided by 1+lambda.', 'Collect the quadratic coefficient, display the completed square and its adjusted constant, and minimize the positive squared term.'),
    ('Convexity alone does not prove a unique optimum.', 'The graph-segment definition is followed by a constant-function counterexample.'),
], requires=['check-generalization-separately'])

card('randomized-training-probabilities', 'What could a prediction reveal?', 'From fitting to private fitting', r'''
<p>Publishing the fitted prediction communicates information about the scores used to choose it. Without regularization, changing \((0,0,1)\) to \((0,0,0)\) changes the published mean from \(1/3\) to \(0\). Someone considering these two possibilities could distinguish them from that exact answer.</p>
<p>We will protect the release by making training <strong>randomized</strong>: it deliberately draws random values, so repeated runs on the same records can publish different predictions. Write its output as \(M(D)\). For the interval \(E=[1/4,1/2]\),</p>
\[\Pr[M(D)\in E]\]
<p>is the probability of publishing a prediction in that interval. Such a set of possible observations is an <strong>event</strong>. The records stay fixed here; only the trainer's random choices vary.</p>
<p>For the exact means above, this event has probabilities one and zero. Randomization can make outputs overlap, yet an event may remain much more likely with one record than its replacement. Privacy must control the probability difference for every event assigned a probability by the output distribution.</p>
''', ['L pp. 2–3', 'A p. 2, privacy-definition prerequisite'], ['Fixed input versus algorithm randomness', 'Observable output events'], [
    ('Randomized privacy probabilities do not average over changing training datasets.', 'The prose explicitly fixes D and varies only the algorithm choices across hypothetical reruns.'),
    ('An event compares the same observable condition on both datasets.', 'The interval example is defined as a fixed set of model outputs before introducing a neighboring-data comparison.'),
], requires=['regularize-without-assuming-uniqueness'])

card('state-the-private-training-target', 'The private-training target', 'From fitting to private fitting', r'''
<p>Call size-\(n\) datasets <strong>neighbors</strong>, written \(D\sim D'\), when replacing at most one complete record changes one into the other. A trainer is \((\varepsilon,\delta)\)-differentially private if every neighboring pair and every output event \(E\) satisfy</p>
\[\begin{gathered}\Pr[M(D)\in E]\\\le e^\varepsilon\Pr[M(D')\in E]+\delta.\end{gathered}\]
<p>The neighboring probability is multiplied by \(e^\varepsilon\), then increased by \(\delta\). Here \(e\approx2.718\), \(\varepsilon\ge0\), and \(0\le\delta<1\). Smaller parameters demand closer probabilities. Exchanging the datasets gives the reverse comparison because the definition covers every ordered pair.</p>
<p>For the exact means of \((0,0,1)\) and \((0,0,0)\), our interval event has probabilities one and zero. The inequality would require \(1\le\delta\), contradicting its allowed range. With one record, exact fitting even publishes the label itself.</p>
<p>The guarantee compares whole distributions; \(\delta\) does not identify individual runs as private or nonprivate. Our trusted trainer may access raw records while the observer receives the model. We will first protect that publication by adding calibrated noise to the fitted answer.</p>
''', ['L pp. 2–3', 'A p. 2'], ['Exact record-level approximate DP', 'Why exact model fitting can disclose a record'], [
    ('The target controls every model event in both neighboring directions.', 'Both universal quantifiers and ordered-pair symmetry are stated, followed by separate meanings of the multiplicative and additive parameters.'),
    ('Exact fitting separates the two neighboring score datasets completely.', 'The interval event defined on the preceding card contains the mean of (0,0,1) but not that of (0,0,0), requiring the impossible bound 1<=delta; the single-record case also publishes its label.'),
], requires=['randomized-training-probabilities'])

card('understand-gaussian-noise', 'Choosing random output noise', 'From fitting to private fitting', r'''
<p>Suppose we publish \(\theta_\lambda^\ast+Z\), with \(Z\) drawn independently of the records. We want positive and negative changes to balance, with small changes more common than very large ones. A Gaussian, or normal, distribution provides this behavior:</p>
\[Z\sim\mathcal N(0,\sigma^2),\qquad\sigma>0.\]
<p>Its mean is zero, so \(\mathbb E[Z]=0\). Its <strong>variance</strong> is the average squared distance from that mean, \(\mathbb E[Z^2]=\sigma^2\). The square root \(\sigma\) is the <strong>standard deviation</strong>, measuring the noise scale in the original units.</p>
<p>Because the noise varies continuously, probabilities are described by a density:</p>
\[p(z)=\frac1{\sigma\sqrt{2\pi}}\exp\left(-\frac{z^2}{2\sigma^2}\right).\]
<p>An interval's probability is the area under this curve, not its height at one value. Here \(\exp(u)=e^u\). Squaring gives equal heights at opposite values; larger magnitudes make the exponent more negative. The front factor makes the total area one.</p>
<p>Increasing \(\sigma\) spreads the published predictions more widely. To choose it, we next calculate how far replacing one student can move the fitted answer.</p>
''', ['A p. 4, Definition 4', 'L pp. 3–4'], ['Gaussian sampling and density', 'Noise mean, variance and standard deviation'], [
    ('The Gaussian distribution treats positive and negative errors symmetrically.', 'Its density depends on z squared, so opposite values have equal density and larger magnitudes have smaller density.'),
    ('Standard deviation describes the noise scale rather than its variance.', 'Variance is the expected squared distance from the zero mean, and standard deviation is explicitly its square root.'),
], requires=['state-the-private-training-target'])

card('calibrate-output-perturbation', 'Calibrating output noise', 'From fitting to private fitting', r'''
<p>The regularized prediction is \(\theta_\lambda^\ast=\overline y/(1+\lambda)\). Replacing score \(y_j\) by \(y_j'\) cancels every unchanged score in the difference:</p>
\[\begin{gathered}
|\theta_\lambda^\ast(D)-\theta_\lambda^\ast(D')|\\
=\frac{|y_j-y_j'|}{n(1+\lambda)}\le\frac1{n(1+\lambda)}.
\end{gathered}\]
<p>Scores lie in \([0,1]\), so their difference is at most one. Replacing zero by one attains it. This largest change is the fitted answer's <strong>sensitivity</strong>, \(\Delta=1/[n(1+\lambda)]\).</p>
<p>The supplied Gaussian theorem converts sensitivity into sufficient noise. For \(0<\varepsilon\le1\) and \(0<\delta<1\), the release</p>
<section class="statement"><h2>Gaussian calibration</h2>
\[\begin{gathered}
\widetilde\theta=\theta_\lambda^\ast+Z,\\ Z\sim\mathcal N(0,\sigma^2),\\
\sigma=\frac\Delta\varepsilon\sqrt{2\ln(1.25/\delta)}
\end{gathered}\]
<p>is \((\varepsilon,\delta)\)-differentially private.</p></section>
<p>The logarithm \(\ln(a)\) satisfies \(e^{\ln(a)}=a\). We apply this theorem, including its supplied constant, to our proved sensitivity. The method is <strong>output perturbation</strong>: fit, then randomize the published answer. For larger models, bounding the fitted parameters' sensitivity can be difficult even when computing a fit is feasible.</p>
''', ['L p. 3', 'A p. 4, Gaussian mechanism theorem'], ['Output sensitivity for regularized ERM', 'Calibrated output perturbation'], [
    ('The fitted scalar has sensitivity 1/[n(1+lambda)].', 'The difference of two sample means cancels all unchanged labels; the remaining label difference is bounded by one and can equal one.'),
    ('The output release meets approximate DP.', 'Substitute the proved sensitivity into the supplied Gaussian theorem while stating its epsilon and delta conditions and the actual released quantity.'),
], requires=['understand-gaussian-noise'])

card('derive-a-derivative-from-a-change', 'Finding an improving direction', 'Understanding optimization steps', r'''
<p>Algebra gave us the constant predictor's optimum directly. Larger models may need repeated adjustments instead, so we need to know how loss responds to a small parameter change. Our squared loss makes this calculation explicit.</p>
<p>For a fixed student \((x,y)\), increase the prediction by \(h\). Expanding the new square and subtracting the old loss gives</p>
\[\begin{gathered}
\ell(\theta+h,x,y)-\ell(\theta,x,y)\\
=\tfrac12\bigl[2h(\theta-y)+h^2\bigr]\\
=h(\theta-y)+\tfrac12h^2.
\end{gathered}\]
<p>Division by nonzero \(h\) gives the change per unit movement: \((\theta-y)+h/2\). As \(h\) approaches zero, the last term disappears. This limiting rate is the <strong>derivative</strong>:</p>
\[\frac{\partial\ell}{\partial\theta}=\theta-y.\]
<p>Above the student's score, the rate is positive: a small increase worsens loss and a decrease improves it. Below the score, those directions reverse. Differentiating a finite sum adds its derivatives, so the training average has rate</p>
\[\begin{gathered}
\frac{\partial\widehat L_D}{\partial\theta}\\
=\frac1n\sum_i(\theta-y_i)=\theta-\overline y.
\end{gathered}\]
<p>It vanishes at the mean, agreeing with our earlier algebraic optimum.</p>
''', ['L pp. 3–4, calculus prerequisite'], ['Derivative from a difference quotient', 'Derivative of an empirical average'], [
    ('The squared-loss derivative is theta minus y.', 'Expand the changed square, subtract the original loss, divide by the nonzero increment and let the remaining h/2 term vanish.'),
    ('The empirical derivative is theta minus the sample mean.', 'Apply the finite-sum derivative rule to the n terms theta-y_i and divide their sum by n.'),
], requires=['calibrate-output-perturbation'])

card('choose-a-descent-step', 'Choosing the update size', 'Understanding optimization steps', r'''
<p>The training-loss derivative is \(g=\theta-\overline y\). Subtracting a positive multiple moves toward the mean from either side. <strong>Gradient descent</strong> makes this adjustment with learning rate \(\eta\ge0\):</p>
\[\theta_{\mathrm{next}}=\theta-\eta g.\]
<p>A useful direction can still produce too large a step. Substituting \(g\) and subtracting the optimum shows exactly what happens:</p>
\[\begin{gathered}
\theta_{\mathrm{next}}-\overline y\\
=\theta-\eta(\theta-\overline y)-\overline y\\
=(1-\eta)(\theta-\overline y).
\end{gathered}\]
<p>For \(0<\eta<2\), the multiplier has absolute value below one, shrinking the distance. Since \(\widehat L_D=\tfrac12(\theta-\overline y)^2+K_D\), loss decreases unless we were already optimal.</p>
''' + descent_lab() + r'''
<p>For this quadratic, \(\eta=1\) reaches the mean immediately. Above two, the distance grows instead. The controls show how the chosen step affects the actual training loss.</p>
''', ['L pp. 3–4, original exact descent example'], ['Learning rate and gradient-descent update', 'Exact decrease condition'], [
    ('The error contracts when the learning rate lies between zero and two.', 'The displayed substitution factors the next error as 1-eta times the old error; this factor has absolute value below one in that interval.'),
    ('Contracting the error reduces this training loss.', 'The proved objective is a positive multiple of the squared error plus a parameter-independent constant.'),
], requires=['derive-a-derivative-from-a-change'])

card('read-a-vector-gradient', 'Updating several parameters', 'Understanding optimization steps', r'''
<p>A predictor using study time \(x\) might be \(f_{\boldsymbol\theta}(x)=\theta_1+\theta_2x\), with a constant and a coefficient multiplying time. To improve it, we measure each parameter's effect while holding the others fixed. These rates are <strong>partial derivatives</strong>, collected in the gradient:</p>
\[\begin{gathered}
\mathbf g=\nabla_{\boldsymbol\theta}\ell\\
=\left(\frac{\partial\ell}{\partial\theta_1},\ldots,\frac{\partial\ell}{\partial\theta_d}\right).
\end{gathered}\]
<p>For a <strong>differentiable</strong> loss, small changes follow a linear approximation: a movement \(\mathbf h\) changes loss approximately by \(\sum_jg_jh_j\), adding each rate times its movement. Choosing \(h_j=-\eta g_j\) gives \(-\eta\sum_jg_j^2\), negative for \(\eta>0\) unless every rate vanishes. This explains the direction without guaranteeing improvement for large steps.</p>
<p>The Euclidean <strong>norm</strong>, or vector length, extends the Pythagorean rule:</p>
\[\|\mathbf g\|_2=\sqrt{g_1^2+\cdots+g_d^2}.\]
<p>At update \(t\), record \(i\) contributes \(\mathbf g_i=\nabla\ell(\boldsymbol\theta_t,x_i,y_i)\). Differentiating the training average coordinate by coordinate gives</p>
\[\nabla\widehat L_D(\boldsymbol\theta_t)=\frac1n\sum_i\mathbf g_i.\]
<p>Training therefore needs an average of these record contributions.</p>
''', ['L pp. 3–4'], ['Partial derivatives, gradients and Euclidean norm', 'Gradient of a finite average'], [
    ('A negative-gradient movement predicts a decrease to first order.', 'Substitute each movement -eta g_j into the explicitly explained slope-times-movement sum, giving a negative sum of squares.'),
    ('The full gradient is the average of individual gradients.', 'Apply the previously stated finite-sum derivative rule separately to each parameter coordinate.'),
], requires=['choose-a-descent-step'])

card('perturb-the-objective-in-a-checkable-toy', 'Randomizing the fitting objective', 'Three locations for noise', r'''
<p>The derivative lets us analyze another way to randomize our prediction: change the objective before fitting. The lecture's <strong>objective perturbation</strong> adds \(\mathbf b^\top\boldsymbol\theta=\sum_jb_j\theta_j\), multiplying parameters by random coefficients and adding. The transpose \(\top\) turns the coefficient column into a row for this product.</p>
<p>For our scalar model, draw \(b\) independently of the records and minimize \(F_D(\theta)+b\theta\). Its derivative is \((1+\lambda)\theta-\overline y+b\). Equating it to zero gives</p>
\[\begin{gathered}
(1+\lambda)\widetilde\theta=\overline y-b,\\
\widetilde\theta=\theta_\lambda^\ast-\frac b{1+\lambda}.
\end{gathered}\]
<p>The unchanged positive quadratic coefficient makes this the unique minimum. Choose</p>
\[\begin{gathered}
b\sim\mathcal N(0,s^2),\\
s=\frac1{n\varepsilon}\sqrt{2\ln(1.25/\delta)}.
\end{gathered}\]
<p>Gaussian symmetry preserves its distribution under sign changes; division scales the standard deviation to \(s/(1+\lambda)\). This matches our output-noise calibration, proving the same privacy guarantee under the same conditions. Other objectives transform the coefficient differently, so this quadratic calculation does not prove their privacy.</p>
''', ['L p. 3, explicit quadratic specialization', 'CMS, scope correction'], ['Meaning of a random linear objective term', 'Exact Gaussian objective perturbation for a quadratic'], [
    ('The perturbed optimizer equals the regularized mean plus scaled coefficient noise.', 'Using the lecture coefficient b directly, the derivative equation is solved by division by positive 1+lambda; the retained positive quadratic coefficient establishes the unique minimum.'),
    ('The chosen coefficient distribution gives the previously calibrated private output law.', 'Gaussian symmetry and scaling give standard deviation s/(1+lambda); the defined s includes 1/n and reproduces the proved output calibration.'),
], requires=['read-a-vector-gradient'])

card('project-onto-allowed-parameters', 'Keeping parameters in range', 'Three locations for noise', r'''
<p>A noisy prediction can leave \([0,1]\). To enforce that range, replace a proposal of \(1.2\) by \(1\), or \(-0.3\) by \(0\); a value already inside stays unchanged. Each choice keeps the allowed point closest to the proposal.</p>
<p>For vector parameters, this operation is <strong>projection</strong>. With public allowed set \(\Theta\) and proposal \(\mathbf v\),</p>
\[\begin{gathered}\Pi_\Theta(\mathbf v)\\=\arg\min_{\boldsymbol\theta\in\Theta}\|\boldsymbol\theta-\mathbf v\|_2.\end{gathered}\]
<p>The norm measures the distance between the parameter and proposal. This minimization chooses the closest allowed parameter, rather than minimizing training loss again.</p>
<p>For a general set, a nearest point might be missing or several might tie. We therefore add a sufficient condition left unstated in the lecture: \(\Theta\) is nonempty, closed, and convex. It has at least one point, includes its boundary points, and contains the segment between any two allowed points. A standard geometric result then guarantees a unique nearest point.</p>
<p>Our interval satisfies these conditions. Projection enforces the constraint after an update; the randomization before it must establish privacy.</p>
''', ['L p. 4, Algorithm 1 prerequisite'], ['Projection onto an allowed set', 'Closed convex sets versus convex functions'], [
    ('Projection enforces the public constraint by a nearest-point choice.', 'The displayed minimization specifies Euclidean distance, and three interval cases show exactly which value is selected.'),
    ('Projection alone is not a privacy mechanism.', 'It only restricts the proposed output to a public set; no randomization or neighboring-record sensitivity argument has yet been supplied.'),
], requires=['perturb-the-objective-in-a-checkable-toy'])

card('project-a-noisy-gradient-step', 'Noisy projected gradient descent', 'Three locations for noise', r'''
<p><strong>Gradient perturbation</strong> adds noise while the model is being fitted. Choose an initializer \(\boldsymbol\theta_0\) independently of protected records, public learning rate \(\eta\), step count \(T\), and noise scale \(\sigma\). The lecture's first algorithm uses fresh independent noise at every update.</p>
<section class="statement"><h2>Algorithm 1 · Private Projected Gradient Descent</h2>
<p>For each \(t=0,\ldots,T-1\),</p>
\[\begin{gathered}
\mathbf g_t=\frac1n\sum_i\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\
\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\mathbf v_t=\boldsymbol\theta_t-\eta(\mathbf g_t+\mathbf Z_t),\\
\boldsymbol\theta_{t+1}=\Pi_\Theta(\mathbf v_t).
\end{gathered}\]
<p>After the updates, publish \(\boldsymbol\theta_T\).</p></section>
<p>The first line averages record gradients. In the next, \(\mathbf0\) is the zero vector. The identity matrix \(\mathbf I_d\) is a grid of \(d\) rows and columns, with diagonal entries one and others zero. This notation specifies independent Gaussian coordinates, each with variance \(\sigma^2\). The remaining lines update along that noisy direction and project into \(\Theta\).</p>
<p>To choose \(\sigma\), we must now bound how much one replaced record can change \(\mathbf g_t\). Afterward, we will account for the updates' combined privacy.</p>
''', ['L p. 4, Algorithm 1'], ['Full projected-gradient algorithm', 'Multivariate independent Gaussian noise'], [
    ('The displayed procedure averages gradients, adds noise, updates and projects in the lecture order.', 'All four operations are shown with their locally defined vectors and a data-independent initializer.'),
    ('The procedure is not certified private by the mere appearance of noise.', 'The text explicitly leaves calibration contingent on a valid raw-gradient sensitivity bound and distinguishes the later clipped variant.'),
], requires=['project-onto-allowed-parameters'], boxes=['projected-gd'])

card('bound-record-influence-not-just-curvature', 'Which change needs a bound?', 'Bounding one update', r'''
<p>Calibrating gradient noise requires comparing records at the same parameter. That is different from checking how well a loss behaves as we adjust its parameters. Our score predictor makes the distinction explicit.</p>
<p>Its gradient is \(g(\theta,y)=\theta-y\). Keeping one student's score fixed gives</p>
\[\begin{gathered}|g(\theta,y)-g(\theta',y)|\\=|\theta-\theta'|.\end{gathered}\]
<p>The gradient changes at the same rate as the parameter. A bound on this rate is called <strong>smoothness</strong>. Yet at fixed \(\theta=0\), the gradient is \(-y\). Without a bound on scores, replacing a record could change it arbitrarily far. Our earlier score range was a separate data restriction.</p>
<p>Convexity also differs from smoothness: \(-\theta^2\) is not convex, yet its derivative \(-2\theta\) changes at a bounded rate. Larger models may lack convenient bounds on record contributions, so we will enforce the bound directly: shorten every overly long gradient before averaging. This controls record influence at every current parameter, which is the comparison privacy needs.</p>
''', ['L pp. 4–5, source clarification'], ['Parameter smoothness versus record influence', 'Reason for enforcing bounded contributions'], [
    ('Smoothness in the parameter does not imply bounded gradients across records.', 'The explicit theta-y example has unit gradient-change rate in theta but unbounded magnitude at theta=0 if labels are unrestricted.'),
    ('Clipping addresses the privacy comparison that is actually needed.', 'The next operation bounds each record contribution at every fixed current parameter, independently of whether optimization has a unique minimum.'),
], requires=['project-a-noisy-gradient-step'])

card('clip-each-gradient-before-averaging', 'Clipping each contribution', 'Bounding one update', r'''
<p>Choose a public length limit \(C>0\). <strong>Clipping</strong> shortens any individual gradient beyond that limit:</p>
\[\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}}.\]
<p>The maximum picks the larger of \(C\) and the gradient length. For a short enough gradient, that is \(C\), leaving it unchanged. Otherwise multiplication by \(C/\|\mathbf g_i\|_2\) preserves direction and reduces its length to \(C\). The pair below shows how this affects the training average.</p>
''' + clipping_lab() + r'''
<p>At \(C=2\), the original mean \((3,1)\) becomes \((1,1)\). Its coordinate ratio changes from three to one, so its direction changes. Bounding record contributions can therefore alter the optimizer's intended improvement.</p>
''', ['L p. 5, gradient-clipping figure'], ['Individual norm clipping', 'How clipping changes an average direction'], [
    ('Clipping guarantees every output gradient has norm at most C.', 'The two maximum-denominator cases are evaluated, using the fact that multiplying every coordinate by a positive factor multiplies Euclidean length by that factor.'),
    ('Clipping can change the mean direction rather than merely its length.', 'The numerical pair gives original mean (3,1) and clipped mean (1,1), whose coordinate ratios differ.'),
], requires=['bound-record-influence-not-just-curvature'])

card('prove-the-clipped-mean-sensitivity', 'Bounding a replacement’s influence', 'Bounding one update', r'''
<p>We now have the ingredient missing from the raw-gradient algorithm: every record contributes a vector of length at most \(C\). Consider the average of \(m\) such contributions, evaluated at one fixed parameter:</p>
\[\overline{\mathbf g}(D)=\frac1m\sum_{i=1}^m\mathbf g_i^{\mathrm c}.\]
<p>These \(m\) records form a <strong>batch</strong>; using the whole dataset gives \(m=n\). If one record is replaced, every unchanged record still receives the same parameter and produces the same gradient. Subtraction therefore cancels all but the changed term:</p>
\[\overline{\mathbf g}(D)-\overline{\mathbf g}(D')=\frac{\mathbf g_j^{\mathrm c}-\mathbf g_j^{\mathrm c\prime}}m.\]
<p>The prime identifies the replacement contribution. Its distance from the old contribution is at most the sum of their lengths, by the <strong>triangle inequality</strong>. Applying the clipping bound to both lengths yields</p>
\[\begin{gathered}
\|\overline{\mathbf g}(D)-\overline{\mathbf g}(D')\|_2\\
\le\frac{\|\mathbf g_j^{\mathrm c}\|_2+\|\mathbf g_j^{\mathrm c\prime}\|_2}{m}\\
\le\frac{2C}{m}.
\end{gathered}\]
<p>The factor two allows the old and new vectors to point in opposite directions, each with length \(C\). Division by \(m\) then reduces their effect on the average. This is the sensitivity bound that will determine our noise scale.</p>
''', ['L p. 6, sensitivity calculation'], ['Cancellation of unchanged contributions', 'Replacement sensitivity 2C/m'], [
    ('Only the replaced record survives in the difference of averages.', 'Both datasets are evaluated at one fixed parameter, so every unchanged record produces the same summand on each side.'),
    ('The average has Euclidean sensitivity at most 2C/m.', 'Apply the stated triangle inequality to the remaining vector difference, insert the two clipping bounds and divide by m.'),
], requires=['clip-each-gradient-before-averaging'])

card('do-not-clip-only-the-average', 'Why clipping must come first', 'Bounding one update', r'''
<p>Averaging raw gradients before clipping would save work, but it does not give our \(2C/m\) bound. That proof required the changed record itself to have a bounded contribution. Bounding only the final average permits a much larger change.</p>
<p>Suppose the \(m-1\) unchanged scalar gradients are zero. The remaining gradient is \(-mC\) on one dataset and \(mC\) on its neighbor. Averaging first gives</p>
\[\frac{-mC}{m}=-C,\qquad\frac{mC}{m}=C.\]
<p>Neither average exceeds the clipping limit, so clipping afterward changes nothing. One record has moved the answer by \(2C\), despite averaging over \(m\) records.</p>
<p>If we instead clip the individual contribution first, it becomes \(-C\) or \(C\). Averaging then limits the effect to</p>
\[\left|\frac{-C}{m}-\frac C m\right|=\frac{2C}{m}.\]
<p>The order therefore determines the sensitivity. Individual clipping before aggregation is what lets a larger batch reduce the calibrated noise.</p>
''', ['L pp. 5–6, original clipping-order counterexample'], ['Individual versus aggregate clipping', 'Explicit sensitivity counterexample'], [
    ('Clipping only the average permits sensitivity 2C.', 'A single raw gradient changing from -mC to mC produces averages -C and C, both unchanged by aggregate clipping.'),
    ('Clipping each contribution first restores the division by m.', 'The changed contribution is limited to -C or C before averaging, so the two final means differ by 2C/m.'),
], requires=['prove-the-clipped-mean-sensitivity'])

card('calibrate-noise-on-the-average', 'Noise for an averaged gradient', 'Bounding one update', r'''
<p>The clipped average has Euclidean sensitivity at most \(2C/m\). Substituting it into the vector Gaussian theorem gives, for \(0<\varepsilon_b\le1\) and \(0<\delta_b<1\),</p>
\[\begin{gathered}
\widetilde{\mathbf g}=\overline{\mathbf g}+\mathbf Z,\\
\mathbf Z\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\sigma=\frac{2C}{m\varepsilon_b}\sqrt{2\ln(1.25/\delta_b)}.
\end{gathered}\]
<p>The subscript \(b\) marks the batch guarantee, written \(\varepsilon,\delta\) in the lecture. Each coordinate of the average receives independent noise with standard deviation \(\sigma\) and variance \(\sigma^2\).</p>
<p>If an implementation adds noise to the sum first, it instead computes</p>
\[\widetilde{\mathbf g}=\frac{\sum_i\mathbf g_i^{\mathrm c}+\mathbf W}{m}.\]
<p>Matching the original release requires \(\mathbf W=m\mathbf Z\). Its coordinate standard deviation is \(\tau=m\sigma\), because multiplication scales distances by \(m\) and squared distances by \(m^2\). Division restores variance \(\tau^2/m^2\).</p>
<p>A <strong>noise multiplier</strong> defined as \(\nu=\tau/C\) therefore corresponds to average-noise standard deviation \(\nu C/m\). These conventions describe the same mechanism only when that normalization is respected.</p>
''', ['L p. 6', 'A p. 4, vector Gaussian theorem'], ['Gaussian calibration for a clipped mean', 'Sum/mean and noise multiplier conventions'], [
    ('The specified vector release is private for a fixed batch and parameter.', 'Use the supplied Gaussian theorem with the proved Euclidean sensitivity 2C/m, locally specified epsilon/delta ranges and independent coordinate noise.'),
    ('Equivalent sum noise has m times the standard deviation.', 'Set W=mZ and divide the entire noisy sum by m; ordinary distances scale linearly and their squares scale quadratically.'),
], requires=['do-not-clip-only-the-average'])

card('condition-on-the-training-history', 'Using a common earlier history', 'Bounding one update', r'''
<p>Our sensitivity proof used the same parameter on both datasets. In training, earlier private updates determine that parameter, and actual neighboring runs can reach different values. We must account for those earlier results before using cancellation again.</p>
<p>We examine the next calculation after specifying its <strong>history</strong>: the initializer and earlier noisy directions. This is conditioning on the history. For example, specifying \(\boldsymbol\theta_0\) and \(\widetilde{\mathbf g}_0\) fixes</p>
\[\begin{gathered}\boldsymbol\theta_1\\=\Pi_\Theta(\boldsymbol\theta_0-\eta\widetilde{\mathbf g}_0).\end{gathered}\]
<p>Later updates and public projections are determined in the same way. Comparing \(D,D'\) with the same specified history therefore gives one common current parameter. Unchanged records produce identical gradients, so their cancellation proves sensitivity \(2C/m\) again.</p>
<p>Real runs need not assign histories equal probabilities. <strong>Adaptive composition</strong> allows later steps to depend on earlier outputs and handles those differences. It requires a next-step guarantee after every fixed history, which our cancellation and fresh-noise calculation establish.</p>
''', ['L pp. 4, 6', 'A pp. 2, 6, adaptive composition premise'], ['Conditioning on an output history', 'Why unchanged gradients cancel during adaptive training'], [
    ('The sensitivity proof applies after any common specified history.', 'Data-independent initialization and the same prior noisy directions determine one current parameter, making unchanged records produce identical gradients.'),
    ('Conditioning is a proof requirement rather than equality of actual runs.', 'The prose explicitly allows different history probabilities while checking the next mechanism for each specified common history.'),
], requires=['calibrate-noise-on-the-average'])

card('preserve-privacy-through-an-update', 'Privacy survives the update', 'Bounding one update', r'''
<p>After fixing the history, the model update uses the private noisy direction without reading the records again. Write that mechanism as \(M(D)\), with update function \(U(\mathbf v)=\boldsymbol\theta_t-\eta\mathbf v\).</p>
<p>An updated-model event \(E\) occurs exactly for directions in</p>
\[G_E=\{\mathbf v:U(\mathbf v)\in E\}.\]
<p>The fixed history makes this the same set for both neighbors. Applying direction privacy gives</p>
\[\begin{gathered}
\Pr[U(M(D))\in E]\\
=\Pr[M(D)\in G_E]\\
\le e^{\varepsilon_b}\Pr[M(D')\in G_E]\\+\delta_b.
\end{gathered}\]
<p>The last probability is exactly \(\Pr[U(M(D'))\in E]\), proving update privacy. Including public projection in \(U\) gives the same argument. This preservation under a fixed transformation is <strong>post-processing</strong>.</p>
<p>A randomized initializer may join the history if it is independent of protected records. Its distribution then does not change between neighbors. Additional raw-loss inspection, however, uses information beyond \(M(D)\) and requires its own privacy analysis.</p>
''', ['L p. 4', 'A p. 2, post-processing'], ['Post-processing proved by corresponding events', 'Privacy of updates and projection'], [
    ('A parameter-update event inherits the noisy-gradient event inequality.', 'Define the exact set of directions mapped into that event, substitute it into the gradient guarantee and identify the same set on the neighboring dataset.'),
    ('Public projection preserves this argument.', 'It can be included in the same fixed map U; the corresponding direction set remains the same for both neighboring inputs.'),
], requires=['condition-on-the-training-history'])

card('choose-a-uniform-minibatch', 'Choosing a random batch', 'From gradient descent to DP-SGD', r'''
<p>Revisiting all \(n\) students at every update is expensive. <strong>Stochastic gradient descent</strong> reduces that work by estimating the training direction from a smaller random batch.</p>
<p>Our sampler chooses a set \(S\) of exactly \(m\) indices, uniformly among all size-\(m\) subsets of \(\{1,\ldots,n\}\). For \(n=4,m=2\), these are</p>
\[\begin{gathered}
\{1,2\},\ \{1,3\},\ \{1,4\},\\
\{2,3\},\ \{2,4\},\ \{3,4\}.
\end{gathered}\]
<p>Each occurs with probability \(1/6\). Index one appears in three possibilities, giving inclusion probability \(1/2=m/n\). Generally, symmetry gives every index the same chance, and each set includes exactly \(m\) of \(n\) indices. Their common inclusion probability is therefore \(\rho=m/n\).</p>
<p>A set has no repeated indices, so sampling is <strong>without replacement within each batch</strong>. The next update draws a fresh independent set, allowing students to return later. We will use this specific sampling law both to determine which gradient the random average estimates and to improve its privacy guarantee.</p>
''', ['L pp. 5–6, Algorithm 2 sampler'], ['Uniform fixed-size sampling', 'Inclusion probability and repeated sampling'], [
    ('Every record is included with probability m/n.', 'The six-batch example counts occurrences explicitly; the general symmetry argument uses equal inclusion rates and exactly m inclusions per batch.'),
    ('Within-batch nonreplacement does not prevent later reuse.', 'The chapter distinguishes one subset, which has no duplicates, from fresh independently selected subsets at successive steps.'),
], requires=['preserve-privacy-through-an-update'])

card('estimate-a-gradient-with-a-random-batch', 'What does the batch estimate?', 'From gradient descent to DP-SGD', r'''
<p>To check whether uniform sampling favors some contributions, fix the current parameters and record vectors \(\mathbf v_i\). Only the sampled set \(S\) is random. The indicator \(I_i\) equals one when index \(i\) is selected and zero otherwise, so</p>
\[\frac1m\sum_{i\in S}\mathbf v_i=\frac1m\sum_{i=1}^n I_i\mathbf v_i.\]
<p>Multiplication keeps precisely the selected terms. Inclusion probability \(m/n\) gives \(\mathbb E[I_i]=m/n\): the indicator contributes one with that probability and zero otherwise.</p>
<p>Distributing each batch's probability across the terms in its sum, then adding in the other order, gives the same average. This is <strong>linearity of expectation</strong>:</p>
\[\begin{gathered}
\mathbb E\!\left[\frac1m\sum_{i\in S}\mathbf v_i\right]\\
=\frac1m\sum_i\mathbb E[I_i]\mathbf v_i\\
=\frac1n\sum_i\mathbf v_i.
\end{gathered}\]
<p>The estimate is <strong>unbiased</strong> because its expectation equals the full average. Indicator independence was unnecessary. With clipped contributions, this estimates the full clipped average; clipping itself may still have changed the original training direction.</p>
''', ['L pp. 5–6, minibatch prerequisite'], ['Indicators and linearity of expectation', 'Expected clipped-batch gradient'], [
    ('A sampled sum equals a full sum with indicator multipliers.', 'Each indicator is explicitly zero or one, removing exactly the records absent from the sample.'),
    ('The expected batch average is the full contribution average.', 'Compute each indicator expectation as m/n, explain linearity through the shared probability-weighted sum, and cancel m in the resulting expression.'),
], requires=['choose-a-uniform-minibatch'])

card('put-the-dpsgd-steps-together', 'The complete DP-SGD procedure', 'From gradient descent to DP-SGD', r'''
<p>We can now replace the full raw-gradient calculation with a bounded random-batch calculation. Choose public \(m,C,\eta,T\), initialize independently of protected records, and use the calibrated average-noise scale \(\sigma\). These operations form differentially private stochastic gradient descent:</p>
<section class="statement"><h2>Algorithm 2 · DP-SGD</h2>
<p>For \(t=0,\ldots,T-1\), draw a fresh uniform size-\(m\) set \(S_t\). For every \(i\in S_t\), calculate</p>
\[\begin{gathered}
\mathbf g_i=\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\
\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}},\\
\overline{\mathbf g}_t=\frac1m\sum_{i\in S_t}\mathbf g_i^{\mathrm c},\\
\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\boldsymbol\theta_{t+1}=\boldsymbol\theta_t-\eta(\overline{\mathbf g}_t+\mathbf Z_t).
\end{gathered}\]
<p>Publish the final model \(\boldsymbol\theta_T\).</p></section>
<p>The notation \(S_t\) adds a step index to the lecture's \(S\). Superscript \(\mathrm c\) distinguishes the clipped gradient, which the lecture writes back into \(\mathbf g_i\). Noise is independent of sampling and earlier noise; indices and individual gradients stay internal.</p>
<p>Algorithm 2 updates directly, without projection. Its final model incorporates all \(T\) data accesses, so their combined privacy remains to be calculated.</p>
''', ['L p. 6, Algorithm 2'], ['Complete DP-SGD procedure', 'Internal values and released model'], [
    ('The algorithm uses the mechanism previously analyzed component by component.', 'The equations place individual clipping before averaging, add independent coordinate noise to that average and perform the parameter update.'),
    ('The final model requires a sequence-level privacy analysis.', 'It depends on all T data accesses even though individual gradients and batch identities are not released.'),
], requires=['estimate-a-gradient-with-a-random-batch'], boxes=['dpsgd'])

card('work-through-one-noisy-update', 'Calculating one complete step', 'From gradient descent to DP-SGD', r'''
<p>For scores \((0,0,1)\), suppose the batch selects students \(1\) and \(3\). At \(\theta_t=0.8\), their derivatives are \(0.8\) and \(-0.2\). Clipping at \(C=0.5\) gives \(0.5\) and \(-0.2\), averaging to \(0.15\).</p>
<p>With learning rate \(\eta=0.4\), noise value \(z=0.1\) produces</p>
\[\begin{gathered}\theta_{t+1}\\=0.8-0.4(0.15+0.1)\\=0.7.\end{gathered}\]
''' + update_lab() + r'''
<p>The noise slider inspects a possible calculation. Actual training draws from the calibrated distribution. Privacy compares probabilities of all outputs on neighboring datasets, so this single visible update does not establish it.</p>
''', ['L p. 6, original worked Algorithm 2 instance'], ['Explicit sampling-to-update calculation', 'Noise realization versus output distribution'], [
    ('The default update equals 0.7.', 'The prose calculates each derivative, clips it separately, averages the results, adds the selected noise, scales by the learning rate and subtracts from the current parameter.'),
    ('The slider is an arithmetic demonstration rather than a privacy test.', 'It selects one possible noise realization, whereas the previously stated definition compares full event probabilities for all neighboring inputs.'),
], requires=['put-the-dpsgd-steps-together'])

card('compose-the-conditional-releases', 'Accounting for repeated updates', 'Accounting for the full run', r'''
<p>A student may return in later batches. Since the final model incorporates every noisy direction, its guarantee must account for their complete sequence.</p>
<p>Our batch guarantee \((\varepsilon_b,\delta_b)\) holds after every fixed history. It also bounds a random-batch step: for fixed sampled indices, neighboring full datasets produce identical or neighboring batches. Averaging the batch inequality over the same sampling probabilities preserves it.</p>
<section class="statement"><h2>Basic composition</h2>
<p>The supplied adaptive theorem adds the parameters of steps whose guarantees hold after every history. For \(T\) equal guarantees, the sequence is</p>
\[(T\varepsilon_b,\ T\delta_b)\text{-DP}.\]</section>
<p>The final model is computed from this sequence and an independent initializer. Post-processing therefore transfers the sequence's guarantee to the published parameters.</p>
<p>With \(T=1000\), \(\varepsilon_b=0.5\), and \(\delta_b=10^{-6}\), this gives \((500,0.001)\)-DP. The multiplier \(e^{500}\) permits enormous probability differences. Reducing per-step \(\varepsilon_b\) requires more noise, but a stronger composition theorem can improve the guarantee without changing training.</p>
''', ['L p. 6', 'A p. 2, Theorem 1'], ['Adaptive basic composition', 'Private internal sequence implies private final model'], [
    ('The unsampled batch guarantee also bounds the random-batch step.', 'For every fixed index set, neighboring full datasets induce equal or replacement-neighbor batches; averaging the same inequality over data-independent set probabilities preserves its parameters.'),
    ('The final model inherits the composed sequence guarantee.', 'The supplied theorem sums the conditional step parameters, and the final parameter is a fixed computation from that private sequence and independent initialization.'),
], requires=['work-through-one-noisy-update'])

card('retain-both-advanced-composition-terms', 'Using advanced composition', 'Accounting for the full run', r'''
<p>Advanced composition can certify a smaller total multiplicative parameter by introducing an additional additive allowance \(\delta_a\). For \(T\) adaptive \((\varepsilon_b,\delta_b)\)-DP steps, \(\varepsilon_b>0\), and \(0<\delta_a<1\), the supplied theorem gives</p>
<section class="statement"><h2>Advanced composition</h2>
\[\begin{aligned}
\varepsilon_{\mathrm{adv}}
&=\varepsilon_b\sqrt{2T\ln(1/\delta_a)}\\
&\quad+T\varepsilon_b\frac{e^{\varepsilon_b}-1}{e^{\varepsilon_b}+1},\\
\delta_{\mathrm{adv}}&=T\delta_b+\delta_a.
\end{aligned}\]</section>
<p>Our common-history argument verifies its premise; actual updates need not be independent. We apply the stated theorem without deriving its full proof, and require \(\delta_{\mathrm{adv}}<1\) for a useful bound.</p>
<p>Holding other parameters fixed, the first term grows as \(\sqrt T\), but the second grows as \(T\). Both must be evaluated; keeping only square-root growth would omit a real cost.</p>
<p>To compare this with basic composition, use the same total additive allowance. The basic guarantee remains valid when \(T\delta_b\) increases to \(\delta_{\mathrm{adv}}\), since its inequality becomes weaker. We can then choose the smaller certified multiplicative parameter. The next improvement will use the sampling probability that these generic composition bounds ignored.</p>
''', ['L p. 6, corrected shorthand', 'A p. 6, Theorem 3'], ['Full adaptive advanced-composition bound', 'Comparing guarantees at the same delta'], [
    ('The supplied theorem can be applied to the adaptive training sequence.', 'The earlier common-history argument verifies exactly the theorem’s conditional per-step premise.'),
    ('Neither the linear accumulation term nor extra additive allowance can be dropped.', 'Both are retained in the exact displayed theorem, and the text identifies their different dependence on step count.'),
], requires=['compose-the-conditional-releases'])

card('separate-included-and-excluded-batches', 'Separating two sampling cases', 'Why hidden sampling helps', r'''
<p>Our accounting has not yet used the chance that the changed record is absent. Fix a history, neighbors differing at index \(j\), and an output event \(E\). For batch size \(m<n\), the inclusion probability is \(\rho=m/n\).</p>
<p>Among runs excluding \(j\), call the event probability \(p_0\). This <strong>conditional probability</strong> describes just that group. Both datasets have identical records and sampling probabilities there, so they share \(p_0\). Among runs including \(j\), call the probabilities \(p_1\) on \(D\) and \(p_1'\) on \(D'\).</p>
<p>The complete event probabilities multiply each within-group probability by its group's chance, then add:</p>
\[\begin{aligned}
P&=(1-\rho)p_0+\rho p_1,\\
Q&=(1-\rho)p_0+\rho p_1'.
\end{aligned}\]
<p>This is the law of total probability: the included group occurs with probability \(\rho\), and the event occurs within it with probability \(p_1\), contributing \(\rho p_1\).</p>
<p>The observer receives only the noisy output, without batch indices. We therefore compare these mixtures. The remaining proof bounds how far replacing the record separates \(P\) from \(Q\).</p>
''', ['L p. 6, amplification prerequisite', 'S Theorem 9'], ['Conditional branch probabilities', 'Total probability for sampled mechanisms'], [
    ('The excluded branch has the same event probability on both datasets.', 'Its sampled records all come from the unchanged common rows, with the same uniform selection law.'),
    ('The full probabilities are the displayed two-branch mixtures.', 'The prose explains each product as branch frequency times within-branch event frequency and adds the two mutually exclusive exhaustive cases.'),
], requires=['retain-both-advanced-composition-terms'])

card('pair-uniform-batches-for-amplification', 'Comparing included batches', 'Why hidden sampling helps', r'''
<p>Within the included group, pair batches containing the same \(m-1\) unchanged records and either the old record or its replacement. Every pair differs in one record, so batch privacy applies. Writing \(a=e^{\varepsilon_b}\ge1\), averaging those inequalities gives</p>
\[p_1\le a p_1'+\delta_b.\]
<p>The choices of unchanged records have the same probabilities on both sides. Those weights sum to one, keeping the additive term \(\delta_b\). The multiplier is still \(a\); improving it requires connecting the included probability to the excluded probability \(p_0\).</p>
<section class="statement"><h2>Lemma 1 · Subsampling amplification</h2>
<p>A hidden uniform size-\(m\) batch from \(n\) records improves a replacement guarantee \((\varepsilon_b,\delta_b)\) to</p>
\[\begin{gathered}
\varepsilon_s=\ln\bigl(1+\rho(e^{\varepsilon_b}-1)\bigr),\\
\delta_s=\rho\delta_b.
\end{gathered}\]
<p>Here \(1\le m\le n\), \(\rho=m/n\), \(\varepsilon_b\ge0\), and \(0\le\delta_b<1\).</p></section>
<p>The lecture calls the new pair \((\varepsilon',\delta')\); subscript \(s\) identifies the sampled step here. We will derive this result by supplying the missing included-to-excluded comparison, then combining both inequalities.</p>
''', ['L p. 6, Lemma 1', 'S Theorem 9'], ['Exact amplification statement', 'Pairing included neighboring batches'], [
    ('The included old-record and replacement-record branches obey the batch DP bound.', 'Pair batches with the identical other m-1 rows, apply replacement privacy to each pair and average over identical pairing probabilities.'),
    ('The exact amplification lemma concerns hidden uniform fixed-size sampling.', 'The statement specifies sampling without exposing indices, its replacement adjacency, the sampling fraction and both exact parameters.'),
], requires=['separate-included-and-excluded-batches'], boxes=['subsampling'])

card('connect-included-and-excluded-batches', 'Comparing included and excluded batches', 'Why hidden sampling helps', r'''
<p>To compare \(p_1\) with \(p_0\), select a uniform excluded batch, remove one member uniformly, and insert the changed record from \(D\). The pair differs by one replacement. We must check that its included batch has the right uniform distribution.</p>
<p>For \(n=4,m=2\) with index one changed,</p>
<table><thead><tr><th>Excluded batch</th><th>Possible retained record</th></tr></thead><tbody>
<tr><td>\(\{2,3\}\)</td><td>\(2\) or \(3\)</td></tr>
<tr><td>\(\{2,4\}\)</td><td>\(2\) or \(4\)</td></tr>
<tr><td>\(\{3,4\}\)</td><td>\(3\) or \(4\)</td></tr>
</tbody></table>
<p>The six choices are equally likely and each retained record appears twice. Inserting record one therefore gives a uniform included batch.</p>
<p>Generally, any retained set of \(m-1\) unchanged records could arise by adding, then removing, any of the \(n-m\) other unchanged records. Every retained set has the same number of equally likely ways to arise, proving uniformity.</p>
<p>Apply batch privacy to each paired replacement and average. Because the paired batches now have exactly the distributions defining \(p_1\) and \(p_0\), we obtain</p>
\[p_1\le a p_0+\delta_b.\]
''', ['L p. 6, expanded amplification proof', 'S Theorem 9'], ['Pairing included and excluded batches', 'Uniformity justified by equal counts'], [
    ('Removing a uniformly chosen member of a uniform excluded batch produces the required uniform retained set.', 'The small example counts all six choices; generally every retained m-1 subset has the same n-m possible removed members, each arising with equal probability.'),
    ('The included and excluded branches satisfy the displayed DP inequality.', 'Inserting the changed row after removal creates a one-record replacement pair, and averaging these correctly distributed pairs yields p1<=a p0+delta_b.'),
], requires=['pair-uniform-batches-for-amplification'])

card('derive-the-amplified-event-bound', 'Completing the amplification proof', 'Why hidden sampling helps', r'''
<p>We have two bounds on \(p_1\). If \(p_1'\le p_0\), subtracting \(p_1'\) from \(p_1\le ap_1'+\delta_b\) gives \((a-1)p_1'+\delta_b\). Otherwise, subtracting it from \(p_1\le ap_0+\delta_b\) removes more than \(p_0\), giving at most \((a-1)p_0+\delta_b\). Together,</p>
\[\begin{gathered}
p_1-p_1'\\\le(a-1)\min\{p_0,p_1'\}+\delta_b.
\end{gathered}\]
<p>The weighted average \(Q\) is at least the smaller branch probability. Since \(a-1\ge0\), replacing the minimum by \(Q\) preserves the upper bound. Subtracting the mixtures cancels their shared excluded part:</p>
\[\begin{gathered}
P-Q=\rho(p_1-p_1')\\
\le\rho(a-1)Q+\rho\delta_b.
\end{gathered}\]
<p>Adding \(Q\) gives</p>
\[P\le[1+\rho(a-1)]Q+\rho\delta_b.\]
<p>This is DP with \(\delta_s=\rho\delta_b\) and \(e^{\varepsilon_s}=1+\rho(a-1)\). Taking the logarithm proves the claimed formula; exchanging neighbors proves the reverse inequality.</p>
<p>For \(m=n\), the formula returns the original guarantee. Revealing batch indices would expose inclusion, so this hidden-mixture improvement would no longer follow.</p>
''', ['L p. 6, expanded amplification proof', 'S Theorem 9'], ['Two-case event bound', 'Exact amplified privacy parameters'], [
    ('The difference of included probabilities is bounded using the smaller branch probability.', 'Split on whether p1prime or p0 is smaller and subtract p1prime from the corresponding proved inequality.'),
    ('The total mixture obeys the exact amplified event inequality.', 'Bound the smaller probability by the mixture Q, subtract the shared excluded branch, add Q back and identify the new multiplier and allowance.'),
], requires=['connect-included-and-excluded-batches'])

card('calculate-an-amplified-training-budget', 'Calculating a training budget', 'Accounting for the full run', r'''
<p>Use \(n=10{,}000\), \(C=1\), batch parameters \(\varepsilon_b=0.5\), \(\delta_b=10^{-6}\), and extra allowance \(\delta_a=10^{-5}\). At \(m=100\), inclusion probability \(\rho=0.01\) gives</p>
\[\begin{gathered}
\varepsilon_s=\\\ln\bigl(1+0.01(e^{0.5}-1)\bigr)\\
\approx0.006466,\\\delta_s=10^{-8}.
\end{gathered}\]
<p>We compose the sampled pair. For \(T=1000\), the advanced additive allowance is \(1000\cdot10^{-8}+10^{-5}\), or \(2\cdot10^{-5}\).</p>
''' + budget_lab() + r'''
<p>The calculation calibrates batch noise, amplifies through sampling, then composes the steps. The controls hold batch privacy fixed. Increasing \(m\) reduces mean noise but increases inclusion probability, changing both final parameters. The total additive allowance is therefore not held fixed.</p>
''', ['L p. 6, exact numerical substitution', 'A p. 6'], ['Amplification followed by composition', 'Tracking noise and all privacy parameters'], [
    ('The default sampled-step guarantee is approximately (0.006466,1e-8).', 'Substitute the explicitly listed sampling fraction and batch parameters into both exact amplification equations.'),
    ('The advanced total additive allowance is 2e-5.', 'Multiply the sampled-step delta by 1000 and add the separate advanced-composition allowance 1e-5.'),
    ('The controls change both noise scale and total allowance when batch size changes.', 'The per-batch parameters remain fixed while sensitivity 2C/m and sampling fraction m/n are recalculated.'),
], requires=['derive-the-amplified-event-bound'])

card('understand-variance-and-independence', 'Measuring sampling variation', 'Utility and implementation', r'''
<p>The school also needs accurate predictions. Even without privacy noise, different samples produce different fitted scores. To measure that variation, return to our population with zero and one equally likely.</p>
<p>A random label \(Y\) differs from its mean \(1/2\) by either \(-1/2\) or \(1/2\). Its average squared deviation is therefore \(1/4\). This is its <strong>variance</strong>; for any random number \(X\) with mean \(\mu\),</p>
\[\operatorname{Var}(X)=\mathbb E[(X-\mu)^2].\]
<p>Finding the sample mean's variance requires expanding a square, creating products of deviations from different students. Two such deviations are \(A=Y_1-1/2\) and \(B=Y_2-1/2\), each with mean zero. Independence makes the joint probability of values \(a,b\) the product \(p_aq_b\) of their individual probabilities. Hence</p>
\[\begin{gathered}
\mathbb E[AB]=\sum_{a,b}abp_aq_b\\
=\left(\sum_a ap_a\right)\left(\sum_b bq_b\right)\\
=\mathbb E[A]\mathbb E[B]=0.
\end{gathered}\]
<p>The double sum covers every value pair. Factoring separates the two zero means, explaining why cross terms disappear after averaging, rather than in each individual sample.</p>
''', ['L p. 1, sampling-error prerequisite'], ['Variance and centered variables', 'Vanishing cross terms for independent centered labels'], [
    ('A fair zero-or-one label has variance one quarter.', 'Its mean is one half and either possible deviation has square one quarter.'),
    ('Independent centered labels have a zero expected product.', 'Factor their joint probabilities using independence, distribute the finite double sum into a product of expectations and use both zero means.'),
], requires=['calculate-an-amplified-training-budget'])

card('separate-sampling-error-from-privacy-noise', 'Comparing two sources of error', 'Utility and implementation', r'''
<p>By linearity, our independent labels' mean \(\overline Y=\frac1n\sum_iY_i\) has expectation \(1/2\). With deviations \(A_i=Y_i-1/2\), its squared error is</p>
\[\begin{gathered}
(\overline Y-1/2)^2\\
=\frac1{n^2}\sum_i A_i^2\\+\frac2{n^2}\sum_{i<j}A_iA_j.
\end{gathered}\]
<p>The second sum covers each distinct pair once. Its expectation is zero by the preceding independence argument. Each of the \(n\) squared terms averages to \(1/4\), leaving</p>
\[\operatorname{Var}(\overline Y)=\frac{n/4}{n^2}=\frac1{4n}.\]
<p>Taking the square root gives root mean squared error \(1/(2\sqrt n)\): square, average, then take the square root.</p>
<p>Publishing \(\overline Y+Z\) with independent centered Gaussian noise introduces another cross term. Its expectation vanishes because the noise averages to zero for every sample. Thus</p>
\[\operatorname{Var}(\overline Y+Z)=\frac1{4n}+\sigma^2.\]
<p>At fixed privacy parameters, sensitivity \(1/n\) makes \(\sigma\) proportional to \(1/n\). Noise variance therefore decreases as \(1/n^2\), faster than the sampling term. This comparison concerns the bounded mean, not arbitrary learning problems.</p>
''', ['L pp. 1, 4, explicit bounded-mean calculation'], ['Sampling variance derived from an expansion', 'Independent noise and sample-size dependence'], [
    ('The sample mean has variance 1/(4n).', 'Expand the square of the centered mean, count n diagonal terms with expectation one quarter and use the previously proved zero off-diagonal expectations.'),
    ('Independent output-noise variance adds to the sample-mean variance.', 'The expanded cross term averages to zero because independent noise has mean zero for every fixed sample-mean error.'),
    ('The privacy-noise variance decays faster in this example.', 'The calibrated standard deviation scales with sensitivity 1/n, so its square scales as 1/n squared while sampling variance is 1/(4n).'),
], requires=['understand-variance-and-independence'])

card('add-logarithmic-privacy-losses', 'Adding privacy losses', 'Utility and implementation', r'''
<p>To refine the privacy bound, compare neighboring output densities for two observed noisy scalar directions \((u_1,u_2)\).</p>
<p>After fixing the first value, the second has density \(p_D(u_2\mid u_1)\). This <strong>conditional density</strong> equals the density for the pair divided by the first value's density \(p_D(u_1)\). Consequently,</p>
\[\begin{gathered}
p_D(u_1,u_2)\\=p_D(u_1)\,p_D(u_2\mid u_1).
\end{gathered}\]
<p>This extends our earlier rule of multiplying a group's probability by its within-group probability. Gaussian noise gives positive densities, making division valid. We compare both datasets at the same observed values and history.</p>
<p>The logarithm of their density ratio is <strong>privacy loss</strong>. Factoring both pair densities gives</p>
\[\begin{gathered}
\ln\frac{p_D(u_1,u_2)}{p_{D'}(u_1,u_2)}\\
=\ln\frac{p_D(u_1)}{p_{D'}(u_1)}\\
+\ln\frac{p_D(u_2\mid u_1)}{p_{D'}(u_2\mid u_1)}.
\end{gathered}\]
<p>The identity \(\ln(ab)=\ln a+\ln b\) follows because multiplying exponentials adds exponents. Repeating this factorization makes losses add through adaptive training without assuming independent outputs.</p>
''', ['L p. 7', 'A pp. 3, 6'], ['Joint and conditional output densities', 'Why sequential privacy losses add'], [
    ('The joint likelihood factors into a first-output term and a conditional second-output term.', 'The prose defines the conditional density by division and explains the corresponding discrete branch-frequency multiplication.'),
    ('Logarithmic privacy loss adds across the sequence.', 'Substitute both neighboring density factorizations into the ratio and apply the locally explained logarithm product identity.'),
], requires=['separate-sampling-error-from-privacy-noise'])

card('understand-what-an-accountant-certifies', 'What an accountant can certify', 'Utility and implementation', r'''
<p>Evaluating privacy loss at the output drawn on \(D\) gives a random number \(L\). A <strong>privacy accountant</strong> combines information about these losses into a total guarantee. Keeping only one pair per step discards information: the same Gaussian noise satisfies several \(\varepsilon,\delta\) tradeoffs.</p>
<p>The lecture names moment accounting and Rényi DP, which use averages such as \(\mathbb E[e^{\alpha L}]\) for chosen \(\alpha>0\). Exponentiation gives large losses much larger weight. Above a threshold \(u\), its value is at least \(e^{\alpha u}\), so</p>
\[\Pr[L\ge u]\le\frac{\mathbb E[e^{\alpha L}]}{e^{\alpha u}}.\]
<p>The expected exponential must cover that event's probability times its minimum contribution. Bounding this average therefore controls large losses. Sharper training bounds need further composition and conversion theorems, whose derivations are outside this chapter.</p>
<p>Approximate DP itself does not imply \(\Pr[L>\varepsilon]\le\delta\). An accountant needs a valid conversion and the correct sampling law: fresh uniform subsets differ from randomly reordering the dataset once and dividing it into disjoint batches.</p>
''', ['L p. 7', 'A pp. 3, 6'], ['Privacy accounting and retained loss information', 'Scope of Gaussian-specific advanced methods'], [
    ('An exponential moment controls the chance of a large privacy loss.', 'On L>=u the exponential contributes at least exp(alpha u), so its expectation is at least that threshold times the event probability; division proves the displayed tail bound. Further composition/conversion theorems are identified as outside the derivation.'),
    ('An accounting result is conditional on the actual implemented mechanism.', 'The explicit example distinguishes fresh uniform subsets from shuffled disjoint batches and identifies which sampler premise would change.'),
], requires=['add-logarithmic-privacy-losses'])

card('state-what-pretraining-is-protected', 'Which records are protected?', 'Utility and implementation', r'''
<p>A school might start with a model trained elsewhere, then continue training on its students. These stages are <strong>pretraining</strong> and <strong>fine-tuning</strong>. A useful starting model can reduce the private training needed, but its origin determines which records our proof protects.</p>
<p>If public pretraining is independent of protected students, replacing one protected record leaves the initializer unchanged. Our fixed-history argument then applies to their fine-tuning data. If initialization already used those records nonprivately, that premise fails. Later private updates do not retroactively protect earlier nonprivate access.</p>
<p>Our guarantee is <strong>central DP</strong>: a trusted trainer sees raw records and releases a protected aggregate or model. Individual gradients need not be safe to disclose. In our score model at \(\theta=0,C=1\), the clipped gradient equals \(-y\), revealing the label to its recipient.</p>
<p><strong>Local DP</strong> would protect each participant's message before collection. Noise added only after combining individual gradients does not supply that different guarantee.</p>
''', ['L p. 7, pretraining and central privacy'], ['Pretraining and fine-tuning scope', 'Central privacy versus disclosure of individual gradients'], [
    ('Independent public pretraining satisfies the initializer requirement for protected fine-tuning records.', 'Replacing a protected fine-tuning record leaves the pretrained parameters unchanged, giving the common starting value used in the conditional proof.'),
    ('Raw individual gradients do not inherit aggregate privacy.', 'The explicit theta=0 and C=1 example makes the clipped contribution exactly minus the label, so revealing that contribution reveals the label.'),
], requires=['understand-what-an-accountant-certifies'])

card('connect-the-proof-to-implementation', 'Matching code to the proof', 'Utility and implementation', r'''
<p>An implementation must preserve the analyzed order: bound each record's gradient, combine those contributions, then add calibrated noise. Ordinary training may compute only an aggregate, so individual clipping creates additional work.</p>
<p>Storing \(m\) gradients with \(d\) coordinates uses \(md\) numbers, compared with \(d\) for their average. This explains a possible memory cost; efficient implementations may avoid simultaneous storage while producing the same clipped aggregate.</p>
<p>A smaller \(C\) changes more contributions, while a larger value increases sensitivity \(2C/m\) and the noise needed at fixed batch privacy. Neither change alone determines accuracy.</p>
<p>Accounting covers a specified maximum number of steps. Stopping sooner based only on already-private outputs is post-processing of that sequence. Inspecting additional raw losses to choose settings or stopping times uses new protected information. Private validation and tuning therefore need their own guarantees before the complete released model receives a valid total budget.</p>
''', ['L p. 7, implementation and utility'], ['Per-example computation and memory cost', 'Clipping choices, stopping and additional data accesses'], [
    ('Naively materializing all record gradients costs md stored numbers.', 'There are m record gradients and d coordinates in each, whereas their single average has d coordinates.'),
    ('Clipping creates a concrete optimization/noise tradeoff.', 'Lower C changes more original contributions while higher C increases the proved sensitivity and hence the calibrated noise scale.'),
    ('Additional raw-data inspection is not automatically covered by post-processing.', 'Its input includes private information beyond the previously privatized outputs, so the event-map proof for a fixed function of those outputs does not apply.'),
], requires=['state-what-pretraining-is-protected'])
