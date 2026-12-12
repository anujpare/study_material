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



card('learn-a-rule-from-records', 'What are we trying to learn?', 'Learning before privacy', r'''
<p>A school wants to predict a student's test score. It has records from earlier students: information available before the test, called \(x\), and the score they eventually received, called \(y\). The score is the <strong>label</strong>. We scale scores to lie between \(0\) and \(1\).</p>
<p>With \(n\) students, the training dataset is</p>
\[\begin{gathered}D=\\\bigl((x_1,y_1),\ldots,(x_n,y_n)\bigr).\end{gathered}\]
<p>The subscript tells us which student's record we mean. <strong>Learning means using these records to choose a prediction rule for a new student.</strong></p>
<p>Start with the simplest rule: predict the same number \(\theta\) for everyone. We write this as \(f_\theta(x)=\theta\). If the observed scores are \((0,0,1)\), predicting zero is perfect for two students and wrong for the third. How should we choose the compromise?</p>
<p>A more flexible model adjusts several numbers. We collect them in a vector \(\boldsymbol\theta\in\mathbb R^d\), meaning a list of \(d\) real-valued parameters. The rule becomes \(f_{\boldsymbol\theta}(x)\). We will understand the one-number model first. Predicting a numerical value is called <strong>regression</strong>.</p>
''', ['L p. 1'], ['Records, labels, models and parameter vectors', 'Constant-regression running example'], [
    ('Training selects parameters rather than a new input.', 'The dataset supplies observed input-label pairs; the chosen parameter list determines the function later evaluated on another input.'),
    ('The running example is scalar regression.', 'Its explicitly specified prediction is the single real number theta, independent of x, for labels in the interval [0,1].'),
])

card('measure-loss-in-the-population', 'Which prediction makes fewer mistakes?', 'Learning before privacy', r'''
<p>To choose between predictions, we need to measure their errors. For our constant prediction \(\theta\) and a student's actual score \(y\), use the <strong>squared-error loss</strong></p>
\[\ell(\theta,x,y)=\tfrac12(\theta-y)^2.\]
<p>Squaring makes errors in either direction costly. A large mistake costs more than a small one. The factor \(1/2\) will make the derivative simpler; it does not change which prediction is best.</p>
<p>We care about the <strong>average error on future students</strong>. Suppose, in a small population we can calculate, scores are zero or one with equal probabilities. Multiply each possible loss by its probability and add:</p>
\[L(\theta)=\tfrac14\theta^2+\tfrac14(\theta-1)^2.\]
<p>Each quarter is a probability of \(1/2\) times the loss's factor \(1/2\). This weighted average is the <strong>population risk</strong>. In general,</p>
\[\begin{gathered}L(\boldsymbol\theta)\\=\mathbb E_{(X,Y)\sim\mathcal P}[\ell(\boldsymbol\theta,X,Y)].\end{gathered}\]
<p>The distribution \(\mathcal P\) gives the probabilities of future examples. The notation \((X,Y)\sim\mathcal P\) means drawing one such example. Expectation \(\mathbb E\) means taking its probability-weighted average loss, just as above. The prediction is fixed while the possible student varies.</p>
''', ['L p. 1, Eq. (1)'], ['Loss, distribution and expectation', 'Population risk'], [
    ('Population risk holds the parameter fixed and averages over a fresh example.', 'The distribution specifies example probabilities, and expectation is introduced as multiplying each resulting loss by its probability and adding.'),
    ('The two population-loss coefficients are one quarter.', 'Both label probabilities and the squared-loss coefficient equal one half, so each weighted coefficient is their product.'),
], requires=['learn-a-rule-from-records'], boxes=['population-risk'])

card('fit-the-observed-sample', 'Fit the records we actually have', 'Learning before privacy', r'''
<p>The school usually does not know the probabilities of all future scores. It does have its training records. So it estimates population risk by averaging the errors on those records:</p>
\[\begin{gathered}\widehat L_D(\boldsymbol\theta)\\=\frac1n\sum_{i=1}^n\ell(\boldsymbol\theta,x_i,y_i).\end{gathered}\]
<p>This is <strong>empirical risk</strong>. The summation sign adds the \(n\) observed losses; division by \(n\) takes their average. The hat marks an estimate from \(D\).</p>
<p>For our three scores \((0,0,1)\),</p>
\[\widehat L_D(\theta)=\frac{2\theta^2+(\theta-1)^2}{6}.\]
<p>The two zeros contribute the same squared error. Dividing by three students and multiplying by the loss's half gives the denominator six.</p>
<p><strong>Empirical risk minimization (ERM) chooses the parameters with the smallest training error:</strong></p>
\[\boldsymbol\theta^\ast\in\arg\min_{\boldsymbol\theta\in\Theta}\widehat L_D(\boldsymbol\theta).\]
<p>Here \(\Theta\) is the set of allowed parameters. The expression \(\arg\min\) returns the minimizing parameters, not the loss value. A fitting rule must choose one if several tie. We assume records were sampled independently from the same population, called <strong>i.i.d.</strong> sampling: one draw does not change another's probabilities.</p>
''', ['L p. 2, Eqs. (2)–(3)'], ['Independent sampling and empirical risk', 'Allowed parameters and ERM'], [
    ('The example empirical risk has denominator six.', 'The three half-squared losses are added and divided by three, yielding two zero-label terms and one unit-label term.'),
    ('Argmin specifies parameters rather than the smallest objective value.', 'The prose distinguishes the returned parameter set from its loss and requires a selection rule if several parameters attain the minimum.'),
], requires=['measure-loss-in-the-population'], boxes=['empirical-risk', 'erm'])

card('solve-the-small-erm-problem', 'Why predicting the average works', 'Learning before privacy', r'''
<p>For squared loss, <strong>the best constant prediction is the average observed score</strong>. Let that average be \(\overline y=\frac1n\sum_i y_i\). We can prove the claim with ordinary algebra.</p>
<p>Split each prediction error into two parts: the distance from \(\theta\) to the average, and the distance from the average to student \(i\). Squaring gives</p>
\[\begin{gathered}
(\theta-y_i)^2=(\theta-\overline y)^2\\
+2(\theta-\overline y)(\overline y-y_i)\\
+(\overline y-y_i)^2.
\end{gathered}\]
<p>When we add the middle terms, they cancel. Their shared factor multiplies</p>
\[\begin{gathered}\sum_i(\overline y-y_i)\\=n\overline y-\sum_i y_i=0.\end{gathered}\]
<p>There are \(n\) copies of the first square. Divide the total by \(2n\), as the average loss requires:</p>
\[\widehat L_D(\theta)=\tfrac12(\theta-\overline y)^2+K_D.\]
<p>The number \(K_D=\frac1{2n}\sum_i(\overline y-y_i)^2\) depends only on the observed scores. Changing \(\theta\) therefore changes only the first square. It is smallest exactly at \(\theta=\overline y\).</p>
<p>Our scores \((0,0,1)\) give \(\theta^\ast=1/3\). Their training loss is \([2/9+4/9]/6=1/9\).</p>
''', ['L p. 2, original squared-loss derivation'], ['Explicit square expansion', 'Mean as the unique constant-regression optimum'], [
    ('Centering each error on the sample mean cancels the middle terms.', 'The full square expansion is shown, and its common cross-term factor multiplies n times the mean minus the label sum, which is zero.'),
    ('The best unconstrained constant prediction is the mean.', 'After division by 2n the sole parameter-dependent term is half a nonnegative square, which reaches zero only at the mean.'),
], requires=['fit-the-observed-sample'])

card('check-generalization-separately', 'A good fit can still predict poorly', 'Learning before privacy', r'''
<p>The training records favored \(1/3\). But future scores are equally likely to be zero or one, so their best constant prediction is \(1/2\). <strong>The best fit to a sample need not be the best predictor for its population.</strong></p>
<p>Its population loss is</p>
\[\begin{gathered}L(1/3)=\tfrac14(1/9+4/9)\\=5/36.\end{gathered}\]
<p>Its training loss was only \(1/9=4/36\). The size of this difference, here \(1/36\), is the <strong>generalization gap</strong>:</p>
\[\bigl|L(\boldsymbol\theta^\ast)-\widehat L_D(\boldsymbol\theta^\ast)\bigr|.\]
<p>The vertical bars take the absolute value. Move the prediction below to compare the two losses.</p>

''' + risk_lab() + r'''

<p><strong>Overfitting</strong> means fitting details of the particular sample that do not carry over to new examples. Testing on a fresh, independent sample helps reveal this difference.</p>
''', ['L p. 2, Eq. (4)'], ['Training versus population performance', 'Generalization gap and test data'], [
    ('The example gap equals one thirty-sixth.', 'Evaluate population loss at the training mean and subtract the previously calculated training loss using a common denominator.'),
    ('The population optimum differs from the training optimum.', 'The previous weighted-mean minimization uses population label weights one half each, yielding one half rather than the sample mean one third.'),
], requires=['solve-the-small-erm-problem'], boxes=['generalization-gap'])

