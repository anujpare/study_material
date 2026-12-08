"""CS279 lectures 6–9: source-grounded questions and compact teaching answers.

Original diagrams below are instructional schematics, not experimental data.
The companion browser module enhances static defaults without replacing the prose.
"""
from html import escape
from math import sin, cos, exp, pi, sqrt, comb

QUESTIONS = []
GREEN, BLUE, ORANGE, GRAY = '#22644e', '#3067a3', '#b25d22', '#62716b'


def svg(title, body, height=200):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" role="img" aria-label="{escape(title, quote=True)}" style="width:100%;height:auto;max-height:250px"><title>{escape(title)}</title><g font-family="system-ui,sans-serif" font-size="16" fill="#253b32">{body}</g></svg>'


def figure(title, body, caption, height=200):
    return f'<figure class="figure">{svg(title, body, height)}<figcaption>{caption}</figcaption></figure>'


def plot(title, series, xlab, ylab, xmin, xmax, ymin, ymax, height=205):
    left, right, top, bottom = 43, 346, 28, height-39
    def px(x): return left+(x-xmin)/(xmax-xmin)*(right-left)
    def py(y): return bottom-(y-ymin)/(ymax-ymin)*(bottom-top)
    bits=[f'<path d="M{left} {top}V{bottom}H{right}" fill="none" stroke="#98aaa0"/>', f'<text x="{left}" y="17">{escape(ylab)}</text>',f'<text x="195" y="{height-4}" text-anchor="middle">{escape(xlab)}</text>']
    for x in [xmin,(xmin+xmax)/2,xmax]:
        bits.append(f'<text x="{px(x):.2f}" y="{bottom+20}" text-anchor="middle">{x:g}</text>')
    for y in [ymin,(ymin+ymax)/2,ymax]:
        bits.append(f'<text x="{left-6}" y="{py(y)+5:.2f}" text-anchor="end">{y:g}</text>')
    for points,color in series:
        path=' '.join(('M' if i==0 else 'L')+f'{px(x):.2f},{py(y):.2f}' for i,(x,y) in enumerate(points))
        bits.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="2.5"/>')
    return svg(title,''.join(bits),height)


def lab(kind, title, visual, controls, output, caption):
    return f'<figure class="figure lab" data-imaging="{kind}"><div data-view>{visual}</div><div class="lab-controls" hidden>{controls}</div><p class="lab-output" data-output aria-live="polite">{output}</p><figcaption>{caption}</figcaption></figure>'


def table(headers, rows, caption=None):
    cap=f'<caption>{caption}</caption>' if caption else ''
    return '<div class="table-wrap"><table>'+cap+'<thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'


def add(lecture, n, title, question, answer, pages, transcripts, concepts, requires=()):
    if question.startswith('<p>') and not question.endswith('</p>'):
        question += '</p>'
    QUESTIONS.append(dict(id=f'l{lecture:02d}-q{n:02d}', lecture=lecture, title=title,
        question=question, answer=answer,
        sources=[dict(lecture=lecture,pages=pages,transcripts=list(transcripts))],
        concepts=list(concepts), requires=list(requires)))


window_default=figure('Three readings with a center-weighted averaging window',
    '<text x="180" y="22" text-anchor="middle">Readings around the current time</text>'
    '<rect x="26" y="42" width="84" height="46" rx="8" fill="#e9f0f7"/><rect x="138" y="42" width="84" height="46" rx="8" fill="#dfefe6"/><rect x="250" y="42" width="84" height="46" rx="8" fill="#e9f0f7"/>'
    '<text x="68" y="71" text-anchor="middle">2</text><text x="180" y="71" text-anchor="middle">8</text><text x="292" y="71" text-anchor="middle">2</text>'
    '<text x="68" y="115" text-anchor="middle">× ¼</text><text x="180" y="115" text-anchor="middle">× ½</text><text x="292" y="115" text-anchor="middle">× ¼</text>'
    '<text x="180" y="153" text-anchor="middle">0.5 + 4 + 0.5 = 5</text>',
    'The center reading contributes more than either neighbor.',170)

add(6,1,'When smoothing erases the event',
    '<p>A fluorescence recording contains a short, real burst plus random measurement noise. A colleague replaces every reading by the average of the entire recording. Another averages only nearby readings. Why is the second approach more useful, and what can still go wrong?</p>',
    r'''<p>A recording is an array of measurements: one brightness value at each time. <strong>Noise</strong> is the difference between that measurement and the underlying signal. If the true brightness stays nearly constant for a short interval, neighboring readings provide several imperfect measurements of nearly the same quantity.</p>
<p>A <strong>moving average</strong> slides a small window along the recording and averages the values within each window. Positive and negative noise can partially cancel. A <strong>weighted</strong> average gives the nearest readings more influence, because they are usually more relevant to the value being estimated.</p>'''+
    lab('window','Weighted moving average',
        window_default[window_default.find('<svg'):window_default.find('</svg>')+6],
        '<label>Weight on the center reading <input data-control="weight" type="range" min="0" max="100" value="50" step="5"></label>',
        'Center weight 50%; each neighbor 25%. The estimated center value is 5.',
        'Change the center weight. Less averaging preserves the burst but also preserves noise.')+
    r'''<p>The general operation is a <strong>convolution</strong>. If \(f[m]\) is the recorded value at sample \(m\), and \(g\) specifies the window weights, the new value at sample \(n\) is</p>
<div class="math">\[(f\ast g)[n]=\sum_m f[m]\,g[n-m].\]</div>
<p>The sum combines nearby measurements using the shifted weights. For smoothing, the weights sum to one, so constant brightness remains constant. The same window is reused at every location.</p>
<p>A whole-record average removes the burst’s timing completely. A local average retains some timing, but a window wider than the burst mixes it with the surrounding baseline, reducing its height and spreading it out. Smoothing therefore relies on an assumption about how quickly the <em>real</em> signal can change; it cannot identify noise merely because a fluctuation is brief.</p>''',
    '6–15',['08','19'],['moving average','convolution','noise–signal tradeoff'])

add(6,2,'A filter makes every cell brighter',
    '<p>An image region has brightness 12 at every pixel. After a 3-by-3 smoothing filter, every interior pixel becomes 108. The programmer says this is harmless smoothing. What went wrong, and how would you repair it?</p>',
    r'''<p>A grayscale image stores one brightness value for each horizontal and vertical position. A <strong>two-dimensional convolution</strong> replaces each pixel by a weighted sum of surrounding pixels. The small array of weights is called the <strong>kernel</strong>.</p>
<p>Here the programmer added nine values of 12, rather than taking their average. A likely mistake is using nine ones; more generally, the weights sum to nine. A constant region therefore becomes \(9\times12=108\): the filter changes brightness as well as smoothing.</p>'''+
    table(['Kernel entries','Sum of weights','Output on constant 12'],[['Nine entries of 1','9','108'],['Nine entries of 1/9','1','12'],['Unequal positive weights','1','12']], 'A normalization check using a uniform image')+
    r'''<p>To repair the mean filter, divide each weight by nine. More generally, if the original constant brightness is \(b\), and the kernel entries are \(w_j\), its output is</p>
<div class="math">\[b_{\mathrm{out}}=b\sum_j w_j.\]</div>
<p>Here \(j\) indexes the pixels in the window. Thus <strong>weights summing to one preserve a constant signal</strong>, even if the weights are unequal. A Gaussian smoothing kernel uses larger central weights and smaller outer weights, then normalizes them to sum to one.</p>
<p>The all-ones operation is still a valid convolution; convolution need not be an average. It is the intended smoothing behavior that requires normalization. Near the outer image boundary, the program must also specify how to handle missing neighbors: padding with zero can darken edges even when the kernel is normalized. Check an interior region first to isolate the normalization error.</p>''',
    '17–20',['08','09'],['2D convolution','kernel normalization','constant brightness'],['l06-q01'])

add(6,3,'Predict a blurred image from one point',
    '<p>A microscope turns one isolated fluorescent point into a small blurred spot. Suppose that spot has the same shape everywhere in the image. Why can this one measurement help predict what the microscope will record from an entire arrangement of fluorescent points?</p>',
    r'''<p>The recorded spot is the microscope’s response to a single point of light. For now, assume that moving the source simply moves the spot without changing its shape, and that light contributions from different fluorescent sources add.</p>
<p>These assumptions make the prediction concrete. Put a copy of the measured spot at each source location. Scale each copy by that source’s brightness. Add all the copies, pixel by pixel. Regions where spots overlap receive contributions from multiple sources.</p>'''+
    figure('Two point sources contribute overlapping blurred profiles',
      '<text x="180" y="20" text-anchor="middle">True source positions</text><path d="M100 58V31M250 58V31" stroke="#22644e" stroke-width="4"/><path d="M25 58H335" stroke="#98aaa0"/>'
      '<text x="180" y="91" text-anchor="middle">Each source produces a shifted spot</text><path d="M30 158C60 158 65 112 100 112S140 158 180 158M170 158C210 158 215 112 250 112S290 158 330 158" stroke="#3067a3" stroke-width="3" fill="none"/>'
      '<text x="180" y="190" text-anchor="middle">Recorded brightness = sum of contributions</text>',
      'This schematic uses smooth spots to show addition; an actual optical point response has a measured shape.')+
    r'''<p>This is another way to understand <strong>convolution</strong>. In the moving-window view, we calculate one output pixel by adding nearby input contributions. In the point-response view, we distribute each input contribution across nearby output pixels. Both calculations perform the same weighted sum.</p>
<p>If \(f(x,y)\) describes the source brightness and \(h(x,y)\) is the spot produced by a unit-brightness point, the predicted image is \(f\ast h\). The coordinates \(x,y\) identify position. The function \(h\) is often called a <strong>point spread function</strong>, because it describes how light from a point spreads in the recorded image.</p>
<p>This prediction would fail if the spot changed strongly across the field or the detector saturated: the same shifted kernel would no longer describe every contribution. Later microscopy questions use this model to explain why close sources become difficult to distinguish.</p>''',
    '17–20',['08'],['convolution as superposition','multidimensional signals','point response'],['l06-q01','l06-q02'])