card('regularize-without-assuming-uniqueness', 'Penalize overly large parameters', 'From fitting to private fitting', r'''
<p><strong>Regularization</strong> adds a cost for large parameters. Choose \(\lambda\ge0\) in advance and minimize</p>
\[F_D(\theta)=\widehat L_D(\theta)+\tfrac\lambda2\theta^2.\]
<p>This is \(\ell_2\) regularization. Expanding the training loss gives</p>
\[F_D(\theta)=\tfrac{1+\lambda}{2}\theta^2-\overline y\theta+K,\]
<p>where \(K\) is independent of \(\theta\). Rewrite its other terms as one square:</p>
\[\begin{gathered}
F_D(\theta)\\
=\tfrac{1+\lambda}{2}\left(\theta-\frac{\overline y}{1+\lambda}\right)^2\\+K',\\
K'=K-\frac{\overline y^2}{2(1+\lambda)}.
\end{gathered}\]
<p>Expanding recovers the previous equation; \(K'\) removes the extra constant. The positive square is smallest at \(\theta_\lambda^\ast=\overline y/(1+\lambda)\).</p>
<p>The penalty pulls \(1/3\) toward zero, farther from the population optimum \(1/2\). It need not improve prediction.</p>
<p>These objectives are <strong>convex</strong>: a segment between graph points lies on or above the graph. A constant function is also convex, so convexity alone cannot prove uniqueness. Our positive squared term establishes uniqueness.</p>
''', ['L pp. 2–3'], ['Regularization and its exact optimum', 'Convexity versus uniqueness'], [
    ('The regularized optimum is the sample mean divided by 1+lambda.', 'Collect the quadratic coefficient, display the completed square and its adjusted constant, and minimize the positive squared term.'),
    ('Convexity alone does not prove a unique optimum.', 'The graph-segment definition is followed by a constant-function counterexample.'),
], requires=['check-generalization-separately'])

card('randomized-training-probabilities', 'The fitted model can reveal a record', 'From fitting to private fitting', r'''
<p>Suppose an observer knows that two training scores are zero. Publishing the exact fitted mean \(1/3\) tells them that the third score is one. If the third score had been zero, the mean would have been zero instead. <strong>A model can disclose information even when we publish no training rows.</strong></p>
<p>To reduce this disclosure, training can deliberately use random values. Write the resulting published prediction as \(M(D)\). Repeating training on the same records may now give different answers.</p>
<p>For example, consider whether the answer falls in the interval \(E=[1/4,1/2]\). We write its probability as</p>
\[\Pr[M(D)\in E].\]
<p>A set of possible answers such as \(E\) is called an <strong>event</strong>. In this probability, the dataset stays fixed. Only training's random choices change.</p>
<p>For the exact means above, the event happens with probability one on \((0,0,1)\) and zero on \((0,0,0)\). Adding some randomness may make both answers possible, but that alone is insufficient. We need to limit how much replacing one record can change <em>any</em> observable event's probability.</p>
''', ['L pp. 2–3', 'A p. 2, privacy-definition prerequisite'], ['Fixed input versus algorithm randomness', 'Observable output events'], [
    ('Randomized privacy probabilities do not average over changing training datasets.', 'The prose explicitly fixes D and varies only the algorithm choices across hypothetical reruns.'),
    ('An event compares the same observable condition on both datasets.', 'The interval example is defined as a fixed set of model outputs before introducing a neighboring-data comparison.'),
], requires=['regularize-without-assuming-uniqueness'])

card('state-the-private-training-target', 'What must private training guarantee?', 'From fitting to private fitting', r'''
<p><strong>One person's replacement should have a limited effect on the published model.</strong> Call datasets \(D,D'\) <strong>neighbors</strong>, written \(D\sim D'\), when they have the same size and differ in at most one complete record.</p>
<p>The trainer \(M\) is \((\varepsilon,\delta)\)-differentially private when, for every neighboring pair and every output event \(E\),</p>
\[\begin{gathered}
\Pr[M(D)\in E]\\
\le e^\varepsilon\Pr[M(D')\in E]+\delta.
\end{gathered}\]
<p>Start with the event's probability on \(D'\). Multiply by \(e^\varepsilon\), then add \(\delta\): the probability on \(D\) must stay below that limit. Here \(e\approx2.718\), \(\varepsilon\ge0\), and \(0\le\delta<1\). Smaller parameters demand closer probabilities. Swapping the datasets gives the reverse comparison.</p>
<p>The exact means fail this definition. Our interval event had probabilities one and zero, so the inequality would require \(1\le\delta\). With just one record, publishing the exact mean even publishes that person's score.</p>
<p>This is a statement about probabilities over repeated runs. It does not label particular runs as private or nonprivate. We trust the trainer with the raw records and protect the model it releases.</p>
''', ['L pp. 2–3', 'A p. 2'], ['Exact record-level approximate DP', 'Why exact model fitting can disclose a record'], [
    ('The target controls every model event in both neighboring directions.', 'Both universal quantifiers and ordered-pair symmetry are stated, followed by separate meanings of the multiplicative and additive parameters.'),
    ('Exact fitting separates the two neighboring score datasets completely.', 'The interval event defined on the preceding card contains the mean of (0,0,1) but not that of (0,0,0), requiring the impossible bound 1<=delta; the single-record case also publishes its label.'),
], requires=['randomized-training-probabilities'])

card('understand-gaussian-noise', 'Make nearby answers harder to distinguish', 'From fitting to private fitting', r'''
<p>Our first private trainer will fit a prediction and then add a random number: \(\theta_\lambda^\ast+Z\). The added value \(Z\), called <strong>noise</strong>, is drawn independently of the records. Positive and negative changes should balance, and large changes should be less common.</p>
<p>A <strong>Gaussian</strong>, also called a normal distribution, has this behavior. We write</p>
\[Z\sim\mathcal N(0,\sigma^2),\qquad\sigma>0.\]
<p>The zero is its mean: \(\mathbb E[Z]=0\). Its variance is the average squared noise, \(\mathbb E[Z^2]=\sigma^2\). The <strong>standard deviation</strong> \(\sigma\) measures its size in the same units as the prediction.</p>
<p>Its familiar bell shape is described by the density</p>
\[p(z)=\frac1{\sigma\sqrt{2\pi}}\exp\left(-\frac{z^2}{2\sigma^2}\right).\]
<p>Here \(\exp(u)=e^u\). Squaring \(z\) gives equal heights at opposite values. Larger magnitudes make the exponent more negative and the density smaller. The factor at the front makes the total area one. <strong>An interval's probability is the area under the curve</strong>, not its height at one point.</p>
<p>A larger \(\sigma\) spreads predictions farther. The needed spread depends on how far one replaced record can move the fitted answer.</p>
''', ['A p. 4, Definition 4', 'L pp. 3–4'], ['Gaussian sampling and density', 'Noise mean, variance and standard deviation'], [
    ('The Gaussian distribution treats positive and negative errors symmetrically.', 'Its density depends on z squared, so opposite values have equal density and larger magnitudes have smaller density.'),
    ('Standard deviation describes the noise scale rather than its variance.', 'Variance is the expected squared distance from the zero mean, and standard deviation is explicitly its square root.'),
], requires=['state-the-private-training-target'])

card('calibrate-output-perturbation', 'How much output noise is enough?', 'From fitting to private fitting', r'''
<p>We found the regularized prediction \(\theta_\lambda^\ast=\overline y/(1+\lambda)\). How far can one replacement move it? Replace score \(y_j\) by \(y_j'\). All other scores cancel in the difference:</p>
\[\begin{gathered}
|\theta_\lambda^\ast(D)-\theta_\lambda^\ast(D')|\\
=\frac{|y_j-y_j'|}{n(1+\lambda)}\le\frac1{n(1+\lambda)}.
\end{gathered}\]
<p>Scores lie in \([0,1]\), so the remaining difference is at most one. Replacing zero by one reaches the bound. This largest change is the answer's <strong>sensitivity</strong>, denoted \(\Delta\).</p>
<p>The Gaussian mechanism theorem tells us how to convert this bound into noise. For \(0<\varepsilon\le1\) and \(0<\delta<1\), publish</p>
\[\begin{gathered}
\widetilde\theta=\theta_\lambda^\ast+Z,\\ Z\sim\mathcal N(0,\sigma^2),\\
\sigma=\frac\Delta\varepsilon\sqrt{2\ln(1.25/\delta)}.
\end{gathered}\]
<p>The theorem guarantees \((\varepsilon,\delta)\)-DP. We use its supplied constant and our proved sensitivity. The natural logarithm \(\ln(a)\) is the exponent satisfying \(e^{\ln(a)}=a\).</p>
<p>This is <strong>output perturbation: fit first, then add calibrated noise</strong>. With a larger model, the difficult part can be bounding how much its fitted parameters move.</p>
''', ['L p. 3', 'A p. 4, Gaussian mechanism theorem'], ['Output sensitivity for regularized ERM', 'Calibrated output perturbation'], [
    ('The fitted scalar has sensitivity 1/[n(1+lambda)].', 'The difference of two sample means cancels all unchanged labels; the remaining label difference is bounded by one and can equal one.'),
    ('The output release meets approximate DP.', 'Substitute the proved sensitivity into the supplied Gaussian theorem while stating its epsilon and delta conditions and the actual released quantity.'),
], requires=['understand-gaussian-noise'])

card('derive-a-derivative-from-a-change', 'Which way should the prediction move?', 'Understanding optimization steps', r'''
<p>Larger models often improve their parameters a little at a time. To choose a direction, ask: <strong>if we change a parameter slightly, does the error go up or down?</strong></p>
<p>For a fixed score \(y\), increase \(\theta\) by a small number \(h\). Expand the new squared loss and subtract the old one:</p>
\[\begin{gathered}
\ell(\theta+h,x,y)-\ell(\theta,x,y)\\
=\tfrac12\bigl[2h(\theta-y)+h^2\bigr]\\
=h(\theta-y)+\tfrac12h^2.
\end{gathered}\]
<p>Dividing by nonzero \(h\) gives loss change per unit prediction change: \((\theta-y)+h/2\). As \(h\) approaches zero, the last term disappears. The remaining rate is the <strong>derivative</strong>:</p>
\[\frac{\partial\ell}{\partial\theta}=\theta-y.\]
<p>Above the score, the rate is positive: increasing the prediction worsens loss, so decreasing helps. Below the score, the rate is negative and increasing helps.</p>
<p>The derivative of a finite sum is the sum of its derivatives. So for the average training loss,</p>
\[\begin{gathered}\frac{\partial\widehat L_D}{\partial\theta}\\=\frac1n\sum_i(\theta-y_i)=\theta-\overline y.\end{gathered}\]

''', ['L pp. 3–4, calculus prerequisite'], ['Derivative from a difference quotient', 'Derivative of an empirical average'], [
    ('The squared-loss derivative is theta minus y.', 'Expand the changed square, subtract the original loss, divide by the nonzero increment and let the remaining h/2 term vanish.'),
    ('The empirical derivative is theta minus the sample mean.', 'Apply the finite-sum derivative rule to the n terms theta-y_i and divide their sum by n.'),
], requires=['calibrate-output-perturbation'])

card('choose-a-descent-step', 'Move a little toward a better fit', 'Understanding optimization steps', r'''
<p>The rate of change is \(g=\theta-\overline y\). If it is positive, lower the prediction; if negative, raise it. <strong>Gradient descent does both by subtracting a multiple of \(g\):</strong></p>
\[\theta_{\mathrm{next}}=\theta-\eta g.\]
<p>The <strong>learning rate</strong> \(\eta\ge0\) chooses the step size. Moving in a helpful direction is not enough if the step is too large. For our model, substitute \(g\) to see the new distance from the best prediction:</p>
\[\begin{gathered}
\theta_{\mathrm{next}}-\overline y\\
=\theta-\eta(\theta-\overline y)-\overline y\\
=(1-\eta)(\theta-\overline y).
\end{gathered}\]
<p>When \(0<\eta<2\), the multiplier has absolute value below one, so the distance shrinks. The loss is half this squared distance plus a constant, so it also falls unless we are already at the best prediction.</p>

''' + descent_lab() + r'''

<p>In this particular model, \(\eta=1\) reaches the mean in one step. Above two, each step increases the distance instead.</p>
''', ['L pp. 3–4, original exact descent example'], ['Learning rate and gradient-descent update', 'Exact decrease condition'], [
    ('The error contracts when the learning rate lies between zero and two.', 'The displayed substitution factors the next error as 1-eta times the old error; this factor has absolute value below one in that interval.'),
    ('Contracting the error reduces this training loss.', 'The proved objective is a positive multiple of the squared error plus a parameter-independent constant.'),
], requires=['derive-a-derivative-from-a-change'])

card('read-a-vector-gradient', 'Give each parameter its own direction', 'Understanding optimization steps', r'''
<p>Suppose the prediction also uses study time \(x\): \(f_{\boldsymbol\theta}(x)=\theta_1+\theta_2x\). There are now two adjustable parameters. We measure how each changes the loss while holding the other fixed.</p>
<p>These rates are <strong>partial derivatives</strong>. Their list is the <strong>gradient</strong>:</p>
\[\begin{gathered}\mathbf g=\nabla_{\boldsymbol\theta}\ell\\=\left(\frac{\partial\ell}{\partial\theta_1},\ldots,\frac{\partial\ell}{\partial\theta_d}\right).\end{gathered}\]
<p>For a differentiable loss, a small movement \(\mathbf h\) changes loss approximately by \(\sum_jg_jh_j\): each parameter's rate times its movement, added together. Choosing \(h_j=-\eta g_j\) gives \(-\eta\sum_jg_j^2\). This is negative for \(\eta>0\) unless every rate is zero, explaining why a sufficiently small step helps.</p>
<p>We will need the gradient's length. The Euclidean <strong>norm</strong> applies the Pythagorean rule to its coordinates:</p>
\[\|\mathbf g\|_2=\sqrt{g_1^2+\cdots+g_d^2}.\]
<p>At step \(t\), student \(i\) contributes \(\mathbf g_i=\nabla\ell(\boldsymbol\theta_t,x_i,y_i)\). Differentiating the average loss gives</p>
\[\nabla\widehat L_D(\boldsymbol\theta_t)=\frac1n\sum_i\mathbf g_i.\]
<p><strong>The model's update direction is an average of individual students' contributions.</strong> That is the quantity we will protect.</p>
''', ['L pp. 3–4'], ['Partial derivatives, gradients and Euclidean norm', 'Gradient of a finite average'], [
    ('A negative-gradient movement predicts a decrease to first order.', 'Substitute each movement -eta g_j into the explicitly explained slope-times-movement sum, giving a negative sum of squares.'),
    ('The full gradient is the average of individual gradients.', 'Apply the previously stated finite-sum derivative rule separately to each parameter coordinate.'),
], requires=['choose-a-descent-step'])

card('perturb-the-objective-in-a-checkable-toy', 'Add randomness before finding the best fit', 'Three locations for noise', r'''
<p><strong>Objective perturbation adds randomness to the function we minimize.</strong> The lecture adds \(\mathbf b^\top\boldsymbol\theta=\sum_jb_j\theta_j\): multiply each parameter by a random coefficient and add. The transpose \(\top\) turns the coefficient column into a row for this product.</p>
<p>For our scalar model, draw \(b\) independently of the records, then minimize \(F_D(\theta)+b\theta\). Its derivative is \((1+\lambda)\theta-\overline y+b\). Set it to zero and rearrange:</p>
\[\begin{gathered}
(1+\lambda)\widetilde\theta=\overline y-b,\\
\widetilde\theta=\theta_\lambda^\ast-\frac b{1+\lambda}.
\end{gathered}\]
<p>The coefficient of the squared term remains positive, so this is the unique minimum. Choose the coefficient noise as</p>
\[\begin{gathered}
b\sim\mathcal N(0,s^2),\\
s=\frac1{n\varepsilon}\sqrt{2\ln(1.25/\delta)}.
\end{gathered}\]
<p>Changing a Gaussian's sign leaves its distribution unchanged. Dividing by \(1+\lambda\) divides its standard deviation by that amount. Our fitted output therefore has exactly the noise scale already proved private, for the same \(\varepsilon,\delta\) conditions. This calculation establishes privacy for this quadratic; a different objective needs its own argument.</p>
''', ['L p. 3, explicit quadratic specialization', 'CMS, scope correction'], ['Meaning of a random linear objective term', 'Exact Gaussian objective perturbation for a quadratic'], [
    ('The perturbed optimizer equals the regularized mean plus scaled coefficient noise.', 'Using the lecture coefficient b directly, the derivative equation is solved by division by positive 1+lambda; the retained positive quadratic coefficient establishes the unique minimum.'),
    ('The chosen coefficient distribution gives the previously calibrated private output law.', 'Gaussian symmetry and scaling give standard deviation s/(1+lambda); the defined s includes 1/n and reproduces the proved output calibration.'),
], requires=['read-a-vector-gradient'])

card('project-onto-allowed-parameters', 'Keep an update inside the allowed range', 'Three locations for noise', r'''
<p>A noisy score prediction might be \(1.2\), although scores lie in \([0,1]\). We can replace it by \(1\). Similarly, replace \(-0.3\) by \(0\), and leave an in-range prediction unchanged. <strong>We choose the closest allowed value.</strong></p>
<p>This operation is called <strong>projection</strong>. For an allowed parameter set \(\Theta\) and a proposed vector \(\mathbf v\), write</p>
\[\begin{gathered}\Pi_\Theta(\mathbf v)\\=\arg\min_{\boldsymbol\theta\in\Theta}\|\boldsymbol\theta-\mathbf v\|_2.\end{gathered}\]
<p>The norm measures distance from the proposal. We minimize that distance, rather than refit the model to the data.</p>
<p>For some sets, a closest point does not exist or several points tie. We therefore assume that \(\Theta\) is nonempty, closed, and convex. These mean that it contains at least one point, includes its boundary points, and contains the whole segment between any two allowed points. A standard geometric result then guarantees one closest point.</p>
<p>The interval \([0,1]\) meets all three conditions. The lecture uses projection; these assumptions make that operation well defined. Projection enforces the parameter restriction. We still need properly calibrated random noise to establish privacy.</p>
''', ['L p. 4, Algorithm 1 prerequisite'], ['Projection onto an allowed set', 'Closed convex sets versus convex functions'], [
    ('Projection enforces the public constraint by a nearest-point choice.', 'The displayed minimization specifies Euclidean distance, and three interval cases show exactly which value is selected.'),
    ('Projection alone is not a privacy mechanism.', 'It only restricts the proposed output to a public set; no randomization or neighboring-record sensitivity argument has yet been supplied.'),
], requires=['perturb-the-objective-in-a-checkable-toy'])