harmonic_series=[([(x/100, sin(2*pi*x/100)) for x in range(101)],BLUE), ([(x/100,sin(2*pi*x/100)+0.4*sin(6*pi*x/100)) for x in range(101)],GREEN)]
add(6,4,'Does a Fourier transform throw information away?',
    '<p>Two students store the same 128 measured brightness values differently. One stores the values at each position; the other stores the full Fourier transform. Must the second representation be less accurate? What changes if only its lowest frequencies are retained?</p>',
    r'''<p>A <strong>Fourier transform</strong> rewrites a signal as a sum of sinusoids: smooth repeating waves. For each frequency, it records how large the wave is and where its peaks occur. Frequency describes how quickly the wave varies across space; a constant offset is the zero-frequency component.</p>
<p>The full discrete transform is a different representation of the same sampled data. An <strong>inverse Fourier transform</strong> combines the waves to reconstruct the original 128 values, apart from numerical rounding. Taking the transform alone is therefore not a lossy compression step.</p>'''+
    '<figure class="figure">'+plot('A low-frequency wave and the extra detail supplied by a higher-frequency component',harmonic_series,'Position across the interval','Signal value',0,1,-1.5,1.5)+
    '<figcaption>Blue: low-frequency component alone. Green: after adding a higher-frequency component. The extra component changes the shape, rather than the number of sample locations.</figcaption></figure>'+
    r'''<p>If some Fourier coefficients are discarded, however, their contributions cannot be reconstructed from the remaining coefficients. Keeping only low frequencies preserves slowly varying structure and removes rapid changes. Sharp edges and fine texture are therefore smoothed.</p>
<p>For an interval of length \(L\), the basic frequencies are \(1/L,2/L,3/L,\ldots\): one, two, three, and so on cycles across that interval. The frequencies are determined by the sampling arrangement. The measured signal determines the <strong>amplitude and phase</strong> of each component.</p>
<p>Do not confuse “the full transform represents the samples exactly” with “the samples reveal the continuous world exactly.” Any information missed when the instrument made its finite-resolution measurements was already absent before the transform. Fourier analysis cannot recover unmeasured detail merely by changing how the data are stored.</p>''',
    '23–29',['08','19'],['Fourier representation','inverse transform','frequency truncation'],['l06-q01'])

phase_default=plot('Changing phase shifts a sinusoid without changing its amplitude or frequency',[
    ([(x/100,sin(2*pi*x/100)) for x in range(101)],GRAY),
    ([(x/100,sin(2*pi*x/100+pi/2)) for x in range(101)],GREEN)],'Position across the interval','Signal value',0,1,-1,1)
add(6,5,'Same magnitudes, different structures',
    '<p>Two one-dimensional images have identical Fourier magnitudes. One bright feature is on the left in the first image and on the right in the second. Is this possible, or must one of the magnitude measurements be wrong?</p>',
    r'''<p>It is possible because each Fourier component carries <strong>two kinds of information</strong>. Its magnitude gives the size of the wave; its phase gives the shift that places the wave’s peaks and troughs. Equal magnitudes do not imply equal phases.</p>
<p>A single sinusoid makes this visible. Write it as \(A\cos(2\pi f x+\phi)\), where \(A\) is its amplitude, \(f\) its frequency, \(x\) position, and \(\phi\) its phase. Changing \(\phi\) shifts the peaks while leaving \(A\) and \(f\) unchanged.</p>'''+
    lab('phase','Phase changes position',phase_default,
        '<label>Phase shift <input data-control="phase" type="range" min="0" max="360" value="90" step="15"></label>',
        'Phase shift: 90°. Amplitude and frequency are unchanged.',
        'Green: shifted wave. Gray: the same wave with zero phase. Compare peak locations, not just peak heights.')+
    r'''<p>A complete image is a sum of many such waves. Their phases determine where their peaks reinforce one another and where they cancel. Moving an entire image shifts the phases of its components in a coordinated way while preserving their magnitudes. Other phase changes can alter the image’s shape, not just its position.</p>
<p>Computers commonly store one <strong>complex number</strong> for each component. You can picture that number as an arrow: its length records magnitude and its angle records phase. It is simply a convenient way to store and calculate with both pieces together.</p>
<p>Consequently, a magnitude-only measurement generally does not determine the original image uniquely. This missing-information problem will return in X-ray crystallography, where the experimental data reveal intensities related to Fourier magnitudes but do not directly provide the phases.</p>''',
    '25–29',['08','19'],['magnitude','phase','complex coefficients','nonuniqueness'],['l06-q04'])

stripe_body=''
for i in range(12):
    stripe_body+=f'<rect x="{25+i*12}" y="35" width="12" height="110" fill="{BLUE if i%2 else "#edf3f7"}"/>'
for i in range(8):
    stripe_body+=f'<rect x="215" y="{35+i*14}" width="120" height="14" fill="{GREEN if i%2 else "#edf5ef"}"/>'
stripe_body+='<text x="97" y="173" text-anchor="middle">Varies across x</text><text x="275" y="173" text-anchor="middle">Varies across y</text>'
add(6,6,'Which direction has high frequency?',
    '<p>An image contains many narrow vertical stripes, each extending uniformly from top to bottom. Would its strongest nonconstant Fourier components have high horizontal frequency, high vertical frequency, or both? How would rotating the stripes change the answer?</p>',
    r'''<p>A two-dimensional image is a function \(f(x,y)\): its value is brightness, while \(x\) and \(y\) locate a pixel. A two-dimensional Fourier component has a frequency in each direction. These frequencies describe <strong>brightness changes when moving in that direction</strong>, not the direction in which a stripe extends.</p>
<p>For vertical stripes, moving left to right repeatedly crosses bright and dark regions. The horizontal frequency is therefore high if the stripes are narrow. Moving upward along one stripe changes nothing, so its vertical frequency is zero.</p>'''+
    figure('Vertical stripes vary horizontally; horizontal stripes vary vertically',stripe_body,
      'The frequency direction is perpendicular to the stripe direction. These square-edged bands contain several harmonics; a sinusoidal grating would contain one nonzero frequency pair.',195)+
    r'''<p>For example, the sinusoidal grating</p><div class="math">\[f(x,y)=b+A\cos(2\pi f_x x)\]</div>
<p>has mean brightness \(b\), contrast amplitude \(A\), and horizontal frequency \(f_x\). There is no \(y\) term because brightness does not vary vertically. Rotating this image by 90 degrees makes the stripes horizontal: brightness now varies with \(y\), and the nonconstant frequency content lies along the vertical-frequency direction.</p>
<p>Diagonal stripes vary when moving horizontally <em>or</em> vertically, so both frequency coordinates are nonzero. A full two-dimensional Fourier transform therefore needs a grid of coefficients, indexed by horizontal and vertical frequency. For a three-dimensional density map, a third frequency coordinate describes changes with depth. The principle stays the same: Fourier coordinates describe directions and rates of variation in the original data.</p>''',
    '34–36',['08','19'],['2D Fourier transform','spatial frequency direction','3D generalization'],['l06-q04'])

add(6,7,'Why the FFT changes feasibility',
    '<p>A reconstruction repeatedly needs the Fourier transform of a million samples. Someone proposes using the fast Fourier transform, but worries that “fast” means it approximates the answer. What does the FFT actually change, and why does the advantage grow with dataset size?</p>',
    r'''<p>The <strong>fast Fourier transform</strong>, or FFT, is an efficient algorithm for computing the same discrete Fourier transform. It is not a different kind of transform and does not achieve its speed by deliberately discarding high frequencies.</p>
<p>A direct calculation finds every output coefficient separately. Each coefficient depends on all the input samples. For \(N\) samples and \(N\) coefficients, that leads to work proportional to \(N^2\). The FFT reorganizes the calculation so that intermediate results can be reused, reducing the work to roughly \(N\log N\).</p>'''+
    table(['Number of samples','Direct scale: N²','FFT scale: N log₂N'],[['1,024','1,048,576','10,240'],['1,048,576','1.10 trillion','20,971,520']], 'Scaling comparison, not exact operation counts or measured timings')+
    r'''<p>Here \(N\) is the number of samples; \(\log_2N\) grows much more slowly than \(N\). Doubling a large dataset roughly quadruples the direct method’s work, but increases FFT work by only a little more than a factor of two. Constant factors and the implementation still affect actual runtime.</p>
<p>The difference matters particularly when a calculation repeats many times, as in image reconstruction or structure refinement. The same idea extends to two- and three-dimensional arrays, so it applies to images and molecular density maps.</p>
<p>Both methods are subject to ordinary computer rounding. The conceptual improvement is computational efficiency, not a change in what information the transform represents. For the exam, you should be able to connect that speedup to a useful task—for example fast image convolution—without deriving the internal FFT algorithm.</p>''',
    '31–36',['08'],['FFT','computational scaling','exact transform versus approximation'],['l06-q04'])

add(6,8,'Multiply images—or their transforms?',
    '<p>You want to blur a large microscopy image with a large Gaussian kernel. A colleague says, “Just multiply the image by the Gaussian; multiplication is cheaper than convolution.” In which representation is that advice correct, and what processing steps are missing?</p>',
    r'''<p>Multiplying the original image pixel by pixel by a Gaussian would merely make some positions darker than others. It would not mix neighboring pixels and therefore would not produce the desired blur.</p>
<p>The useful rule is the <strong>convolution theorem</strong>: convolving signals in position space is equivalent to multiplying their Fourier transforms, frequency by frequency. Let \(f\) be the image, \(g\) the blur kernel, and \(\mathcal F\) the Fourier transform. Then</p>
<div class="math">\[f\ast g=\mathcal F^{-1}\!\left(\mathcal F(f)\,\mathcal F(g)\right).\]</div>
<p>The superscript \(-1\) means “inverse transform,” not reciprocal. Each Fourier coefficient of the image is multiplied by the kernel coefficient at the <em>same frequency</em>.</p>'''+
    table(['Stage','What is represented'],[['Transform both inputs','Image and kernel as frequency coefficients'],['Multiply matching coefficients','Frequency coefficients of the blurred image'],['Inverse transform','Brightness values of the blurred image']], 'Both transforms and the inverse are needed')+
    r'''<p>With the FFT, this route can be much faster for large kernels. It is not automatically faster for a tiny 3-by-3 kernel, where a direct local calculation does little work per pixel. For finite images, matching the intended boundary behavior also matters: FFT multiplication naturally wraps arrays periodically unless padding and cropping are chosen appropriately.</p>
<p>The theorem also explains what smoothing does. A Gaussian kernel’s Fourier transform is largest near zero frequency and becomes small at high frequencies. Multiplication therefore retains slowly varying image structure while attenuating rapid brightness changes. The image is blurred because its high-frequency detail has been reduced, not because its pixels have simply been rescaled according to position.</p>''',
    '37–39',['08','19'],['convolution theorem','frequency-domain multiplication','FFT application'],['l06-q04','l06-q07'])