card('project-a-noisy-gradient-step', 'Add noise to each update direction', 'Three locations for noise', r'''
<p><strong>Gradient perturbation adds noise during training.</strong> Begin at a parameter \(\boldsymbol\theta_0\) chosen independently of protected records. Choose a public learning rate \(\eta\), number of steps \(T\), and noise scale \(\sigma\).</p>
<section class="statement"><h2>Algorithm 1 · Private Projected Gradient Descent</h2>
<p>At each step \(t=0,\ldots,T-1\), calculate</p>
\[\begin{gathered}
\mathbf g_t=\frac1n\sum_i\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\
\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\mathbf v_t=\boldsymbol\theta_t-\eta(\mathbf g_t+\mathbf Z_t),\\
\boldsymbol\theta_{t+1}=\Pi_\Theta(\mathbf v_t).
\end{gathered}\]
<p>Publish \(\boldsymbol\theta_T\) after the last step.</p></section>
<p>The first line averages every student's gradient. The second draws fresh noise. Here \(\mathbf0\) is a vector of zeros and \(\mathbf I_d\) is the identity matrix: a square grid with ones on its diagonal and zeros elsewhere. This notation means independent Gaussian noise in each coordinate, each with variance \(\sigma^2\).</p>
<p>The third line moves along the noisy direction; the last brings the proposal back into the allowed set. Fresh noise is independent across steps. To make the algorithm private, we must still find a valid gradient sensitivity, choose \(\sigma\) from it, and account for all \(T\) steps.</p>
''', ['L p. 4, Algorithm 1'], ['Full projected-gradient algorithm', 'Multivariate independent Gaussian noise'], [
    ('The displayed procedure averages gradients, adds noise, updates and projects in the lecture order.', 'All four operations are shown with their locally defined vectors and a data-independent initializer.'),
    ('The procedure is not certified private by the mere appearance of noise.', 'The text explicitly leaves calibration contingent on a valid raw-gradient sensitivity bound and distinguishes the later clipped variant.'),
], requires=['project-onto-allowed-parameters'], boxes=['projected-gd'])

card('bound-record-influence-not-just-curvature', 'Bound the effect of replacing a record', 'Bounding one update', r'''
<p>To choose noise, we need to bound the effect of replacing a record. This is different from asking whether small parameter adjustments behave gently.</p>
<p>Our gradient is \(g(\theta,y)=\theta-y\). Keep the student's score fixed and change the prediction:</p>
\[\begin{gathered}|g(\theta,y)-g(\theta',y)|\\=|\theta-\theta'|.\end{gathered}\]
<p>The gradient changes by exactly the parameter change. A bound on this rate is called <strong>smoothness</strong>.</p>
<p>Now make the comparison privacy needs: hold \(\theta=0\) fixed and replace the score. The gradient is \(-y\). If scores were unbounded, a replacement could change it arbitrarily far, despite the smoothness above. Our restriction to scores in \([0,1]\) was a separate assumption.</p>
<p>Convexity is another separate property. The function \(-\theta^2\) is not convex, but its derivative \(-2\theta\) still changes at a bounded rate.</p>
<p>For complicated models, a useful record bound can be hard to prove. <strong>We can enforce one ourselves: shorten each gradient if it is too long.</strong> This bounds every student's contribution, whatever the current model happens to be.</p>
''', ['L pp. 4–5, source clarification'], ['Parameter smoothness versus record influence', 'Reason for enforcing bounded contributions'], [
    ('Smoothness in the parameter does not imply bounded gradients across records.', 'The explicit theta-y example has unit gradient-change rate in theta but unbounded magnitude at theta=0 if labels are unrestricted.'),
    ('Clipping addresses the privacy comparison that is actually needed.', 'The next operation bounds each record contribution at every fixed current parameter, independently of whether optimization has a unique minimum.'),
], requires=['project-a-noisy-gradient-step'])

card('clip-each-gradient-before-averaging', 'Limit how much each student contributes', 'Bounding one update', r'''
<p>Choose a public limit \(C>0\). <strong>Gradient clipping leaves a short gradient alone and shortens a long one to length \(C\).</strong> For student \(i\), the clipped gradient is</p>
\[\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}}.\]
<p>For a short enough gradient, the denominator is \(C\), which cancels. Otherwise, multiplying every coordinate by \(C/\|\mathbf g_i\|_2\) preserves direction and makes the length exactly \(C\).</p>

''' + clipping_lab() + r'''

<p>At \(C=2\), the two original gradients average to \((3,1)\). Their clipped versions average to \((1,1)\). The coordinate ratio changes from three to one, so the average points in a different direction. Clipping bounds influence, but it can also change the direction training would otherwise choose.</p>
''', ['L p. 5, gradient-clipping figure'], ['Individual norm clipping', 'How clipping changes an average direction'], [
    ('Clipping guarantees every output gradient has norm at most C.', 'The two maximum-denominator cases are evaluated, using the fact that multiplying every coordinate by a positive factor multiplies Euclidean length by that factor.'),
    ('Clipping can change the mean direction rather than merely its length.', 'The numerical pair gives original mean (3,1) and clipped mean (1,1), whose coordinate ratios differ.'),
], requires=['bound-record-influence-not-just-curvature'])

card('prove-the-clipped-mean-sensitivity', 'Bound one replacement’s effect on the average', 'Bounding one update', r'''
<p>Average the clipped gradients of \(m\) students. These students form a <strong>batch</strong>; using everyone means \(m=n\). At one fixed model parameter, the average is</p>
\[\overline{\mathbf g}(D)=\frac1m\sum_{i=1}^m\mathbf g_i^{\mathrm c}.\]
<p>Replace student \(j\)'s record. The other students still have the same records and the same model, so their gradients are unchanged. Subtracting the averages leaves only</p>
\[\overline{\mathbf g}(D)-\overline{\mathbf g}(D')=\frac{\mathbf g_j^{\mathrm c}-\mathbf g_j^{\mathrm c\prime}}m.\]
<p>The prime marks the replacement's gradient. <strong>The old and new gradients each have length at most \(C\).</strong> They could point in opposite directions, giving a distance of \(2C\). Formally, the triangle inequality bounds a difference's length by the sum of the two lengths:</p>
\[\begin{gathered}
\|\overline{\mathbf g}(D)-\overline{\mathbf g}(D')\|_2\\
\le\frac{\|\mathbf g_j^{\mathrm c}\|_2+\|\mathbf g_j^{\mathrm c\prime}\|_2}{m}\\
\le\frac{2C}{m}.
\end{gathered}\]
<p>Averaging divides that possible change by \(m\). This proves the sensitivity bound used to choose the noise.</p>
''', ['L p. 6, sensitivity calculation'], ['Cancellation of unchanged contributions', 'Replacement sensitivity 2C/m'], [
    ('Only the replaced record survives in the difference of averages.', 'Both datasets are evaluated at one fixed parameter, so every unchanged record produces the same summand on each side.'),
    ('The average has Euclidean sensitivity at most 2C/m.', 'Apply the stated triangle inequality to the remaining vector difference, insert the two clipping bounds and divide by m.'),
], requires=['clip-each-gradient-before-averaging'])

card('do-not-clip-only-the-average', 'Clip each gradient before taking the average', 'Bounding one update', r'''
<p>Could we save work by averaging first and clipping only the result? <strong>That loses the factor of \(m\) in our sensitivity bound.</strong> One large individual contribution can move the entire average.</p>
<p>Suppose \(m-1\) scalar gradients are zero. The remaining gradient is \(-mC\) on one dataset and \(mC\) after a replacement. Averaging first gives</p>
\[\frac{-mC}{m}=-C,\qquad\frac{mC}{m}=C.\]
<p>Both averages are already within the clipping limit. Clipping them changes nothing, yet one replaced record moved the output by \(2C\).</p>
<p>Now reverse the order. Clip the changed student's gradient first, turning it into \(-C\) or \(C\). The unchanged gradients remain zero. After averaging, the difference is only</p>
\[\left|\frac{-C}{m}-\frac C m\right|=\frac{2C}{m}.\]
<p>The smaller bound works because each person's contribution was limited before combining records. Clipping the final average imposes a different bound and would require more noise.</p>
''', ['L pp. 5–6, original clipping-order counterexample'], ['Individual versus aggregate clipping', 'Explicit sensitivity counterexample'], [
    ('Clipping only the average permits sensitivity 2C.', 'A single raw gradient changing from -mC to mC produces averages -C and C, both unchanged by aggregate clipping.'),
    ('Clipping each contribution first restores the division by m.', 'The changed contribution is limited to -C or C before averaging, so the two final means differ by 2C/m.'),
], requires=['prove-the-clipped-mean-sensitivity'])

card('calibrate-noise-on-the-average', 'Choose noise for the average, not the sum', 'Bounding one update', r'''
<p>Our clipped average has sensitivity at most \(2C/m\). <strong>Put that bound into the Gaussian mechanism formula</strong> to protect one batch calculation:</p>
\[\begin{gathered}
\widetilde{\mathbf g}=\overline{\mathbf g}+\mathbf Z,\\
\mathbf Z\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\sigma=\frac{2C}{m\varepsilon_b}\sqrt{2\ln(1.25/\delta_b)}.
\end{gathered}\]
<p>The theorem requires \(0<\varepsilon_b\le1\) and \(0<\delta_b<1\). Subscript \(b\) means this is the batch guarantee; the lecture writes simply \(\varepsilon,\delta\). Each coordinate receives independent noise with standard deviation \(\sigma\) and variance \(\sigma^2\).</p>
<p>Some implementations add noise before dividing by the batch size:</p>
\[\widetilde{\mathbf g}=\frac{\sum_i\mathbf g_i^{\mathrm c}+\mathbf W}{m}.\]
<p>To get the same answer distribution, the sum noise must be \(\mathbf W=m\mathbf Z\). Its standard deviation is therefore \(\tau=m\sigma\). Multiplying by \(m\) multiplies distances by \(m\) and squared distances by \(m^2\); division restores variance \(\tau^2/m^2\).</p>
<p>If a <strong>noise multiplier</strong> is defined as \(\nu=\tau/C\), the equivalent average-noise standard deviation is \(\nu C/m\). Always check which quantity receives the noise before using its scale.</p>
''', ['L p. 6', 'A p. 4, vector Gaussian theorem'], ['Gaussian calibration for a clipped mean', 'Sum/mean and noise multiplier conventions'], [
    ('The specified vector release is private for a fixed batch and parameter.', 'Use the supplied Gaussian theorem with the proved Euclidean sensitivity 2C/m, locally specified epsilon/delta ranges and independent coordinate noise.'),
    ('Equivalent sum noise has m times the standard deviation.', 'Set W=mZ and divide the entire noisy sum by m; ordinary distances scale linearly and their squares scale quadratically.'),
], requires=['do-not-clip-only-the-average'])

card('condition-on-the-training-history', 'What if earlier updates changed the model?', 'Bounding one update', r'''
<p>Our cancellation proof compared gradients at the same model parameter. But training on neighboring datasets can reach different parameters. How can we still use the bound?</p>
<p><strong>For the next-step comparison, specify the same earlier outputs in both cases.</strong> The initializer and all earlier noisy directions are called the <strong>history</strong>. Conditioning on a history means asking what happens next given those particular earlier results.</p>
<p>For example, specifying \(\boldsymbol\theta_0\) and the first noisy direction \(\widetilde{\mathbf g}_0\) determines</p>
\[\boldsymbol\theta_1=\Pi_\Theta(\boldsymbol\theta_0-\eta\widetilde{\mathbf g}_0).\]
<p>The same earlier results give the same current parameter, whether we now use \(D\) or \(D'\). Unchanged students therefore produce the same gradients. Only the replacement's contribution differs, restoring the \(2C/m\) bound. This works after every possible fixed history.</p>
<p>We are not claiming that actual runs have the same histories or give them equal probabilities. The <strong>adaptive composition theorem</strong> handles those differences. It permits later calculations to depend on earlier private outputs, provided the next-step privacy guarantee holds after each specified history.</p>
''', ['L pp. 4, 6', 'A pp. 2, 6, adaptive composition premise'], ['Conditioning on an output history', 'Why unchanged gradients cancel during adaptive training'], [
    ('The sensitivity proof applies after any common specified history.', 'Data-independent initialization and the same prior noisy directions determine one current parameter, making unchanged records produce identical gradients.'),
    ('Conditioning is a proof requirement rather than equality of actual runs.', 'The prose explicitly allows different history probabilities while checking the next mechanism for each specified common history.'),
], requires=['calibrate-noise-on-the-average'])

card('preserve-privacy-through-an-update', 'A private direction gives a private update', 'Bounding one update', r'''
<p>Once a noisy gradient is private, updating the model needs no additional access to the records. <strong>Computing from a private result preserves its guarantee.</strong> This property is called <strong>post-processing</strong>.</p>
<p>To see why, fix the earlier history and call the noisy-gradient mechanism \(M\). The update is the fixed function \(U(\mathbf v)=\boldsymbol\theta_t-\eta\mathbf v\). Suppose an observer checks whether the new parameter lies in a set \(E\). That happens exactly when the noisy direction lies in</p>
\[G_E=\{\mathbf v:U(\mathbf v)\in E\}.\]
<p>The set \(G_E\) lists all directions producing that observation. It is the same for both neighboring datasets. Apply direction privacy to this set:</p>
\[\begin{gathered}
\Pr[U(M(D))\in E]\\=\Pr[M(D)\in G_E]\\
\le e^{\varepsilon_b}\Pr[M(D')\in G_E]\\+\delta_b.
\end{gathered}\]
<p>The last probability is exactly the neighboring update's probability of entering \(E\), which proves the claim. Adding public projection to \(U\) gives the same proof.</p>
<p>A random initializer may also join the history when it is independent of protected records. Checking an additional raw training loss, however, reads new private information and needs separate accounting.</p>
''', ['L p. 4', 'A p. 2, post-processing'], ['Post-processing proved by corresponding events', 'Privacy of updates and projection'], [
    ('A parameter-update event inherits the noisy-gradient event inequality.', 'Define the exact set of directions mapped into that event, substitute it into the gradient guarantee and identify the same set on the neighboring dataset.'),
    ('Public projection preserves this argument.', 'It can be included in the same fixed map U; the corresponding direction set remains the same for both neighboring inputs.'),
], requires=['condition-on-the-training-history'])

card('choose-a-uniform-minibatch', 'Use a small random group at each step', 'From gradient descent to DP-SGD', r'''
<p>Reading all \(n\) students at every update can be expensive. <strong>Stochastic gradient descent uses a smaller random batch to estimate the update direction.</strong></p>
<p>Our version chooses exactly \(m\) distinct indices. Every possible size-\(m\) subset has the same chance. For \(n=4,m=2\), the choices are</p>
\[\begin{gathered}
\{1,2\},\ \{1,3\},\ \{1,4\},\\
\{2,3\},\ \{2,4\},\ \{3,4\}.
\end{gathered}\]
<p>Each has probability \(1/6\). Student one appears in three choices, so their chance of inclusion is \(3/6=1/2=m/n\).</p>
<p>Generally, uniform sampling gives every student the same inclusion probability. The batch includes \(m\) of the \(n\) students, so that probability is \(\rho=m/n\). We call \(\rho\) the <strong>sampling rate</strong>.</p>
<p>No index repeats within a batch: this is sampling <strong>without replacement</strong>. At the next update, we independently draw a new batch, so a student may be chosen again. This exact sampling rule will matter both for the quality of our gradient estimate and for the privacy guarantee.</p>
''', ['L pp. 5–6, Algorithm 2 sampler'], ['Uniform fixed-size sampling', 'Inclusion probability and repeated sampling'], [
    ('Every record is included with probability m/n.', 'The six-batch example counts occurrences explicitly; the general symmetry argument uses equal inclusion rates and exactly m inclusions per batch.'),
    ('Within-batch nonreplacement does not prevent later reuse.', 'The chapter distinguishes one subset, which has no duplicates, from fresh independently selected subsets at successive steps.'),
], requires=['preserve-privacy-through-an-update'])

card('estimate-a-gradient-with-a-random-batch', 'Does a random batch favor particular students?', 'From gradient descent to DP-SGD', r'''
<p>We can now show that <strong>the batch average equals the full average in expectation</strong>. Keep the current model and each contribution \(\mathbf v_i\) fixed; only the chosen set \(S\) is random.</p>
<p>Let \(I_i=1\) when student \(i\) is chosen, and \(I_i=0\) otherwise. This <strong>indicator</strong> lets us write the sampled sum as</p>
\[\frac1m\sum_{i\in S}\mathbf v_i=\frac1m\sum_{i=1}^n I_i\mathbf v_i.\]
<p>Multiplying by zero removes an unchosen contribution. Since inclusion has probability \(m/n\), the indicator's average value is \(\mathbb E[I_i]=m/n\).</p>
<p>The expectation of a sum is the sum of its expectations. This is <strong>linearity of expectation</strong>: distribute each batch's probability across its terms, then add by student. Hence</p>
\[\begin{gathered}
\mathbb E\!\left[\frac1m\sum_{i\in S}\mathbf v_i\right]\\
=\frac1m\sum_i\mathbb E[I_i]\mathbf v_i\\
=\frac1n\sum_i\mathbf v_i.
\end{gathered}\]
<p>This makes the estimate <strong>unbiased</strong>. We did not need independent indicators. When \(\mathbf v_i\) are clipped gradients, the result estimates their clipped average; clipping itself may still have changed the original direction.</p>
''', ['L pp. 5–6, minibatch prerequisite'], ['Indicators and linearity of expectation', 'Expected clipped-batch gradient'], [
    ('A sampled sum equals a full sum with indicator multipliers.', 'Each indicator is explicitly zero or one, removing exactly the records absent from the sample.'),
    ('The expected batch average is the full contribution average.', 'Compute each indicator expectation as m/n, explain linearity through the shared probability-weighted sum, and cancel m in the resulting expression.'),
], requires=['choose-a-uniform-minibatch'])