add(7,1,'When denoising deletes the biology',
    '<p>A smoothing filter removes isolated bright pixels from a microscopy image. One researcher calls them noise; another thinks they are tiny fluorescent structures. Can the filtering result alone decide who is right? What assumption made the smoothing reasonable?</p>',
    r'''<p>A measured pixel can contain real signal and measurement error. <strong>Denoising</strong> tries to estimate the signal, but the measured values do not identify their own origin. A bright isolated pixel could be a detector error or a genuine small source.</p>
<p>Local smoothing assumes that nearby noise-free pixels usually have similar brightness. Under that assumption, a value very different from its neighbors is less likely to reflect the true image. Combining neighboring values reduces the influence of uncorrelated fluctuations.</p>'''+
    table(['Observed pattern','Possible cause','What would help distinguish it?'],[['One unusually bright pixel','Detector error or a tiny real source','Repeat measurements; instrument response'],['Rapid irregular variation','Noise or fine biological texture','Expected size of the structure'],['Smooth broad variation','Biology or uneven illumination','A suitable background measurement']], 'Appearance alone does not establish cause')+
    r'''<p>The frequency interpretation says the same thing. Smooth features have mostly low-frequency content; abrupt changes require high frequencies. Mean and Gaussian filters suppress high frequencies, so they remove both rapidly varying noise <em>and</em> genuine fine detail. They do not have a mechanism for recognizing which is biologically meaningful.</p>
<p>Therefore the filtered image cannot prove that the deleted pixels were noise. A stronger case needs information beyond the filtering result: repeated observations, knowledge of the microscope’s point response, or prior knowledge about the structures being measured.</p>
<p>The right filter depends on the question being asked. A window that helps reveal a broad cellular compartment may erase a small punctum. Compare the filtered image with the raw data and choose a scale that preserves the feature of interest. Cleaner appearance is useful evidence of reduced visual variation, but it is not by itself evidence of a more accurate biological interpretation.</p>''',
    '9–12, 21–23',['09','19'],['denoising assumptions','biological signal versus noise','low-pass limitation'],['l06-q01','l06-q08'])


noise_values=[1+(3 if 10<=i<=20 else 0)+0.7*sin(i*2.7)+0.35*cos(i*1.3) for i in range(31)]
def moving(values,w):
    h=w//2
    return [sum(values[max(0,min(len(values)-1,i+j))] for j in range(-h,h+1))/w for i in range(len(values))]

add(7,2,'More averaging, less noise—and less edge',
    '<p>A 7-by-7 mean filter produces a smoother image than a 3-by-3 filter, but two neighboring fluorescent regions begin to merge. Why do these two changes occur together? Would averaging many aligned photographs cause exactly the same kind of blur?</p>',
    r'''<p>A <strong>mean filter</strong> replaces each pixel by the average of a surrounding window. In a uniform region, neighboring pixels measure nearly the same underlying brightness. Their independent errors can partially cancel, making the result less noisy.</p>
<p>If \(M\) measurements have independent, zero-mean noise with standard deviation \(\sigma\), their average has noise standard deviation \(\sigma/\sqrt M\). Here \(\sigma\) measures typical noise size. A larger window averages more values, so it can suppress this noise more strongly.</p>'''+
    lab('noise','Noise and edge tradeoff',
        plot('Spatial averaging reduces fixed illustrative noise and broadens an edge',[(list(enumerate(noise_values)),ORANGE),(list(enumerate(moving(noise_values,3))),GREEN)],'Position (pixels)','Brightness',0,30,0,6),
        '<label>Averaging width <select data-control="width"><option value="1">1 pixel</option><option value="3" selected>3 pixels</option><option value="7">7 pixels</option><option value="11">11 pixels</option></select></label>',
        'Three-pixel average. Orange is the recorded signal; green is its local average.',
        'A one-dimensional cross-section illustrates the same spatial tradeoff. The noise pattern is held fixed as you change the window.')+
    r'''<p>At an edge, however, the window mixes genuinely different brightness values. A dark-side pixel gets brighter because bright-side neighbors enter its average; a bright-side pixel gets darker for the opposite reason. The edge spreads over more positions. A larger window can merge nearby structures.</p>
<p><strong>Averaging repeated aligned images is different.</strong> It combines measurements of the same location instead of mixing adjacent locations. If the specimen is unchanged, the images are correctly aligned, and their errors are independent, this reduces noise without the same spatial averaging blur.</p>
<p>That advantage disappears if the specimen moves or the images are misaligned: then even repeated-frame averaging combines different structures. The distinction is therefore what each average combines—neighboring positions, or repeated measurements of one position—not averaging versus no averaging.</p>''',
    '14–19',['09'],['mean filter','noise averaging','spatial versus repeated-image averaging'],['l07-q01'])

gaussian_default=plot('A wider Gaussian suppresses more spatial frequencies',[
    ([(i/200,exp(-2*pi*pi*(i/200)**2)) for i in range(101)],GREEN)],'Frequency (cycles/pixel)','Fraction retained',0,0.5,0,1)
add(7,3,'A wider filter has a narrower spectrum',
    '<p>You double the width of a Gaussian smoothing kernel. A colleague predicts that this will preserve a wider range of spatial frequencies because the filter itself is wider. Is that prediction correct? Explain using the moving-average and Fourier views.</p>',
    r'''<p>A <strong>Gaussian kernel</strong> gives the largest weight to the central pixel and progressively smaller weights to more distant pixels. Its width specifies how far those important weights extend. The weights are normalized so a constant image keeps its brightness.</p>
<p>In the moving-average view, a wider kernel combines more distant positions. A rapidly oscillating signal has many peaks and troughs within that window, so they cancel strongly. A slowly varying signal changes little within the window, so its value is largely retained.</p>'''+
    lab('gaussian','Gaussian width and frequency retention',gaussian_default,
        '<label>Gaussian width σ (pixels) <input data-control="sigma" type="range" min="0.5" max="3" value="1" step="0.1"></label>',
        'At σ = 1 pixel, a 0.05-cycle/pixel component retains 95% of its amplitude; a 0.25-cycle/pixel component retains 29%.',
        'Move the width control and compare low and high frequencies. The plotted curve is the ideal Gaussian’s frequency response.')+
    r'''<p>In the Fourier view, convolution multiplies each image coefficient by the kernel’s coefficient at the same frequency. A Gaussian’s transform is another Gaussian, centered at zero frequency. <strong>Making the spatial kernel wider makes this frequency profile narrower.</strong></p>
<p>The colleague has therefore reversed the relationship. A wider smoothing kernel preserves a <em>smaller</em> range of frequencies and suppresses more fine detail. The zero-frequency component is unchanged because the weights still sum to one.</p>
<p>A Gaussian provides a smooth decrease in frequency response. A square mean-filter window has a less smooth frequency response with side lobes. This helps explain why Gaussian filters often give a more useful smoothing tradeoff, although neither filter can distinguish high-frequency biological detail from high-frequency noise merely by examining frequency.</p>''',
    '16–23',['09','08'],['Gaussian filter','space–frequency width relationship','low-pass filtering'],['l06-q08','l07-q02'])