card('put-the-dpsgd-steps-together', 'DP-SGD: sample, clip, average, add noise', 'From gradient descent to DP-SGD', r'''
<p><strong>DP-SGD combines our small random batches with bounded individual contributions and calibrated noise.</strong> Choose public batch size \(m\), clipping limit \(C\), learning rate \(\eta\), and step count \(T\). Start from parameters chosen independently of protected records.</p>
<section class="statement"><h2>Algorithm 2 · DP-SGD</h2>
<p>At step \(t=0,\ldots,T-1\), choose a fresh uniform size-\(m\) batch \(S_t\). For every \(i\in S_t\), calculate the gradient and clip it:</p>
\[\begin{gathered}
\mathbf g_i=\nabla\ell(\boldsymbol\theta_t,x_i,y_i),\\
\mathbf g_i^{\mathrm c}=\frac{C\mathbf g_i}{\max\{C,\|\mathbf g_i\|_2\}}.
\end{gathered}\]
<p>Average them, draw fresh independent noise, and update:</p>
\[\begin{gathered}
\overline{\mathbf g}_t=\frac1m\sum_{i\in S_t}\mathbf g_i^{\mathrm c},\\
\mathbf Z_t\sim\mathcal N(\mathbf0,\sigma^2\mathbf I_d),\\
\boldsymbol\theta_{t+1}=\boldsymbol\theta_t-\eta(\overline{\mathbf g}_t+\mathbf Z_t).
\end{gathered}\]
<p>After the last step, publish \(\boldsymbol\theta_T\).</p></section>
<p>The lecture writes \(S\) for our \(S_t\) and replaces \(\mathbf g_i\) with its clipped value; we keep separate notation to show the order. Batch indices and individual gradients stay internal. Algorithm 2 has no projection step. Its final privacy budget must account for all \(T\) updates.</p>
''', ['L p. 6, Algorithm 2'], ['Complete DP-SGD procedure', 'Internal values and released model'], [
    ('The algorithm uses the mechanism previously analyzed component by component.', 'The equations place individual clipping before averaging, add independent coordinate noise to that average and perform the parameter update.'),
    ('The final model requires a sequence-level privacy analysis.', 'It depends on all T data accesses even though individual gradients and batch identities are not released.'),
], requires=['estimate-a-gradient-with-a-random-batch'], boxes=['dpsgd'])

card('work-through-one-noisy-update', 'Follow one student batch through the calculation', 'From gradient descent to DP-SGD', r'''
<p>Return to scores \((0,0,1)\). Suppose we choose students one and three while the current prediction is \(\theta_t=0.8\). Their gradients \(\theta_t-y_i\) are \(0.8\) and \(-0.2\).</p>
<p>Clip each at \(C=0.5\). They become \(0.5\) and \(-0.2\), whose average is \((0.5-0.2)/2=0.15\). Add a noise value \(z=0.1\), then update with learning rate \(\eta=0.4\):</p>
\[\begin{gathered}\theta_{t+1}\\=0.8-0.4(0.15+0.1)\\=0.7.\end{gathered}\]

''' + update_lab() + r'''

<p><strong>The noise changes the direction used for the update.</strong> The slider lets you examine particular values; actual training draws them from the calibrated Gaussian distribution. Privacy concerns the probabilities of all possible outputs on neighboring datasets, so one displayed update is an arithmetic example, not a privacy test.</p>
''', ['L p. 6, original worked Algorithm 2 instance'], ['Explicit sampling-to-update calculation', 'Noise realization versus output distribution'], [
    ('The default update equals 0.7.', 'The prose calculates each derivative, clips it separately, averages the results, adds the selected noise, scales by the learning rate and subtracts from the current parameter.'),
    ('The slider is an arithmetic demonstration rather than a privacy test.', 'It selects one possible noise realization, whereas the previously stated definition compares full event probabilities for all neighboring inputs.'),
], requires=['put-the-dpsgd-steps-together'])

card('compose-the-conditional-releases', 'Many private steps still need one total budget', 'Accounting for the full run', r'''
<p><strong>The final model reflects every update.</strong> We must account for the whole run, including students who appear in several batches.</p>
<p>The batch guarantee \((\varepsilon_b,\delta_b)\) holds after any specified earlier history. It also bounds a random-batch step. For fixed chosen indices, neighboring datasets give identical or neighboring batches. Averaging their privacy inequalities over the sampling probabilities preserves the guarantee.</p>
<section class="statement"><h2>Basic composition</h2>
<p>The adaptive composition theorem adds the privacy parameters of successive steps. For \(T\) steps, each with the guarantee above, their complete output sequence is</p>
\[(T\varepsilon_b,\ T\delta_b)\text{-DP}.\]</section>
<p>The final model is computed from this sequence and an independent initializer. Post-processing gives it the same guarantee.</p>
<p>For \(1000\) steps with \(\varepsilon_b=0.5\) and \(\delta_b=10^{-6}\), this bound is \((500,0.001)\)-DP. The multiplier \(e^{500}\) allows enormous probability differences. Smaller per-step budgets need more noise. A stronger composition theorem can improve the bound without changing training.</p>
''', ['L p. 6', 'A p. 2, Theorem 1'], ['Adaptive basic composition', 'Private internal sequence implies private final model'], [
    ('The unsampled batch guarantee also bounds the random-batch step.', 'For every fixed index set, neighboring full datasets induce equal or replacement-neighbor batches; averaging the same inequality over data-independent set probabilities preserves its parameters.'),
    ('The final model inherits the composed sequence guarantee.', 'The supplied theorem sums the conditional step parameters, and the final parameter is a fixed computation from that private sequence and independent initialization.'),
], requires=['work-through-one-noisy-update'])

card('retain-both-advanced-composition-terms', 'Get a tighter bound for repeated updates', 'Accounting for the full run', r'''
<p><strong>Advanced composition can give a smaller total \(\varepsilon\)</strong>, in exchange for an additional allowance \(\delta_a\). We use the theorem supplied in the earlier lectures, rather than prove it here.</p>
<p>For \(T\) adaptive steps that each satisfy \((\varepsilon_b,\delta_b)\)-DP after every fixed history, take \(\varepsilon_b>0\) and \(0<\delta_a<1\). The theorem gives</p>
\[\begin{gathered}
\varepsilon_{\mathrm{adv}}
=\varepsilon_b\sqrt{2T\ln(1/\delta_a)}\\
\quad+T\varepsilon_b\frac{e^{\varepsilon_b}-1}{e^{\varepsilon_b}+1},\\
\delta_{\mathrm{adv}}=T\delta_b+\delta_a.
\end{gathered}\]
<p>Our earlier history argument establishes the required next-step guarantee. The updates themselves need not be independent.</p>
<p>The first term grows with \(\sqrt T\), but the second grows with \(T\). We must keep both. The extra \(\delta_a\) must also be added, and the final \(\delta_{\mathrm{adv}}\) should be below one to be useful.</p>
<p>We can compare this with basic composition at the same total \(\delta\): increasing an allowed \(\delta\) only weakens its inequality, so the basic bound remains valid there. Choose the smaller certified \(\varepsilon\). Neither calculation has yet used the chance that a student is absent from a random batch.</p>
''', ['L p. 6, corrected shorthand', 'A p. 6, Theorem 3'], ['Full adaptive advanced-composition bound', 'Comparing guarantees at the same delta'], [
    ('The supplied theorem can be applied to the adaptive training sequence.', 'The earlier common-history argument verifies exactly the theorem’s conditional per-step premise.'),
    ('Neither the linear accumulation term nor extra additive allowance can be dropped.', 'Both are retained in the exact displayed theorem, and the text identifies their different dependence on step count.'),
], requires=['compose-the-conditional-releases'])

card('separate-included-and-excluded-batches', 'A student often misses an update entirely', 'Why hidden sampling helps', r'''
<p><strong>If the changed student's record is not selected, that update sees identical data.</strong> This is why random sampling can improve privacy.</p>
<p>Fix the earlier history, neighbors differing at student \(j\), and an output event \(E\). With batch size \(m<n\), the student is selected with probability \(\rho=m/n\).</p>
<p>First consider only runs that exclude \(j\). Let \(p_0\) be the chance of observing \(E\) within these runs. This is a <strong>conditional probability</strong>: a probability after restricting attention to a stated case. Both datasets share \(p_0\), because all selected records are unchanged.</p>
<p>Among runs that include \(j\), call the event probabilities \(p_1\) on \(D\) and \(p_1'\) on \(D'\). The overall probabilities, called \(P\) and \(Q\), are</p>
\[\begin{gathered}
P=(1-\rho)p_0+\rho p_1,\\
Q=(1-\rho)p_0+\rho p_1'.
\end{gathered}\]
<p>Each product is the chance of selecting that case times the event's chance within it. Adding the two cases is the <strong>law of total probability</strong>. Batch identities stay hidden, so the observer sees only these combined probabilities. We will bound their difference.</p>
''', ['L p. 6, amplification prerequisite', 'S Theorem 9'], ['Conditional branch probabilities', 'Total probability for sampled mechanisms'], [
    ('The excluded branch has the same event probability on both datasets.', 'Its sampled records all come from the unchanged common rows, with the same uniform selection law.'),
    ('The full probabilities are the displayed two-branch mixtures.', 'The prose explains each product as branch frequency times within-branch event frequency and adds the two mutually exclusive exhaustive cases.'),
], requires=['retain-both-advanced-composition-terms'])

card('pair-uniform-batches-for-amplification', 'Compare batches containing the changed student', 'Why hidden sampling helps', r'''
<p>First compare the runs that include student \(j\). On both datasets, choose exactly the same other \(m-1\) students. The two batches then differ only in \(j\)'s record, so the batch privacy guarantee applies.</p>
<p>Write \(a=e^{\varepsilon_b}\), the batch's probability multiplier. Average over all choices of the other students to obtain</p>
\[p_1\le a p_1'+\delta_b.\]
<p>The choices have the same probabilities on both sides, adding to one. Thus averaging leaves the additive allowance at \(\delta_b\). This comparison alone still uses the original multiplier \(a\).</p>
<p>The subsampling lemma promises a better guarantee for the whole update:</p>
<section class="statement"><h2>Lemma 1 · Amplification by subsampling</h2>
<p>A hidden, uniformly chosen size-\(m\) batch from \(n\) records improves replacement privacy to</p>
\[\begin{gathered}
\varepsilon_s=\ln\bigl(1+\rho(e^{\varepsilon_b}-1)\bigr),\\
\delta_s=\rho\delta_b,\qquad\rho=m/n.
\end{gathered}\]
<p>Assume \(1\le m\le n\), \(\varepsilon_b\ge0\), and \(0\le\delta_b<1\).</p></section>
<p>The lecture calls this pair \((\varepsilon',\delta')\); our subscript \(s\) means “sampled step.” To prove the improvement, we also need to compare a batch including \(j\) with one excluding \(j\).</p>
''', ['L p. 6, Lemma 1', 'S Theorem 9'], ['Exact amplification statement', 'Pairing included neighboring batches'], [
    ('The included old-record and replacement-record branches obey the batch DP bound.', 'Pair batches with the identical other m-1 rows, apply replacement privacy to each pair and average over identical pairing probabilities.'),
    ('The exact amplification lemma concerns hidden uniform fixed-size sampling.', 'The statement specifies sampling without exposing indices, its replacement adjacency, the sampling fraction and both exact parameters.'),
], requires=['separate-included-and-excluded-batches'], boxes=['subsampling'])

card('connect-included-and-excluded-batches', 'Compare including and excluding a student', 'Why hidden sampling helps', r'''
<p>To relate the included probability \(p_1\) to the excluded probability \(p_0\), <strong>replace one member of an excluded batch by student \(j\).</strong> This changes exactly one record.</p>
<p>Choose an excluded batch uniformly, then choose its removed member uniformly. For four students, batch size two, and \(j=1\), the possibilities are</p>
<table><thead><tr><th>Excluded batch</th><th>Student retained</th></tr></thead><tbody>
<tr><td>\(\{2,3\}\)</td><td>\(2\) or \(3\)</td></tr>
<tr><td>\(\{2,4\}\)</td><td>\(2\) or \(4\)</td></tr>
<tr><td>\(\{3,4\}\)</td><td>\(3\) or \(4\)</td></tr>
</tbody></table>
<p>These six choices are equally likely. Each retained student appears twice, so adding student one produces each included batch equally often.</p>
<p>Generally, any retained set of \(m-1\) unchanged students can arise by adding, then removing, any of the \(n-m\) other unchanged students. Every retained set therefore has the same number of equally likely ways to arise.</p>
<p>We have paired the correct uniform included and excluded batches, each pair differing in one record. Apply batch privacy to every pair and average:</p>
\[p_1\le a p_0+\delta_b.\]

''', ['L p. 6, expanded amplification proof', 'S Theorem 9'], ['Pairing included and excluded batches', 'Uniformity justified by equal counts'], [
    ('Removing a uniformly chosen member of a uniform excluded batch produces the required uniform retained set.', 'The small example counts all six choices; generally every retained m-1 subset has the same n-m possible removed members, each arising with equal probability.'),
    ('The included and excluded branches satisfy the displayed DP inequality.', 'Inserting the changed row after removal creates a one-record replacement pair, and averaging these correctly distributed pairs yields p1<=a p0+delta_b.'),
], requires=['pair-uniform-batches-for-amplification'])

card('derive-the-amplified-event-bound', 'Finish the subsampling proof', 'Why hidden sampling helps', r'''
<p>We have bounded \(p_1\) using both \(p_1'\) and \(p_0\). <strong>Use whichever of those two probabilities is smaller.</strong></p>
<p>If \(p_1'\le p_0\), subtract \(p_1'\) from \(p_1\le ap_1'+\delta_b\). This gives \(p_1-p_1'\le(a-1)p_1'+\delta_b\).</p>
<p>If \(p_0<p_1'\), use \(p_1\le ap_0+\delta_b\) instead. Subtracting \(p_1'\) removes more than subtracting \(p_0\), so the difference is at most \((a-1)p_0+\delta_b\). Together,</p>
\[\begin{gathered}p_1-p_1'\\\le(a-1)\min\{p_0,p_1'\}+\delta_b.\end{gathered}\]
<p>The average \(Q=(1-\rho)p_0+\rho p_1'\) is at least that minimum. Since \(a-1\ge0\), replacing the minimum by \(Q\) gives an upper bound. Subtract the overall probabilities; their shared excluded part cancels:</p>
\[\begin{gathered}
P-Q=\rho(p_1-p_1')\\
\le\rho(a-1)Q+\rho\delta_b.
\end{gathered}\]
<p>Add \(Q\) back:</p>
\[P\le[1+\rho(a-1)]Q+\rho\delta_b.\]
<p>This is DP with \(e^{\varepsilon_s}=1+\rho(a-1)\) and \(\delta_s=\rho\delta_b\). Taking logarithms gives the lemma; swapping neighbors gives the reverse comparison. At \(m=n\), it returns the original guarantee. Revealing batch identities would expose the inclusion case, so this improvement would no longer follow.</p>
''', ['L p. 6, expanded amplification proof', 'S Theorem 9'], ['Two-case event bound', 'Exact amplified privacy parameters'], [
    ('The difference of included probabilities is bounded using the smaller branch probability.', 'Split on whether p1prime or p0 is smaller and subtract p1prime from the corresponding proved inequality.'),
    ('The total mixture obeys the exact amplified event inequality.', 'Bound the smaller probability by the mixture Q, subtract the shared excluded branch, add Q back and identify the new multiplier and allowance.'),
], requires=['connect-included-and-excluded-batches'])

card('calculate-an-amplified-training-budget', 'A complete training budget', 'Accounting for the full run', r'''
<p><strong>We calculate batch noise, account for sampling, and combine the steps.</strong> For an example, use \(n=10{,}000\) records, clipping limit \(C=1\), and batch privacy \(\varepsilon_b=0.5\), \(\delta_b=10^{-6}\).</p>
<p>A batch of \(m=100\) records has sampling rate \(\rho=0.01\). The exact amplification formula gives</p>
\[\begin{gathered}
\varepsilon_s=\\\ln\bigl(1+0.01(e^{0.5}-1)\bigr)\\
\approx0.006466,\\\delta_s=10^{-8}.
\end{gathered}\]
<p>Compose this sampled pair. For \(T=1000\) steps and advanced-composition allowance \(\delta_a=10^{-5}\), the final additive parameter is \(1000\cdot10^{-8}+10^{-5}\), which equals \(2\cdot10^{-5}\).</p>

''' + budget_lab() + r'''

<p>The controls keep batch privacy fixed. Larger batches reduce sensitivity and mean noise, but include each student more often. Both final privacy parameters change, so the comparison does not fix the final \(\delta\).</p>
''', ['L p. 6, exact numerical substitution', 'A p. 6'], ['Amplification followed by composition', 'Tracking noise and all privacy parameters'], [
    ('The default sampled-step guarantee is approximately (0.006466,1e-8).', 'Substitute the explicitly listed sampling fraction and batch parameters into both exact amplification equations.'),
    ('The advanced total additive allowance is 2e-5.', 'Multiply the sampled-step delta by 1000 and add the separate advanced-composition allowance 1e-5.'),
    ('The controls change both noise scale and total allowance when batch size changes.', 'The per-batch parameters remain fixed while sensitivity 2C/m and sampling fraction m/n are recalculated.'),
], requires=['derive-the-amplified-event-bound'])

card('understand-variance-and-independence', 'Training samples already contain uncertainty', 'Utility and implementation', r'''
<p>Even before adding privacy noise, a sample may give a poor estimate of the population. Return to scores zero and one with equal probabilities. A random score \(Y\) has mean \(1/2\), and its distance from that mean is always \(1/2\).</p>
<p>The average squared distance is therefore \(1/4\). This is its <strong>variance</strong>. For any random number \(X\) with mean \(\mu\),</p>
\[\operatorname{Var}(X)=\mathbb E[(X-\mu)^2].\]
<p>To calculate the uncertainty of a sample average, we will need products of different students' errors. Let \(A=Y_1-1/2\) and \(B=Y_2-1/2\); both have mean zero.</p>
<p><strong>Independence makes their average product zero.</strong> If \(p_a\) and \(q_b\) are the probabilities of values \(a\) and \(b\), the pair has probability \(p_aq_b\). Thus</p>
\[\begin{gathered}
\mathbb E[AB]=\sum_{a,b}abp_aq_b\\
=\left(\sum_a ap_a\right)\left(\sum_b bq_b\right)\\
=\mathbb E[A]\mathbb E[B]=0.
\end{gathered}\]
<p>The double sum adds over every possible pair. Factoring separates it into the two zero means. Individual products need not be zero; positive and negative products cancel in their probability-weighted average.</p>
''', ['L p. 1, sampling-error prerequisite'], ['Variance and centered variables', 'Vanishing cross terms for independent centered labels'], [
    ('A fair zero-or-one label has variance one quarter.', 'Its mean is one half and either possible deviation has square one quarter.'),
    ('Independent centered labels have a zero expected product.', 'Factor their joint probabilities using independence, distribute the finite double sum into a product of expectations and use both zero means.'),
], requires=['calculate-an-amplified-training-budget'])