def median_svg(outlier=180):
    vals=[20,21,19,20,20,20,21,19,outlier]
    body='<text x="180" y="20" text-anchor="middle">One 3 × 3 pixel window</text>'
    for i,v in enumerate(vals):
        x=95+(i%3)*57;y=32+(i//3)*43
        body+=f'<rect x="{x}" y="{y}" width="53" height="39" rx="5" fill="{"#f8e7d8" if i==8 else "#e8f1eb"}"/><text x="{x+26.5}" y="{y+26}" text-anchor="middle">{v:g}</text>'
    body+='<text x="180" y="185" text-anchor="middle">Only the orange pixel is changed</text>'
    return svg('A mostly uniform window with one extreme pixel',body,205)

add(7,4,'One extreme pixel: mean or median?',
    '<p>Eight pixels in a small image patch have values near 20, while one faulty pixel is 180. Which is likely to estimate the underlying central brightness better: a mean filter or a median filter? Could you implement the median by multiplying fixed Fourier coefficients?</p>',
    r'''<p>The <strong>mean</strong> adds all the values and divides by their count. A single extreme value can therefore pull it far from the typical local brightness. The <strong>median</strong> first sorts the values, then selects the middle one.</p>
<p>For nine values, the median is the fifth value in sorted order. Here the eight ordinary measurements cluster around 20. The faulty 180 is pushed to the end of the sorted list, leaving the middle value close to 20.</p>'''+
    lab('median','An outlier changes the mean more than the median',median_svg(),
        '<label>Faulty pixel value <input data-control="outlier" type="range" min="0" max="255" value="180" step="1"></label>',
        'Mean = 37.8; median = 20.',
        'Change just one pixel. This illustrates why a median filter is useful for sparse salt-and-pepper noise.')+
    r'''<p>The median works particularly well when a minority of nearby pixels have been replaced by extreme values, called <strong>salt-and-pepper noise</strong>. It is less naturally matched to small errors affecting every pixel, such as additive Gaussian noise. Increasing its window can also remove small genuine objects, so it is not universally safe.</p>
<p>A median filter is <strong>not a convolution</strong>. In a convolution, each input has a fixed weight determined by its relative position. In a median filter, the selected value depends on how all the current values rank; changing the input can change which position is selected.</p>
<p>Consequently, there is no single fixed frequency-by-frequency multiplier that performs median filtering on arbitrary images. The convolution theorem applies to fixed linear weighted sums, not every operation that happens to use a moving window.</p>''',
    '24–26',['09'],['median filter','salt-and-pepper noise','nonlinear versus convolution'],['l06-q08','l07-q02'])

background=[(i/100,1+0.4*i/100+1.4*exp(-((i/100-.55)/.07)**2)) for i in range(101)]
slow=[(i/100,1+0.4*i/100) for i in range(101)]
add(7,5,'Keep the puncta, remove the background',
    '<p>A fluorescent image contains small bright puncta on a broad, slowly varying background. Why might subtracting a heavily blurred version help reveal the puncta? Why would using only the blurred image do the opposite?</p>',
    r'''<p>The broad background varies slowly across the image, so it is dominated by <strong>low spatial frequencies</strong>. Small puncta change brightness over short distances and therefore contain more high-frequency information.</p>
<p>A low-pass filter, such as Gaussian smoothing, preserves much of the broad background while spreading and weakening small puncta. Subtracting that smoothed image from the original removes what they have in common—the slow variation—and retains their differences.</p>'''+
    '<figure class="figure">'+plot('Subtract a slowly varying background estimate from a localized signal',[(background,GREEN),(slow,BLUE)],'Position across the image','Brightness',0,1,0,3)+
    '<figcaption>Green: background plus a punctum. Blue: an idealized background estimate. Subtracting blue from green leaves the local feature.</figcaption></figure>'+
    r'''<p>Let \(I\) be the original image, \(G\ast I\) its Gaussian-smoothed version, and \(H\) the resulting high-pass image. Then</p><div class="math">\[H=I-G\ast I.\]</div>
<p>The kernel \(G\) specifies the smoothing weights. This subtraction is a <strong>high-pass filter</strong>: it reduces low frequencies while retaining relatively more high-frequency content. If the original is perfectly constant, smoothing leaves it unchanged and their difference is zero.</p>
<p>Using only \(G\ast I\) would do the opposite of the intended operation, retaining the background and suppressing small features. In practice, the blur must be broad enough not to treat each punctum as part of the background estimate.</p>
<p>The subtraction also retains high-frequency noise. Negative values or halos around features can appear; they are processing effects, not automatically evidence of negative molecular concentration. The method is useful for highlighting features, but quantitative interpretation should account for the operation applied.</p>''',
    '27–29',['09'],['high-pass filtering','background subtraction','frequency interpretation'],['l06-q08','l07-q03'])

add(7,6,'Sharper does not mean newly resolved',
    '<p>A blurred cell image looks much crisper after “unsharp masking.” Does this establish that previously unresolved molecular detail has been recovered? Explain what the operation changes and predict what happens if its strength is made very large.</p>',
    r'''<p><strong>Unsharp masking</strong> starts by making a smoothed copy of an image. Despite its name, the final operation sharpens the image: subtract the smooth copy to obtain a high-pass component, then add some of that component back to the original.</p>
<p>If \(I\) is the original image, \(G\ast I\) its smoothed version, and \(\alpha\) a positive strength parameter, the sharpened image \(S\) is</p><div class="math">\[S=I+\alpha\,(I-G\ast I).\]</div>
<p>The term in parentheses emphasizes fast brightness changes. Adding it increases the contrast at edges, which makes the image appear crisper.</p>'''+
    table(['Image component','Effect of high-pass addition'],[['Constant background','Unchanged: its high-pass component is zero'],['Visible edge','Larger contrast around the transition'],['Fine measurement noise','Often amplified along with edges'],['Information entirely absent from the data','Not recovered by this operation']], 'Unsharp masking changes contrast, not the measurement')+
    r'''<p>This does not establish that the microscope resolved new molecular detail. The operation has no independent observation of the true structure. It boosts components already present in the recorded image, including their errors. If the measurement entirely lost a feature, contrast enhancement cannot determine what it was.</p>
<p>Large \(\alpha\) makes that problem visible: noise becomes stronger, and bright or dark halos may appear around edges. Those halos can look like additional structure even though they were produced by the filter.</p>
<p>It is helpful to distinguish <strong>edge sharpness</strong> from <strong>resolution</strong>. Sharpness concerns the appearance of a transition; resolution concerns whether nearby structures can be distinguished from the available measurements. A pleasing sharpened image may help interpretation, but it is not a measurement of newly acquired resolving power.</p>''',
    '28–30',['09'],['unsharp masking','noise amplification','sharpness versus resolution'],['l07-q05'])

PCA_POINTS=[(-3,-2.4),(-2,-1.7),(-1,-1.0),(0,0.2),(1,1.1),(2,1.9),(3,2.1)]
PCA_MEAN=sum(p[1] for p in PCA_POINTS)/len(PCA_POINTS)
PCA_POINTS=[(x,y-PCA_MEAN) for x,y in PCA_POINTS]
def pca_svg(angle=38):
    u=(cos(angle*pi/180),sin(angle*pi/180))
    length=min(145/max(abs(u[0]),.001),95/max(abs(u[1]),.001))
    body='<text x="180" y="20" text-anchor="middle">Centered image measurements</text><path d="M30 135H335M180 35V230" stroke="#b0bcb5"/>'
    body+=f'<path d="M{180-length*u[0]:.1f} {135+length*u[1]:.1f}L{180+length*u[0]:.1f} {135-length*u[1]:.1f}" stroke="{GREEN}" stroke-width="3"/>'
    for x,y in PCA_POINTS:
        a=x*u[0]+y*u[1];qx=a*u[0];qy=a*u[1]
        body+=f'<path d="M{180+37*x:.1f} {135-37*y:.1f}L{180+37*qx:.1f} {135-37*qy:.1f}" stroke="#b39b81" stroke-dasharray="3 3"/><circle cx="{180+37*x:.1f}" cy="{135-37*y:.1f}" r="4.7" fill="{BLUE}"/>'
    body+='<text x="331" y="158" text-anchor="end">Feature 1</text><text x="17" y="43">Feature 2</text>'
    return svg('Projecting two-dimensional measurements onto a candidate principal component',body,250)

add(7,7,'Compress two measurements into one',
    '<p>Two brightness measurements from each cell vary together: plotted as points, they form a narrow diagonal cloud. You may store one number per cell. Why is projection onto the cloud’s long direction usually better than keeping only the first brightness measurement?</p>',
    r'''<p><strong>Principal component analysis</strong>, or PCA, finds a low-dimensional description of how a dataset varies. In this example, every cell is represented by a point with two coordinates. Although the points occupy a plane, most lie near one line.</p>
<p>First subtract the dataset’s mean point, so the cloud is centered at the origin. Then choose a line that passes through that origin. Each point can be approximated by its closest point on the line. Its location along the line is specified by just one number.</p>'''+
    lab('pca','Choose a projection direction',pca_svg(),
        '<label>Candidate line angle <input data-control="angle" type="range" min="0" max="90" value="38" step="1"></label>',
        'Rotate the line and compare the squared reconstruction errors.',
        'Blue points are centered measurements. Dashed segments show what is lost when each point is projected onto the green line.')+
    r'''<p>The <strong>first principal component</strong> is the direction that minimizes the total squared distances from points to that line. Equivalently, it preserves the greatest variance—the greatest spread of values—after projection. For a narrow diagonal cloud, that direction is close to the diagonal.</p>
<p>Keeping only the first original measurement uses a horizontal direction whether or not that fits the data. Projection onto the long direction combines information from both measurements, usually giving smaller reconstruction errors in this example.</p>
<p>For a real image, the coordinates are all its pixel values, potentially millions of them. PCA applies the same idea in that much larger space. Additional principal components capture remaining variation and are chosen perpendicular to earlier components. This describes the training data’s variation; it does not, by itself, decide which variation is biologically important.</p>''',
    '31–34',['09','19'],['PCA','centering','projection','variance and reconstruction'],['l07-q01'])

add(7,8,'PCA finds variation, not diagnoses',
    '<p>A collection of cell images differs mainly in overall illumination; a subtle disease-related feature varies much less. A researcher keeps only the first two principal components and expects excellent disease classification. Why might that fail, even if the reconstructed images look accurate?</p>',
    r'''<p>PCA chooses directions that explain large amounts of variation across the images. It does not receive a special instruction that disease-related variation matters more than illumination. A large brightness change can therefore dominate the first components even when it is biologically irrelevant.</p>
<p>To apply PCA, represent each image as a vector \(\boldsymbol I\) containing its pixel values. A reconstruction using two components has the form</p>
<div class="math">\[\boldsymbol I\approx\boldsymbol M+k_1\boldsymbol P_1+k_2\boldsymbol P_2.\]</div>
<p>Here \(\boldsymbol M\) is the mean image, \(\boldsymbol P_1,\boldsymbol P_2\) are the two principal-component patterns, and the scalars \(k_1,k_2\) say how much of each pattern to use for this particular image.</p>'''+
    table(['Variation across images','Likely PCA treatment'],[['Large illumination differences','May dominate early components'],['Large differences in cell position','May dominate unless images are aligned'],['Small diagnostic structure','May be relegated to later components']], 'Large variance and diagnostic usefulness are different criteria')+
    r'''<p>Keeping only the first two coefficients can reproduce most pixels well while losing the small diagnostic feature. A low average reconstruction error does not guarantee that the information needed for a particular classification task was retained.</p>
<p>This is why preprocessing and validation matter. Align images when corresponding structures should be compared, and handle illumination consistently when it is a nuisance. Then assess whether the retained coefficients distinguish the groups of interest using examples not used to fit the representation.</p>
<p>PCA can also reduce noise if the important signal occupies a few dominant components and noise mainly occupies the rest. That benefit follows from assumptions about this dataset; it is not a universal property of throwing away components. The same discarded component can contain irrelevant noise in one application and essential biology in another.</p>''',
    '32–36',['09','19'],['PCA on images','classification','reconstruction versus relevance'],['l07-q07'])


add(8,1,'A better sensor cannot replace a lens',
    '<p>A microscope designer removes the lenses and installs a sensor with extremely small pixels, arguing that enough pixels will reveal tiny objects. Why does this fail? What two jobs do the lenses perform?</p>',
    r'''<p>A light microscope measures light reflected from or transmitted through a specimen. To form an image, it must preserve information about <strong>where the detected light came from</strong>.</p>
<p>Light from one specimen point spreads in many directions. Without suitable imaging optics, it reaches many detector positions; light from other specimen points overlaps with it. Making the detector pixels smaller samples this mixture more finely, but does not restore the missing correspondence between specimen locations and detector locations.</p>'''+
    figure('A lens directs light from different specimen points to distinct image locations',
      '<text x="45" y="22" text-anchor="middle">Specimen</text><text x="180" y="22" text-anchor="middle">Lens</text><text x="315" y="22" text-anchor="middle">Sensor</text>'
      '<ellipse cx="180" cy="100" rx="13" ry="65" fill="#edf3f7" stroke="#94aab6"/><path d="M330 35V170" stroke="#53645d" stroke-width="4"/>'
      '<path d="M35 60L180 45L330 145M35 60L180 155L330 145" fill="none" stroke="#22644e" stroke-width="2"/>'
      '<path d="M35 140L180 45L330 55M35 140L180 155L330 55" fill="none" stroke="#3067a3" stroke-width="2"/>'
      '<circle cx="35" cy="60" r="5" fill="#22644e"/><circle cx="35" cy="140" r="5" fill="#3067a3"/><circle cx="330" cy="145" r="5" fill="#22644e"/><circle cx="330" cy="55" r="5" fill="#3067a3"/>',
      'Idealized ray sketch: different source locations are mapped to different image locations. Real optics produce finite spots rather than mathematical points.',190)+
    r'''<p>The lenses have two related jobs. <strong>Focusing</strong> directs much of the light from one specimen point toward one image location. <strong>Magnification</strong> makes the resulting spatial pattern large enough for the detector or eye to sample usefully.</p>
<p>Neither job is equivalent to adding pixels. If an optical image is already blurred, dividing it into more pixels gives more measurements of that blur. Likewise, enlarging the displayed picture does not create new independent detail.</p>
<p>This distinction leads to two different limitations: inadequate detector sampling and inadequate optical resolution. Better sensor sampling helps the first. Better focusing helps avoid unnecessary blur, but even a perfectly made, perfectly focused light microscope faces a wave-physics limit on its point-image size. That is the diffraction limit, developed in the next questions.</p>''',
    '5–7',['09'],['image formation','focusing','magnification versus sampling'])

add(8,2,'Finding one protein among thousands of types',
    '<p>You want to locate a particular receptor in a living cell. Why might attaching a fluorophore be more useful than merely increasing magnification? Why should the fluorescent signal still be interpreted with care?</p>',
    r'''<p>Magnification makes the recorded image larger, but it does not tell us which observed feature is a receptor of the desired type. Many cellular molecules are intermixed, and ordinary light microscopy generally cannot resolve the shape of an individual protein.</p>
<p><strong>Fluorescence microscopy</strong> adds molecular specificity. A fluorescent molecule, or <strong>fluorophore</strong>, is attached to the molecules of interest. When illuminated at a suitable excitation wavelength, it emits light at a different wavelength. Optical filters can preferentially collect that emitted light while rejecting much of the illumination.</p>'''+
    figure('Excitation light and fluorescence emission are different signals',
      '<path d="M25 67H125" stroke="#3067a3" stroke-width="5"/><path d="M115 59L128 67L115 75" fill="none" stroke="#3067a3" stroke-width="3"/>'
      '<circle cx="180" cy="85" r="35" fill="#e6ece8" stroke="#82998c"/><circle cx="199" cy="61" r="12" fill="#87c88b"/>'
      '<path d="M223 67H325" stroke="#22644e" stroke-width="5"/><path d="M315 59L328 67L315 75" fill="none" stroke="#22644e" stroke-width="3"/>'
      '<text x="66" y="41" text-anchor="middle">Excitation</text><text x="288" y="41" text-anchor="middle">Emission</text>'
      '<text x="180" y="146" text-anchor="middle">Receptor + attached fluorophore</text>',
      'The fluorophore supplies the detectable label. The observed position belongs directly to the label, which is attached to the target.',170)+
    r'''<p>The useful result is a map of the labeled population, rather than a general image in which every molecule looks similar. An isolated fluorescent molecule can be detected as a bright spot even when its physical size is much smaller than the optical resolution limit. Detecting its presence does not mean resolving its internal structure.</p>
<p>Labels also introduce possible perturbations. A large fluorescent protein tag can alter the target’s motion, interactions or localization. A small-molecule fluorophore is less bulky, but attaching it can require additional chemistry. The measurement therefore needs to be interpreted as the behavior of the labeled specimen.</p>
<p>Fluorescence answers “where are these labeled molecules?” especially well. It does not automatically reveal their atomic structure, prove that all copies were labeled, or establish that tagging left their biological behavior unchanged.</p>''',
    '8–13',['09','10'],['fluorescence','excitation and emission','specific labeling','tag perturbation'],['l08-q01'])


def spots_plot(separation=2):
    pts=[(-5+i/20,exp(-((-5+i/20-separation/2)**2)/2)+exp(-((-5+i/20+separation/2)**2)/2)) for i in range(201)]
    singles=[(-5+i/20,exp(-((-5+i/20-separation/2)**2)/2)) for i in range(201)]
    return plot('Two blurred point sources overlap as separation decreases',[(singles,BLUE),(pts,GREEN)],'Position (spot-width units)','Recorded brightness',-5,5,0,2)

add(8,3,'Two molecules become one bright spot',
    '<p>Two fluorescent molecules move closer together. Each remains equally bright, yet the microscope image changes from two peaks to one broad peak. Why? Would increasing digital magnification separate them again?</p>',
    r'''<p>A point source does not become an infinitely small point in a microscope image. Because light behaves as a wave, even ideal focusing produces a spread-out pattern. For ideal circular optics, this is an <strong>Airy pattern</strong>, with a central bright region and weaker surrounding rings.</p>
<p>The image of one source is the <strong>point spread function</strong>. With multiple sources, these patterns overlap and add. When sources are sufficiently far apart, the combined image shows distinct peaks. At small separations, the patterns merge, making the two-source interpretation difficult or impossible without additional information.</p>'''+
    lab('spots','Overlap of two point responses',spots_plot(),
        '<label>Source separation (spot-width units) <input data-control="separation" type="range" min="0" max="6" value="2" step="0.2"></label>',
        'Separation = 2 spot-width units. Green is the sum of both equally bright sources.',
        'Blue shows one source’s contribution. Gaussian curves approximate the central optical spots here; this is a schematic, not an exact Airy-pattern resolution calculation.')+
    r'''<p>This is optical blurring expressed as convolution: the ideal source distribution is convolved with the point spread function. Fine details are suppressed, so the microscope acts as a <strong>low-pass filter</strong>.</p>
<p>Digital magnification stretches the already recorded pattern. It does not change the original overlap or add missing measurements, so it cannot by itself restore the separation. Smaller detector pixels have the same limitation once the optical pattern is adequately sampled.</p>
<p>The familiar roughly 200-nanometer scale for conventional visible-light microscopy is a useful course-level reference, not a universal number independent of the optics and wavelength. The key distinction is between seeing that fluorescent material is present and resolving two nearby emitters as separate objects.</p>''',
    '14–18',['09','10'],['point spread function','Airy pattern','diffraction-limited resolution','optical convolution'],['l06-q03','l08-q01'])

add(8,4,'Change the wavelength or enlarge the picture?',
    '<p>Two microscopes have the same numerical aperture. One uses light with twice the wavelength of the other. Which can distinguish closer objects? Compare this with doubling magnification while keeping wavelength and optics unchanged.</p>',
    r'''<p>The <strong>diffraction limit</strong> depends on the wavelength of the radiation and how effectively the optical system collects and focuses it. Shorter wavelengths permit a smaller point-image spread.</p>
<p>A useful approximate relation for the smallest distinguishable spacing \(d\) is</p><div class="math">\[d\approx\frac{\lambda}{2\,\mathrm{NA}}.\]</div>
<p>Here \(\lambda\) is the wavelength and \(\mathrm{NA}\) is the <strong>numerical aperture</strong>, a measure of the range of light directions collected by the lens, including the surrounding medium. Different resolution criteria use somewhat different numerical factors; the proportional dependence is the important point here.</p>'''+
    table(['Change, with other factors fixed','Approximate effect on minimum spacing'],[['Double the wavelength','Spacing doubles: worse resolution'],['Double numerical aperture','Spacing halves: better resolution'],['Double display magnification','No change in optical spacing limit']], 'Smaller minimum spacing means better resolution')+
    r'''<p>Therefore the shorter-wavelength microscope can distinguish objects at roughly half the spacing. The longer-wavelength instrument may produce an equally large displayed image, but its optical blur corresponds to a larger region of the specimen.</p>
<p>Increasing numerical aperture also helps, although it is physically constrained and cannot be increased indefinitely. Visible wavelengths are hundreds of nanometers, which explains why ordinary visible-light microscopy does not directly show the detailed structure of proteins only a few nanometers across.</p>
<p>Moving to X-rays or electrons makes much shorter wavelengths available, but changes the experimental tradeoffs, including radiation damage and whether living specimens can be observed. Better resolution is one requirement; keeping the relevant biology observable is another.</p>''',
    '16–21',['09','10'],['wavelength scaling','numerical aperture','resolution versus magnification'],['l08-q03'])

add(8,5,'Locate a center more precisely than a spot’s width',
    '<p>An isolated fluorophore produces a spot about 200 nm wide, but software estimates its position much more precisely than 200 nm. Has the software violated the diffraction limit? Why is the same task harder when many neighboring fluorophores are on?</p>',
    r'''<p><strong>Resolution</strong> asks whether nearby objects can be distinguished. <strong>Localization</strong> asks where a particular object is. These are related but different inference problems.</p>
<p>If you know that one isolated emitter produced the spot, you can fit the expected point-spread shape to the measured brightness values and estimate its center. The spot can be broad while its center is well determined, because many detected photons provide information about that same position.</p>'''+
    figure('A broad spot can have a well-defined center',
      '<path d="M25 145H335" stroke="#a5b2ab"/><path d="M30 145C95 145 120 140 140 95S165 43 180 43S205 52 220 95S265 145 330 145" fill="none" stroke="#3067a3" stroke-width="3"/>'
      '<path d="M180 31V156" stroke="#22644e" stroke-width="2" stroke-dasharray="5 4"/>'
      '<path d="M130 170H230M130 164V176M230 164V176" stroke="#62716b" stroke-width="2"/>'
      '<text x="180" y="20" text-anchor="middle">Estimate the center of one emitter</text><text x="180" y="196" text-anchor="middle">Spot width ≠ center uncertainty</text>',
      'Knowing that only one emitter contributes is essential information. The schematic does not assign a numerical localization precision.',215)+
    r'''<p>This does not make the optical spot narrower. It uses a constrained model—one source of known approximate spot shape—to estimate a position. More photons and lower background generally improve the estimate, while imperfect knowledge of the point spread function or specimen motion can limit it.</p>
<p>When many nearby emitters are simultaneously active, their spots overlap. The software must then infer both how many emitters exist and where they are. Several arrangements may explain similar recorded patterns, making the problem much harder.</p>
<p>This distinction explains two useful applications. At low labeling density, successive frames can support <strong>single-molecule tracking</strong>, provided spots can be associated correctly across time. In localization-based super-resolution, the experiment instead arranges for only a sparse subset of densely labeled molecules to glow in each frame, making each individual localization problem easier.</p>''',
    '13, 22–23',['09','10'],['localization versus resolution','point-spread fitting','single-molecule tracking'],['l08-q02','l08-q03'])


def activation_svg(frame=0):
    positions=[(55,66),(79,72),(102,78),(125,84),(148,91),(172,99),(197,107),(220,114),(246,122),(271,130),(295,138)]
    body='<text x="180" y="20" text-anchor="middle">'+('All emitters active' if frame==0 else 'Sparse frame' if frame<4 else 'Combined localizations')+'</text>'
    for i,(x,y) in enumerate(positions):
        if frame==0 or frame==4 or i%3==frame-1:
            if frame!=4:
                for rad,op in [(26,.09),(18,.16),(10,.25)]:
                    body+=f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{GREEN}" opacity="{op}"/>'
            body+=f'<circle cx="{x}" cy="{y}" r="{3 if frame==4 else 2}" fill="{GREEN}"/>'
    body+='<text x="180" y="191" text-anchor="middle">Same underlying labeled arrangement</text>'
    return svg('Sparse activation separates overlapping fluorescent emitters across frames',body,210)

add(8,6,'Why blinking can improve the final image',
    '<p>A specimen contains too many closely spaced fluorophores to resolve them all at once. STORM or PALM deliberately keeps most dark in each raw frame. Why does collecting less light from fewer molecules at once help produce a more detailed final image?</p>',
    r'''<p>The obstacle is overlapping point-spread patterns. If all closely spaced fluorophores glow together, several source arrangements can produce similar blurred images. Simply averaging more copies of that same dense image does not remove this ambiguity.</p>
<p><strong>Single-molecule localization microscopy</strong> changes the measurement. Each frame contains only a sparse subset of active emitters, so their spots overlap much less. Software estimates the center of each isolated spot and records those coordinates.</p>'''+
    lab('activation','Separate emitters over time',activation_svg(),
        '<label>View <select data-control="frame"><option value="0">All emitters at once</option><option value="1">Sparse frame 1</option><option value="2">Sparse frame 2</option><option value="3">Sparse frame 3</option><option value="4">Combined localizations</option></select></label>',
        'All emitters are active: their broad spots overlap.',
        'Switch among the sparse frames, then inspect the combined coordinates. This idealized example cycles through three disjoint subsets; real experiments require many more frames.')+
    r'''<p>Different subsets become active in successive frames. Combining the estimated coordinates builds a detailed map of the labeled arrangement. <strong>STORM</strong> and <strong>PALM</strong> use different experimental activation strategies, but share this computational principle.</p>
<p>The final map has more information than any individual frame because the experiment separated otherwise overlapping contributions in time. The ordinary diffraction limit has not become false: the data now include controlled changes in which emitters are active, along with a sparse-source assumption.</p>
<p>There is a practical cost. Collecting enough frames takes time. If the specimen changes substantially during collection, the combined map can mix different structures or smear moving molecules. Increasing the number of active emitters per frame can speed collection, but makes overlapping spots harder to separate. This creates a real tradeoff between spatial detail, temporal resolution and reconstruction reliability.</p>''',
    '22–23',['10','19'],['STORM','PALM','sparse activation','temporal-resolution tradeoff'],['l08-q05'])

add(8,7,'STED suppresses light instead of merely focusing it',
    '<p>A STED microscope uses a diffraction-limited excitation spot followed by a ring-shaped depletion beam. Why can it obtain finer spatial information than scanning the excitation spot alone? How does this differ from sparse-activation localization?</p>',
    r'''<p>Scanning an ordinary excitation spot alone does not evade diffraction: the spot illuminates a finite region, and fluorescence can come from anywhere within it. Making more scan measurements does not by itself specify which nearby molecule emitted each photon.</p>
<p><strong>Stimulated emission depletion</strong>, or STED, adds a second beam that suppresses the detectable fluorescence from much of the excited region. This beam is arranged with a central minimum, so a much smaller central region remains able to contribute fluorescence to the measurement.</p>'''+
    figure('STED reduces the region allowed to emit detected fluorescence',
      '<circle cx="70" cy="86" r="40" fill="#c4e7c7"/><circle cx="188" cy="86" r="40" fill="none" stroke="#e8b3ab" stroke-width="22"/><circle cx="306" cy="86" r="11" fill="#4c9c65"/>'
      '<text x="70" y="151" text-anchor="middle">Excite</text><text x="188" y="151" text-anchor="middle">Deplete ring</text><text x="306" y="151" text-anchor="middle">Signal region</text>'
      '<text x="180" y="22" text-anchor="middle">Suppression outside the center</text>',
      'Schematic regions, not beam-intensity measurements. Scan the small effective emitting region to build the image.',180)+
    r'''<p>The key is therefore not a magically perfect focusing lens. It is the additional experimental control over <strong>where detectable emission is permitted</strong>. At each scan position, the signal is associated with that small effective region, and the measurements are assembled into an image.</p>
<p>Localization methods such as STORM and PALM instead activate sparse emitters and estimate their positions from broad spots. STED uses spatially patterned excitation and depletion. Both supply additional information through controlled measurements, but the mechanism differs.</p>
<p>The lecture groups STED with patterned-illumination approaches. Keep it distinct from conventional <strong>structured-illumination microscopy</strong>, which uses changing sinusoidal patterns and computational combination. Merely knowing that a method uses more than one light pattern is not enough to explain its resolution gain; identify what extra spatial information or emission control the pattern provides.</p>''',
    '22–24',['10','19'],['STED','depletion','patterned illumination','comparison with localization'],['l08-q04','l08-q06'])

add(8,8,'Choose a microscope for the biological question',
    '<p>You need to follow where a particular receptor moves in a living cell. Electron microscopy offers much finer spatial resolution than ordinary fluorescence microscopy. Does that automatically make it the better choice? State what each approach would help or hinder.</p>',
    r'''<p>The relevant measurement is not simply “the highest-resolution image.” It is the changing position of a <strong>specific molecular type in a living specimen</strong>. Those requirements determine which experimental limitations matter.</p>
<p>Electrons have much shorter wavelengths than visible light, so electron microscopes can reveal much finer spatial detail. However, the conventional electron-microscopy methods discussed here use conditions such as vacuum and substantial electron exposure that do not preserve a living cell for ordinary live tracking.</p>'''+
    table(['Requirement','Fluorescence microscopy','Conventional electron microscopy'],[['Identify a particular protein','A specific attached label helps','High detail alone does not identify every molecular type'],['Observe living-cell motion','Possible with suitable conditions','Generally incompatible with the required preparation and exposure'],['Very fine ultrastructure','Limited; super-resolution can help','A major strength']], 'Choose according to what must be measured')+
    r'''<p>Fluorescence microscopy can selectively reveal the receptor through its attached fluorophore. At sufficiently low active-emitter density, individual spots can be localized and linked across frames to estimate trajectories. High density, motion during exposure and missing detections make that computational association harder.</p>
<p>Super-resolution fluorescence may improve spatial detail, but a reconstruction requiring many raw frames can reduce temporal resolution. Bright illumination can also damage the specimen, and the label can perturb the receptor. These limitations must be balanced against the motion timescale being studied.</p>
<p>For this question, fluorescence is usually the natural starting point because specificity and live dynamics are essential. Electron microscopy could answer a complementary question about fine structure in prepared samples. A method’s strength on one axis—spatial resolution—does not automatically make it best for every biological objective.</p>''',
    '9–13, 18–23',['09','10'],['method selection','electron versus fluorescence microscopy','live dynamics','spatial versus temporal resolution'],['l08-q02','l08-q05','l08-q06'])


def flux_counts_svg(left=80):
    right=100-left
    body='<rect x="22" y="34" width="147" height="102" rx="8" fill="#e1efe6"/><rect x="191" y="34" width="147" height="102" rx="8" fill="#edf2f7"/>'
    body+='<path d="M180 31V139" stroke="#71877a" stroke-dasharray="4 4"/>'
    for side,count in [(0,left),(1,right)]:
        for i in range(count):
            body+=f'<circle cx="{33+side*169+(i%10)*13}" cy="{44+(i//10)*9}" r="2.5" fill="{GREEN if side==0 else BLUE}"/>'
    body+=f'<text x="95" y="23" text-anchor="middle">{left} molecules</text><text x="264" y="23" text-anchor="middle">{right} molecules</text>'
    body+=f'<text x="180" y="162" text-anchor="middle">{left/10:g} rightward; {right/10:g} leftward</text>'
    body+='<text x="180" y="190" text-anchor="middle">Expected crossings in one interval</text>'
    return svg('Unequal populations produce net movement even with equal crossing probabilities',body,210)

add(9,1,'Random motion can have a predictable net flow',
    '<p>Each molecule is equally likely to move left or right, yet a concentrated patch spreads into its surroundings. How can an unbiased random walk produce net movement from high concentration to low concentration?</p>',
    r'''<p>Molecules in a fluid constantly collide with surrounding molecules. Their directions change unpredictably, producing <strong>Brownian motion</strong>. A simple model takes a random step in a new direction at each time interval.</p>
<p>Equal probabilities for one molecule do not mean equal numbers of molecules crossing a boundary in opposite directions. The side with more molecules has more opportunities for crossings.</p>'''+
    lab('fluxcounts','Unbiased molecules, unequal totals',flux_counts_svg(),
        '<label>Molecules on the left <input data-control="left" type="range" min="0" max="100" value="80" step="5"></label>',
        'Each molecule has a 10% crossing probability during this illustrative interval. Expected net flow: 6 molecules to the right.',
        'The total stays at 100 molecules. Dots represent groups of four approximately; labels give the exact populations. Compare the equal-concentration case.')+
    r'''<p>For example, if 80 molecules are on the left and 20 on the right, and each has a 10% chance of crossing during a short interval, we expect 8 crossings rightward and 2 leftward. The <strong>net</strong> expected transfer is 6 to the right, although individual molecules still move both ways.</p>
<p>As the populations become more equal, the expected imbalance in crossings decreases. At equal concentrations, molecules keep moving, but opposing flows balance on average. Equilibrium is therefore compatible with constant molecular motion.</p>
<p>This connects the two descriptions of diffusion used in the lecture. The <strong>particle view</strong> describes individual random trajectories. The <strong>continuum view</strong> describes how concentrations change when many such trajectories are combined. Neither requires molecules to sense a concentration gradient or deliberately move toward emptier space.</p>
<p>The argument assumes comparable mobility on both sides and no directed force or impermeable barrier. Those additional features can change the model and must be specified when they matter.</p>''',
    '7–13, 22–24',['10','11','19'],['Brownian motion','random walk','net flux','particle and continuum views'],['l08-q08'])

add(9,2,'Zero average displacement does not mean no motion',
    '<p>A molecule starts at zero and takes three independent steps, each equally likely to be +1 or −1. Its mean displacement is zero. Does this mean it usually stays at its starting point? Use the possible endpoints to explain.',
    r'''<p>The <strong>displacement</strong> is the final position minus the starting position. A rightward displacement is positive; a leftward displacement is negative. Their average can cancel even when every individual molecule has moved.</p>
<p>There are eight equally likely sequences of three left/right choices. All three rightward steps lead to +3; two rightward and one leftward step lead to +1 in three different orders. The corresponding leftward cases have the same probabilities.</p>'''+
    table(['Endpoint','Number of step sequences','Probability'],[['−3','1','1/8'],['−1','3','3/8'],['+1','3','3/8'],['+3','1','1/8']], 'After exactly three unit-length steps')+
    r'''<p>Zero is not even a possible endpoint after three steps. The mean is zero because positive and negative endpoints balance. Writing \(\mathbb E\) for the average over many independent repetitions,</p>
<div class="math">\[\mathbb E[x_3]=\frac{-3-3+3+3}{8}=0.\]</div>
<p>Here \(x_3\) is displacement after three steps, and the repeated ±1 outcomes have been grouped in the numerator. To measure spreading without cancellation, square each displacement before averaging:</p>
<div class="math">\[\mathbb E[x_3^2]=\frac{9+3+3+9}{8}=3.\]</div>
<p>This is the <strong>mean-squared displacement</strong>, or MSD. Squaring makes both leftward and rightward movements contribute positively. Its positive value reveals spreading that the signed mean hides.</p>
<p>Do not interchange “square of the mean” and “mean of the squares.” The square of the mean here is zero, while the mean of the squares is three. They answer different questions: net directional displacement versus the amount of spatial spreading.</p>''',
    '13–17',['10'],['expectation','endpoint multiplicity','mean-squared displacement'],['l09-q01'])


def walk_svg(n=10):
    body='<path d="M40 28V169H346" fill="none" stroke="#98aaa0"/><text x="40" y="18">Probability</text>'
    for k in range(n+1):
        x=2*k-n;p=comb(n,k)/2**n
        px=40+(x+30)/60*306;h=p/.5*141
        body+=f'<rect x="{px-3:.2f}" y="{169-h:.2f}" width="6" height="{h:.2f}" fill="{GREEN}"/>'
    for x in [-30,0,30]:
        px=40+(x+30)/60*306
        body+=f'<text x="{px}" y="190" text-anchor="middle">{x}</text>'
    body+='<text x="31" y="174" text-anchor="end">0</text><text x="31" y="36" text-anchor="end">0.5</text><text x="193" y="215" text-anchor="middle">Displacement (step-length units)</text>'
    return svg('Exact endpoint distribution of an unbiased one-dimensional random walk',body,230)

add(9,3,'Four times as long is not four times as far',
    '<p>An unconfined, unbiased random walker is observed for four times as many steps. Does its typical distance from the start increase by a factor of four? Explain what happens to the mean, mean-squared displacement and width of its endpoint distribution.</p>',
    r'''<p>Random steps sometimes reinforce earlier motion and sometimes undo it. Distance from the starting point therefore does not grow like the distance traveled along a straight path.</p>
<p>For independent one-dimensional steps of length \(L\), each equally likely to be leftward or rightward, the position after \(N\) steps satisfies</p>
<div class="math">\[\mathbb E[x_N]=0,\qquad \mathbb E[x_N^2]=NL^2.\]</div>
<p>Here \(x_N\) is displacement and \(\mathbb E\) averages over repeated walks. The first equation says there is no preferred direction. The second says the squared spread grows in proportion to the number of steps.</p>'''+
    lab('walk','The distribution broadens while its center stays fixed',walk_svg(),
        '<label>Number of steps <input data-control="steps" type="range" min="3" max="30" value="10" step="1"></label>',
        '10 steps: mean = 0, mean-squared displacement = 10, RMS distance = 3.16 step lengths.',
        'Bars are exact endpoint probabilities, not one simulated trajectory. Some endpoints are impossible because the number of left/right steps fixes their parity.')+
    r'''<p>Taking the square root of the MSD gives the <strong>root-mean-square distance</strong>, \(L\sqrt N\). It describes a characteristic distance from the start. It is not the path length and is not exactly the mean absolute distance.</p>
<p>Multiplying \(N\) by four therefore multiplies the MSD by four but the RMS distance by only two. The signed mean remains zero. After many steps, the endpoint distribution approaches a bell-shaped Gaussian, centered at zero with increasing width.</p>
<p>This square-root growth is why diffusion becomes inefficient over long distances: reaching a characteristic distance ten times larger requires about one hundred times as long, rather than ten times as long.</p>''',
    '16–20',['10','11','19'],['MSD scaling','RMS distance','Gaussian endpoint distribution'],['l09-q02'])

add(9,4,'The dimension changes the diffusion calculation',
    '<p>A membrane protein and a freely moving intracellular protein have the same diffusion coefficient. Will they have the same mean-squared displacement after the same time? Explain the dimension factor and why diffusion over ten times the distance takes about one hundred times as long.',
    r'''<p>The <strong>diffusion coefficient</strong> \(D\) measures how rapidly a population spreads. It has units of distance squared per time, such as \(\mu\mathrm m^2/\mathrm s\); it is not an ordinary velocity measured in distance per time.</p>
<p>For unconfined, isotropic diffusion, each independent spatial direction contributes \(2Dt\) to the mean-squared displacement after elapsed time \(t\). “Isotropic” means the diffusion coefficient is the same in each direction.</p>'''+
    table(['Motion','Available dimensions','Mean-squared displacement'],[['Along a straight track','1',r'\(2Dt\)'],['Within a locally flat membrane','2',r'\(4Dt\)'],['Freely through a volume','3',r'\(6Dt\)']], 'The contributions from independent coordinates add')+
    r'''<p>A membrane protein therefore has MSD \(4Dt\), while the freely moving protein has MSD \(6Dt\), under these idealized assumptions. Neither has a preferred direction. The larger value in three dimensions comes from adding motion in an extra coordinate.</p>
<p>More generally, with \(d\) spatial dimensions, the RMS distance is</p><div class="math">\[r_{\mathrm{rms}}=\sqrt{2dDt}.\]</div>
<p>Here \(r_{\mathrm{rms}}\) is a characteristic displacement magnitude. Rearranging gives \(t=r_{\mathrm{rms}}^2/(2dD)\). Thus ten times the target RMS distance requires one hundred times the elapsed time if \(d\) and \(D\) stay fixed.</p>
<p>For example, in three dimensions with \(D=5\,\mu\mathrm m^2/\mathrm s\), an RMS displacement of 1 μm corresponds to about 0.033 s; 10 μm corresponds to about 3.3 s. These are spreading timescales, not exact first-arrival times at a target. Confinement, directed transport and obstacles can invalidate the unconfined model.</p>''',
    '12, 18–20',['10','11'],['diffusion coefficient','dimensionality','units','distance–time scaling'],['l09-q03'])

add(9,5,'Changing the simulation clock changes the physics',
    '<p>A one-dimensional diffusion simulator moves each molecule left or right by a fixed length at every step. You halve the time represented by each step but keep the step length unchanged. Have you merely improved time resolution, or changed the simulated diffusion?',
    r'''<p>A diffusion simulation must connect its random spatial steps to physical time. Let \(L\) be the fixed magnitude of each unbiased one-dimensional step, and let \(\Delta t\) be the physical time represented by a step.</p>
<p>After total time \(t\), the simulator has taken \(N=t/\Delta t\) steps. Since the MSD after \(N\) steps is \(NL^2\),</p>
<div class="math">\[\mathbb E[x(t)^2]=\frac{tL^2}{\Delta t}=2Dt.\]</div>
<p>The last equality defines the diffusion coefficient for this model:</p><div class="math">\[D=\frac{L^2}{2\Delta t}.\]</div>'''+
    table(['Setting','Step duration','Step length','Effective diffusion'],[['Original',r'\(\Delta t\)',r'\(L\)',r'\(D\)'],['Unchanged spatial step',r'\(\Delta t/2\)',r'\(L\)',r'\(2D\)'],['Same physical diffusion',r'\(\Delta t/2\)',r'\(L/\sqrt2\)',r'\(D\)']], 'More computational steps must be paired with smaller displacements')+
    r'''<p>Halving \(\Delta t\) while keeping \(L\) doubles \(D\). During the same physical second, the particle takes twice as many steps of the same size, so its MSD doubles. This is a different diffusion process, not merely a finer representation of the old one.</p>
<p>To preserve \(D\), reduce the step length by a factor of \(\sqrt2\), because the squared step length must shrink in the same proportion as the timestep. More generally, the typical displacement per step must scale as the square root of its duration.</p>
<p>A sufficiently fine timestep also matters for detecting encounters, reactions and boundaries. Preserving \(D\) is necessary for the correct spreading rate, but it does not by itself guarantee that those additional events are accurately resolved.</p>''',
    '17–19, 30–35',['10','11'],['diffusion timestep','random-walk calibration','physical versus numerical time'],['l09-q03','l09-q04'])


def slope_svg(slope=-2):
    pts=[(x/10,10+slope*x/10) for x in range(-20,21)]
    return plot('The concentration slope determines the sign of diffusive flux',[(pts,GREEN)],'Position x (μm)','Concentration (arbitrary units)',-2,2,0,20)

add(9,6,'Why Fick’s law has a minus sign',
    '<p>The concentration of a molecule falls as you move to the right. A student writes that the flux must be negative because the concentration slope is negative. What is wrong with that reasoning? What would happen if the concentration profile were flat?',
    r'''<p><strong>Flux</strong> measures net movement across a boundary per unit area and time. Choose rightward as the positive direction. More molecules on the left than the right create more left-to-right crossings than right-to-left crossings, so the net flux is positive.</p>
<p><strong>Fick’s first law</strong> expresses that relationship:</p><div class="math">\[J=-D\,\frac{\partial c}{\partial x}.\]</div>
<p>Here \(J\) is flux, \(D\) the diffusion coefficient, \(c\) concentration and \(x\) position. The partial derivative \(\partial c/\partial x\) is the local slope of concentration as position changes while time is held fixed.</p>'''+
    lab('slope','Concentration slope and flux point in opposite directions',slope_svg(),
        '<label>Concentration slope <input data-control="slope" type="range" min="-4" max="4" value="-2" step="0.5"></label>',
        'For D = 1 μm²/s, slope −2 concentration-units/μm gives flux +2 concentration-units·μm/s: rightward.',
        'Keep D fixed and reverse the concentration slope. The flux reverses, even though each molecule’s motion remains random.')+
    r'''<p>A negative slope means concentration decreases toward the right. The minus sign converts that negative slope into positive rightward flux. A positive slope gives negative leftward flux. A steeper slope gives a larger flux magnitude when \(D\) is unchanged.</p>
<p>For a flat concentration profile, the slope is zero and the net diffusive flux is zero. Molecules do not stop moving: opposing crossings simply balance on average.</p>
<p>Fick’s law is a continuum approximation appropriate to the diffusion regime, not a description of a single molecule’s next step. It predicts the average transfer from many random trajectories and relies on assumptions such as frequent collisions and the absence of an unmodeled directed drift.</p>''',
    '22–24',['10','11'],['Fick first law','gradient','flux sign','equilibrium motion'],['l09-q01','l09-q04'])

add(9,7,'Zero flux at a minimum, yet concentration rises',
    '<p>A smooth concentration profile has a rounded local minimum with positive curvature. Its slope is zero at the exact minimum, so Fick’s first law gives zero flux there. A student concludes the concentration cannot change there. Why is that conclusion wrong?',
    r'''<p>Fick’s first law describes the flow <em>across a location</em>. The concentration in a small region changes according to the difference between flow entering and flow leaving that region. Zero flux at its center does not imply zero inflow through both sides.</p>
<p>At a local minimum, concentration is higher on either side. Molecules flow toward the minimum from the left and from the right. The central region therefore gains molecules even though the flux changes direction and passes through zero at its center.</p>'''+
    figure('A low-concentration region receives diffusive flow from both neighbors',
      '<rect x="22" y="45" width="84" height="65" rx="7" fill="#d9eadd"/><rect x="138" y="45" width="84" height="65" rx="7" fill="#f1f5f2"/><rect x="254" y="45" width="84" height="65" rx="7" fill="#d9eadd"/>'
      '<text x="64" y="84" text-anchor="middle">High</text><text x="180" y="84" text-anchor="middle">Low</text><text x="296" y="84" text-anchor="middle">High</text>'
      '<path d="M108 77H133M127 71L134 77L127 83M251 77H227M233 71L226 77L233 83" fill="none" stroke="#22644e" stroke-width="3"/>'
      '<text x="180" y="151" text-anchor="middle">Inflow from both sides raises the center</text>',
      'A three-region schematic of a smooth concentration valley. The central concentration rises while nearby higher regions lose molecules.',180)+
    r'''<p>Conservation of molecules is written as \(\partial c/\partial t=-\partial J/\partial x\): concentration \(c\) rises when flux \(J\) decreases from the left side to the right side. Substituting \(J=-D\,\partial c/\partial x\), for constant \(D\), gives <strong>Fick’s second law</strong>:</p>
<div class="math">\[\frac{\partial c}{\partial t}=D\,\frac{\partial^2c}{\partial x^2}.\]</div>
<p>The second derivative describes how the slope changes with position. At this rounded valley it is positive, so concentration rises; at a rounded peak with negative curvature, concentration falls. The first derivative alone does not determine this change.</p>
<p>In three dimensions, curvature contributions from all three coordinate directions add. To predict an entire simulation, the initial concentration and boundary conditions must also be specified: a reflecting wall and a maintained reservoir produce different evolutions.</p>''',
    '25–28',['11'],['conservation','Fick second law','curvature','boundary conditions'],['l09-q06'])

add(9,8,'What a reaction–diffusion particle represents',
    '<p>A reaction–diffusion simulator represents each protein as one moving particle and allows nearby proteins to bind probabilistically. A colleague objects that it cannot describe binding without calculating every atom’s force. What can this model describe, and what information has it deliberately left out?',
    r'''<p>A <strong>reaction–diffusion model</strong> describes how molecular populations move and interact over cellular distances and times. It typically treats a molecule or a molecular complex as one particle, rather than explicitly representing all its atoms and surrounding water.</p>
<p>Particle motion is modeled as a random walk with a suitable diffusion coefficient. When particles approach one another, a reaction rule gives a probability of binding or another transformation. Bound partners can then be represented as one complex that diffuses and may later dissociate.</p>'''+
    figure('A reaction–diffusion model changes particle identities through binding and dissociation',
      '<circle cx="66" cy="72" r="15" fill="#8bbca0"/><circle cx="105" cy="72" r="12" fill="#91b3da"/><circle cx="266" cy="72" r="15" fill="#8bbca0"/><circle cx="286" cy="72" r="12" fill="#91b3da"/>'
      '<path d="M144 62H222M214 55L223 62L214 69M222 91H144M153 84L144 91L153 98" fill="none" stroke="#6b7b72" stroke-width="2"/>'
      '<text x="85" y="125" text-anchor="middle">Separate</text><text x="278" y="125" text-anchor="middle">Complex</text><text x="180" y="37" text-anchor="middle">Bind / dissociate</text>',
      'A reaction can mean reversible noncovalent binding; it need not form a new covalent bond.',155)+
    r'''<p>The model can predict quantities such as spatial concentration changes, encounter statistics and the distribution of signaling events—provided its diffusion and reaction rules are appropriate. Those rules can be informed by experiments or more detailed calculations.</p>
<p>What it does not directly explain is the atomic geometry of the binding interface, detailed conformational transitions or the microscopic forces that generated the chosen reaction rate. Those belong to a more detailed level, such as molecular dynamics. The simplified model gains access to much larger populations and longer times by summarizing that level.</p>
<p>Geometry still matters. Cell membranes and compartments can be represented as surfaces that constrain motion or permit particular interactions. Changing a boundary or reaction rule can change the predicted signal even with unchanged diffusion coefficients. Comparing such model predictions with experiments can test proposed cellular mechanisms.</p>''',
    '29–33',['11','19'],['reaction–diffusion','coarse particles','probabilistic reactions','model scope'],['l09-q01','l09-q05'])


def lowcopy_svg(n=1):
    # Probability of at least one independently successful activation with p = 0.5.
    prob=1-0.5**n
    return svg('An average molecule count need not predict an on-off response',
      '<text x="180" y="22" text-anchor="middle">One interval; each molecule activates</text><text x="180" y="43" text-anchor="middle">independently with probability ½</text>'
      f'<rect x="43" y="74" width="{274*(1-prob):.2f}" height="41" fill="#e5e9e6"/><rect x="{43+274*(1-prob):.2f}" y="74" width="{274*prob:.2f}" height="41" fill="#69a681"/>'
      f'<text x="180" y="144" text-anchor="middle">No activation: {(1-prob)*100:.1f}%</text><text x="180" y="171" text-anchor="middle">At least one: {prob*100:.1f}%</text>',195)

add(9,9,'Half a molecule is not a typical cell',
    '<p>A signaling region contains very few molecules. A continuum simulation predicts half an activated molecule on average and a smooth weak response, but real cells tend to show either no response or a strong one. Why might a stochastic particle model help, and when would the continuum approach be preferable?',
    r'''<p>A <strong>continuum simulation</strong> divides space into small volumes called voxels and stores concentrations of each molecular species. It updates those concentrations using diffusion between neighboring voxels and reactions within each voxel. The usual deterministic version produces the same result from the same initial conditions.</p>
<p>A <strong>stochastic particle simulation</strong> instead follows individual particles and randomly samples motion and reaction events. Repeated simulations can differ, just as otherwise similar cells can differ.</p>'''+
    lab('lowcopy','Average counts can hide distinct outcomes',lowcopy_svg(),
        '<label>Available molecules <input data-control="count" type="range" min="1" max="8" value="1" step="1"></label>',
        'With one molecule, 50% of runs have no activation and 50% have one. The average is 0.5 activated molecules.',
        'Illustrative one-interval model: each molecule activates independently with probability ½. A response occurs if at least one activates.')+
    r'''<p>Half an activated molecule can be a valid <em>average across cells</em>, but no individual cell contains half of that molecule. If activation triggers an all-or-nothing response, inserting the average count into the response rule can miss the mixture of distinct outcomes. In general, a response to an average need not equal the average response.</p>
<p>Particle simulations preserve discrete copy numbers and event variability, making them useful when low counts or rare events matter. They cost more because many individual positions, encounters and reactions must be tracked.</p>
<p>When each relevant region contains many molecules, relative fluctuations are often less important. Concentrations can then approximate the behavior well, and a continuum model is often much faster. The relevant count is local: a large total population does not guarantee many molecules in every voxel. Hybrid approaches can use different representations where different levels of detail are needed.</p>''',
    '30–35',['11','19'],['stochastic versus deterministic','voxel concentration','low-copy effects','simulation tradeoffs'],['l09-q07','l09-q08'])


SOURCE_ISSUES = [
    'Lecture 9 slide 3 and transcript 11 explicitly say the exam emphasizes high-level concepts and optional material is not examinable. Optional gamma-correction, Gray–Scott implementation and whole-cell simulator details are omitted.',
    'Lecture 8 slides 22–24 group STED with patterned illumination. The teaching distinguishes STED depletion from conventional sinusoidal structured-illumination microscopy.',
    'Transcript 10 describes PALM labels as antibodies. The deck avoids repeating this error and teaches the shared sparse-activation/localization principle instead.',
    'The microscopy slides use approximately 200 nm as a conventional visible-light resolution scale. The deck treats this as approximate, dependent on wavelength, aperture and resolution criterion, not a universal hard number.',
    'Lecture 9 slide 19 calls L an average displacement. The random-walk equations here specify a fixed step magnitude in 1D; a zero signed average displacement is not substituted into the diffusion-coefficient formula.',
    'All plots and numerical experiments are original instructional examples, not measured microscopy data. Gaussian spot profiles are explicitly labeled approximations rather than exact Airy patterns.',
]