card('separate-sampling-error-from-privacy-noise', 'Compare sampling error with privacy noise', 'Utility and implementation', r'''
<p>For \(n\) independent scores, let \(\overline Y=\frac1n\sum_iY_i\). Its expectation is \(1/2\). Set \(A_i=Y_i-1/2\) and expand the squared error:</p>
\[\begin{gathered}
(\overline Y-1/2)^2\\
=\frac1{n^2}\sum_i A_i^2\\+\frac2{n^2}\sum_{i<j}A_iA_j.
\end{gathered}\]
<p>The \(n\) squared deviations each average to \(1/4\). Products from distinct students average to zero by independence, as proved above. Hence</p>
\[\operatorname{Var}(\overline Y)=\frac{n/4}{n^2}=\frac1{4n}.\]
<p>Root mean squared error means the square root of the average squared error: here \(1/(2\sqrt n)\).</p>
<p>Add independent, mean-zero Gaussian noise \(Z\). Expanding the squared error of \(\overline Y+Z\) gives another product: sampling error times noise. Its expectation is zero because the noise averages to zero for every sample. Thus</p>
\[\operatorname{Var}(\overline Y+Z)=\frac1{4n}+\sigma^2.\]
<p><strong>The variances add.</strong> At fixed privacy parameters, sensitivity \(1/n\) makes \(\sigma\) proportional to \(1/n\). Privacy variance shrinks as \(1/n^2\), faster than sampling variance. This comparison applies to the bounded mean.</p>
''', ['L pp. 1, 4, explicit bounded-mean calculation'], ['Sampling variance derived from an expansion', 'Independent noise and sample-size dependence'], [
    ('The sample mean has variance 1/(4n).', 'Expand the square of the centered mean, count n diagonal terms with expectation one quarter and use the previously proved zero off-diagonal expectations.'),
    ('Independent output-noise variance adds to the sample-mean variance.', 'The expanded cross term averages to zero because independent noise has mean zero for every fixed sample-mean error.'),
    ('The privacy-noise variance decays faster in this example.', 'The calibrated standard deviation scales with sensitivity 1/n, so its square scales as 1/n squared while sampling variance is 1/(4n).'),
], requires=['understand-variance-and-independence'])

card('add-logarithmic-privacy-losses', 'Why privacy losses add across updates', 'Utility and implementation', r'''
<p>Consider two observed noisy scalar directions \(u_1,u_2\). Their joint density describes the probabilities of nearby output pairs.</p>
<p>Once the first value is specified, the second has <strong>conditional density</strong> \(p_D(u_2\mid u_1)\). It is the pair's density divided by the first value's density, so</p>
\[\begin{gathered}p_D(u_1,u_2)\\=p_D(u_1)\,p_D(u_2\mid u_1).\end{gathered}\]
<p>This extends the rule of multiplying a case's probability by its within-case probability. Gaussian densities are positive, so division is valid.</p>
<p>The <strong>privacy loss</strong> of an observation is the logarithm of its density ratio between \(D\) and \(D'\). Substitute the factorization above on both sides:</p>
\[\begin{gathered}
\ln\frac{p_D(u_1,u_2)}{p_{D'}(u_1,u_2)}\\
=\ln\frac{p_D(u_1)}{p_{D'}(u_1)}\\
+\ln\frac{p_D(u_2\mid u_1)}{p_{D'}(u_2\mid u_1)}.
\end{gathered}\]
<p>We used \(\ln(ab)=\ln a+\ln b\), because multiplying exponentials adds exponents. <strong>Privacy losses add.</strong> Comparing the same earlier outputs allows later updates to depend on them.</p>
''', ['L p. 7', 'A pp. 3, 6'], ['Joint and conditional output densities', 'Why sequential privacy losses add'], [
    ('The joint likelihood factors into a first-output term and a conditional second-output term.', 'The prose defines the conditional density by division and explains the corresponding discrete branch-frequency multiplication.'),
    ('Logarithmic privacy loss adds across the sequence.', 'Substitute both neighboring density factorizations into the ratio and apply the locally explained logarithm product identity.'),
], requires=['separate-sampling-error-from-privacy-noise'])

card('understand-what-an-accountant-certifies', 'What does a privacy accountant calculate?', 'Utility and implementation', r'''
<p>A <strong>privacy accountant</strong> calculates a total training guarantee. A Gaussian mechanism satisfies many \(\varepsilon,\delta\) pairs. Keeping this information can improve on using one fixed pair per step.</p>
<p>Evaluate privacy loss at a random output on \(D\) to obtain a random number \(L\). The lecture's moment accounting and Rényi DP methods track quantities such as \(\mathbb E[e^{\alpha L}]\), for \(\alpha>0\). Exponentiation gives large losses especially large weight.</p>
<p>On runs where \(L\ge u\), the exponential is at least \(e^{\alpha u}\). Its overall average must therefore be at least that amount times the event's probability. Rearranging gives</p>
\[\Pr[L\ge u]\le\frac{\mathbb E[e^{\alpha L}]}{e^{\alpha u}}.\]
<p><strong>A bound on this average controls how often a large loss occurs.</strong> Combining these bounds and converting them to DP requires further theorems, outside this chapter.</p>
<p>Approximate DP by itself does not imply \(\Pr[L>\varepsilon]\le\delta\). The accountant must use a valid conversion and the actual sampling rule. Fresh uniform batches and a single shuffled dataset split into batches require different analyses.</p>
''', ['L p. 7', 'A pp. 3, 6'], ['Privacy accounting and retained loss information', 'Scope of Gaussian-specific advanced methods'], [
    ('An exponential moment controls the chance of a large privacy loss.', 'On L>=u the exponential contributes at least exp(alpha u), so its expectation is at least that threshold times the event probability; division proves the displayed tail bound. Further composition/conversion theorems are identified as outside the derivation.'),
    ('An accounting result is conditional on the actual implemented mechanism.', 'The explicit example distinguishes fresh uniform subsets from shuffled disjoint batches and identifies which sampler premise would change.'),
], requires=['add-logarithmic-privacy-losses'])

card('state-what-pretraining-is-protected', 'Which records are protected?', 'Utility and implementation', r'''
<p>A school might start with a model trained elsewhere, then train further on its students. These stages are <strong>pretraining</strong> and <strong>fine-tuning</strong>. A useful starting model may need fewer private updates.</p>
<p><strong>Public pretraining can provide a valid starting model.</strong> If it is independent of protected students, replacing a fine-tuning record leaves the initializer unchanged, as our proof requires. If pretraining already used those records nonprivately, that premise fails. Later private updates do not protect the earlier nonprivate access.</p>
<p>The training procedure here provides <strong>central DP</strong>: a trusted trainer sees raw records and releases a protected model. Individual gradients are not themselves safe to publish. In our score model, at \(\theta=0\) and clipping limit \(C=1\), the clipped gradient is \(-y\). Revealing it reveals the student's score.</p>
<p><strong>Local DP</strong> would protect each student's message before collection. Noise added only after averaging individual gradients does not provide that separate guarantee.</p>
''', ['L p. 7, pretraining and central privacy'], ['Pretraining and fine-tuning scope', 'Central privacy versus disclosure of individual gradients'], [
    ('Independent public pretraining satisfies the initializer requirement for protected fine-tuning records.', 'Replacing a protected fine-tuning record leaves the pretrained parameters unchanged, giving the common starting value used in the conditional proof.'),
    ('Raw individual gradients do not inherit aggregate privacy.', 'The explicit theta=0 and C=1 example makes the clipped contribution exactly minus the label, so revealing that contribution reveals the label.'),
], requires=['understand-what-an-accountant-certifies'])

card('connect-the-proof-to-implementation', 'Make the code match the privacy argument', 'Utility and implementation', r'''
<p><strong>The privacy proof applies to a particular calculation.</strong> Code must clip each student's gradient, average those bounded contributions, and then add the calibrated noise. Changing the order changes the sensitivity.</p>
<p>This can cost more than ordinary training, which may compute only the final average. If we store \(m\) separate gradients, each with \(d\) coordinates, we store \(md\) numbers. Their average needs only \(d\). Efficient implementations may avoid storing them all at once while producing the same clipped average.</p>
<p>The clipping limit also affects learning. Lowering \(C\) changes more gradients. Raising it increases sensitivity \(2C/m\), requiring more noise for the same batch privacy. Accuracy depends on both effects.</p>
<p>The accountant covers a specified maximum number of steps. Stopping earlier based only on already-private outputs is post-processing of that sequence. Reading extra raw losses to decide when to stop, choose a model, or tune its settings accesses new protected information. Those decisions need their own privacy guarantees before we can state a valid budget for the complete release.</p>
''', ['L p. 7, implementation and utility'], ['Per-example computation and memory cost', 'Clipping choices, stopping and additional data accesses'], [
    ('Naively materializing all record gradients costs md stored numbers.', 'There are m record gradients and d coordinates in each, whereas their single average has d coordinates.'),
    ('Clipping creates a concrete optimization/noise tradeoff.', 'Lower C changes more original contributions while higher C increases the proved sensitivity and hence the calibrated noise scale.'),
    ('Additional raw-data inspection is not automatically covered by post-processing.', 'Its input includes private information beyond the previously privatized outputs, so the event-map proof for a fixed function of those outputs does not apply.'),
], requires=['state-what-pretraining-is-protected'])
