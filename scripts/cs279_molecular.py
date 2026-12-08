"""CS279 lectures 2–5. Original questions, worked teaching, and SVG illustrations.

Source page numbers refer to the supplied 2026 PDF page, not transcript order.
All numerical demonstrations are explicitly simplified teaching models.
"""
from html import escape
from math import exp, sin, cos, pi

QUESTIONS = []


def add(lecture, n, title, question, answer, pages, transcripts, concepts, requires=()):
    QUESTIONS.append(dict(id=f'l{lecture:02d}-q{n:02d}', lecture=lecture,
                         title=title, question=question, answer=answer,
                         sources=[dict(lecture=lecture, pages=pages, transcripts=transcripts)],
                         concepts=concepts, requires=list(requires)))


def fig(title, body, caption='', height=205):
    return (f'<figure class="figure"><svg viewBox="0 0 360 {height}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title>'
            '<g font-family="system-ui,sans-serif" font-size="16" fill="#24483d">'
            + body + '</g></svg>'
            + (f'<figcaption>{caption}</figcaption>' if caption else '') + '</figure>')


def text(x, y, label, **attrs):
    a=' '.join(f'{k.replace("_", "-")}="{escape(str(v))}"' for k,v in attrs.items())
    return f'<text x="{x}" y="{y}" {a}>{escape(label)}</text>'


def line(x1,y1,x2,y2,stroke='#739a8a',width=3,**attrs):
    a=' '.join(f'{k.replace("_", "-")}="{escape(str(v))}"' for k,v in attrs.items())
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}" {a}/>'


def circle(x,y,r=8,color='#357c69'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def table(head, rows, caption=''):
    return '<div class="table-wrap"><table>'+('<caption>'+caption+'</caption>' if caption else '')+'<thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'


def lab(kind, title, visual, controls, output):
    return f'<section class="lab" data-molecular="{kind}" aria-label="{escape(title)}"><h3>{title}</h3>{visual}<div class="lab-controls">{controls}</div><p class="lab-output" aria-live="polite">{output}</p></section>'


def range_control(name, label, minimum, maximum, value, step=1):
    return f'<label>{label} <output data-value="{name}">{value}</output><input type="range" data-control="{name}" min="{minimum}" max="{maximum}" value="{value}" step="{step}" aria-label="{label}"/></label>'


def chart(title, xs, ys, xlabel, ylabel, caption='', yrange=None, second=None):
    xmin,xmax=min(xs),max(xs); ymin,ymax=yrange or (min(0,min(ys)),max(ys)*1.12 or 1)
    def path(values):
        return ' '.join(('M' if i==0 else 'L')+f'{45+280*(x-xmin)/(xmax-xmin):.2f},{160-120*(y-ymin)/(ymax-ymin):.2f}' for i,(x,y) in enumerate(zip(xs,values)))
    body=line(45,28,45,160,width=1)+line(45,160,330,160,width=1)
    body+=f'<path data-series="primary" d="{path(ys)}" fill="none" stroke="#237961" stroke-width="3"/>'
    if second is not None: body+=f'<path data-series="secondary" d="{path(second)}" fill="none" stroke="#b5642f" stroke-width="2" stroke-dasharray="5 3"/>'
    body+=text(45,181,f'{xmin:g}')+text(320,181,f'{xmax:g}',text_anchor='end')+text(185,201,xlabel,text_anchor='middle')+text(10,18,ylabel)
    body+=text(37,161,f'{ymin:g}',text_anchor='end')+text(37,43,f'{ymax:g}',text_anchor='end')
    return fig(title,body,caption,210)


def nodes_diagram(title, groups, caption=''):
    n=len(groups); w=318/n
    b=''
    for i,(label,sub) in enumerate(groups):
        x=15+i*w
        b+=f'<rect x="{x}" y="35" width="{w-9}" height="88" rx="9" fill="{["#e4f0e8","#e8edf7","#f7ecdf"][i%3]}"/>'
        for j,s in enumerate(label.split('|')): b+=text(x+(w-9)/2,61+j*20,s,text_anchor='middle',font_weight='600')
        b+=text(x+(w-9)/2,105,sub,text_anchor='middle')
    return fig(title,b,caption,145)


def geometry_fig():
    b=text(14,22,'Same bonds; different torsion')
    for shift,pts in [(0,[(24,105),(70,75),(116,105),(153,76)]),(176,[(24,105),(70,75),(116,105),(137,140)])]:
        for a,z in zip(pts,pts[1:]): b+=line(a[0]+shift,a[1],z[0]+shift,z[1])
        for x,y in pts:b+=circle(x+shift,y)
    b+=text(94,177,'Conformation A',text_anchor='middle')+text(271,177,'Conformation B',text_anchor='middle')
    return fig('Four-atom chains with identical connectivity and different geometry',b,'Schematic projection: the final atom rotates around the central bond; covalent connectivity stays fixed.')


def hydro_fig():
    b=''
    for offset,mode in [(0,'Water-facing'),(180,'Lipid-facing')]:
        b+=f'<rect x="{offset+8}" y="25" width="164" height="145" rx="12" fill="{ "#e4eff8" if offset==0 else "#f6ead7"}"/>'
        b+=f'<circle cx="{offset+90}" cy="96" r="48" fill="#fff" stroke="#ccd8ce"/>'
        for a in range(0,360,60): b+=circle(offset+90+42*cos(a*pi/180),96+42*sin(a*pi/180),8,'#397b9a' if offset==0 else '#b77c3d')
        for x,y in [(80,88),(101,96),(83,110)]:b+=circle(offset+x,y,8,'#b77c3d')
        b+=text(offset+90,192,mode,text_anchor='middle')
    return fig('Protein surfaces depend on the surrounding solvent',b,'Blue: polar surface groups. Ochre: hydrophobic groups. A membrane-facing surface can be hydrophobic; this cross-section is schematic.',220)


def secondary_fig():
    b=text(15,21,'α helix')+text(188,21,'β sheet')
    pts=[(70+26*sin(i*.36),42+i*2.7) for i in range(43)]
    b+='<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'" fill="none" stroke="#357c69" stroke-width="7"/>'
    for y in range(58,145,24):b+=line(52,y,84,y+17,'#b27540',2,stroke_dasharray='4 3')
    for x in (216,282):b+=line(x,42,x,153,width=10)
    for y in range(53,150,22):b+=line(222,y,276,y,'#b27540',2,stroke_dasharray='4 3')
    b+=text(180,188,'Dashed: backbone hydrogen bonds',text_anchor='middle')
    return fig('Backbone hydrogen bonds organize helices and sheets',b,'The covalent backbone stays continuous. Hydrogen bonds stabilize repeated spatial arrangements; the sketch omits individual atoms.')


def hinge_structure():
    b=text(90,24,'Unbound: open',text_anchor='middle')+text(270,24,'Bound: closed',text_anchor='middle')
    for hinge,left,right in [((90,135),(43,66),(137,66)),((270,135),(248,66),(292,66))]:
        b+=line(*hinge,*left,stroke='#357c69',width=34,stroke_linecap='round')
        b+=line(*hinge,*right,stroke='#5986a1',width=34,stroke_linecap='round')
        b+=circle(*hinge,8,'#24483d')
    b+=circle(270,81,9,'#b5743b')+line(270,91,270,169,'#b5743b',1.5,stroke_dasharray='3 3')
    b+=text(270,190,'Ligand',text_anchor='middle')
    return fig('A ligand can favor closure around a hinge in the same protein',b,
               'A binding event can favor a different conformation without changing the amino acid sequence.',205)


def sequence_fold_comparison():
    query='AVDKLGTFRA'; template='SIENLGAYKT'
    b=text(12,28,'Query')+text(12,56,'Template')
    for i,(a,z) in enumerate(zip(query,template)):
        x=107+23*i
        if a==z:b+=f'<rect x="{x-9}" y="10" width="18" height="52" rx="4" fill="#dcefe1"/>'
        b+=text(x,28,a,text_anchor='middle',font_family='monospace')
        b+=text(x,56,z,text_anchor='middle',font_family='monospace')
    pts=[(31,157),(39,122),(65,114),(88,138),(115,150),(137,135),(126,107),(99,98),(78,120),(70,161)]
    for shift,col in [(0,'#357c69'),(180,'#5986a1')]:
        coords=[(x+shift+(2*sin(i) if shift else 0),y+(3*cos(i) if shift else 0)) for i,(x,y) in enumerate(pts)]
        b+='<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in coords)+'" fill="none" stroke="'+col+'" stroke-width="4"/>'
        for x,y in coords:b+=circle(x,y,4,col)
    b+=text(90,194,'Query backbone',text_anchor='middle')+text(270,194,'Template backbone',text_anchor='middle')
    return fig('Aligned sequences with two matching positions above similar backbone shapes',b,
               'Schematic homologs: two of ten positions match, while their overall backbone arrangements remain similar.',210)


def representation_fig():
    b=text(90,24,'Residue beads',text_anchor='middle')+text(270,24,'Atoms and bonds',text_anchor='middle')
    pts=[(29,125),(62,76),(102,111),(140,71)]
    for a,z in zip(pts,pts[1:]):b+=line(*a,*z)
    for (x,y),label in zip(pts,'ALGS'):
        b+=circle(x,y,13,'#357c69')+text(x,y+5,label,text_anchor='middle',fill='#ffffff')
    ring=[(256+37*cos(i*pi/3),108+37*sin(i*pi/3)) for i in range(6)]
    for a,z in zip(ring,ring[1:]+ring[:1]):b+=line(*a,*z,stroke='#5986a1',width=2.5)
    b+=line(*ring[0],326,108,stroke='#5986a1',width=2.5)
    for x,y in ring:b+=circle(x,y,10,'#5986a1')+text(x,y+5,'C',text_anchor='middle',fill='#ffffff')
    b+=circle(326,108,11,'#aa6548')+text(326,113,'O',text_anchor='middle',fill='#ffffff')
    b+=text(90,184,'Protein chain',text_anchor='middle')+text(270,184,'Non-protein molecule',text_anchor='middle')
    return fig('A chain of amino-acid beads versus a molecule with a ring and a branch',b,
               'Residue beads hide atomic detail. An atom-and-bond graph can express different connectivity; hydrogens are omitted.',200)


add(2,1,'One sequence, several structures',r'''<p>Two structures of the same protein have different shapes. One was measured with a ligand bound, the other without it. Must one structure be wrong? Explain what a structural picture does—and does not—tell us.</p>''',r'''
<p><strong>A protein is a moving molecule.</strong> Its atoms continually change position. A <strong>conformation</strong> is one precise arrangement of those atoms; the word <strong>structure</strong> often describes an experimentally inferred, representative arrangement. A deposited model is therefore not a claim that every copy has exactly those coordinates at every instant.</p>
'''+hinge_structure()+r'''
<p>The amino acid sequence specifies a chain with particular chemical properties. Those properties determine which interactions are favorable, but interactions also involve <strong>surrounding water, ions, lipids, and binding partners</strong>. A bound ligand can stabilize an arrangement that was less common without the ligand. Temperature and solution conditions can also change the population of conformations.</p>
<p>The <strong>Protein Data Bank (PDB)</strong> stores experimentally determined biomolecular structures. Such a structure is inferred from experimental measurements through a computational reconstruction or fitting process. It is not a direct photograph of every atom, and its interpretation depends on resolution and experimental conditions.</p>
<p>Both structures can therefore be useful and correct for their respective conditions. To judge a proposed functional change, compare the molecule, bound partners, conditions, and reliability of the changing region. A still picture can suggest a mechanism, but it does not by itself reveal the order, speed, or probability of the motions connecting two shapes.</p>
''','5–12',['02'],['conformation','structural ensembles','PDB','environment'])

add(2,2,'Same chemistry, different geometry',r'''<p>A program stores every covalent bond in a protein but no atom coordinates. Another stores coordinates. Can the first determine the protein’s shape? What extra information does the second contain?</p>''',r'''
<p><strong>Chemical connectivity and three-dimensional geometry answer different questions.</strong> Connectivity says which atoms are linked by covalent bonds. It can be represented as a graph: atoms are vertices, and bonds are edges. That graph does not say where the atoms lie in space.</p>
'''+geometry_fig()+r'''
<p>Geometry specifies each atom’s position. For \(N\) atoms, Cartesian coordinates require \(3N\) numbers: one \(x\), \(y\), and \(z\) coordinate per atom. Collecting these numbers into the vector \(\boldsymbol{x}\) specifies a conformation in a chosen coordinate frame.</p>
<p>A different description uses <strong>internal coordinates</strong>. Two atoms define a bond length; three connected atoms define a bond angle; four connected atoms define a torsion, or dihedral, angle. The torsion measures rotation about the middle bond, comparing the planes containing the first three and last three atoms. Changing a torsion can move a long section of chain while preserving the bonds.</p>
<p>Many different conformations can therefore share exactly the same chemical graph. This is why a sequence or bond diagram does not directly supply a folded shape. Conversely, viewers often infer ordinary covalent bonds from atom identities and plausible distances when displaying a coordinate file; most PDB coordinate records do not explicitly list every bond.</p>
<p>Coordinates alone also need atom identities and correspondence to be chemically interpretable. A list of unlabeled points would not tell us which point is carbon, which is oxygen, or which residue each belongs to.</p>
''','15–25, 64',['02','03'],['connectivity','Cartesian coordinates','internal coordinates','torsion'],['l02-q01'])

add(2,3,'A backbone that folds without breaking',r'''<p>A protein folds while its bond lengths change very little. How can the whole molecule change shape so much? Why do protein models often describe the backbone using two angles per residue?</p>''',r'''
<p>A protein has a repeating <strong>backbone</strong> with the atom pattern nitrogen–alpha carbon–carbonyl carbon. Each alpha carbon carries a side chain; the side chain differs across amino acid types. Amino acids linked into a chain are called <strong>residues</strong>, and the link between residues is a peptide bond.</p>
'''+fig('The main adjustable backbone torsions',text(24,28,'Repeating protein backbone')+line(34,90,116,90)+line(116,90,198,90)+line(198,90,280,90)+circle(34,90)+circle(116,90)+circle(198,90)+circle(280,90)+text(34,116,'N',text_anchor='middle')+text(116,116,'Cα',text_anchor='middle')+text(198,116,'C',text_anchor='middle')+text(280,116,'N',text_anchor='middle')+text(74,70,'φ',text_anchor='middle')+text(156,70,'ψ',text_anchor='middle')+text(239,70,'ω',text_anchor='middle')+text(237,150,'peptide bond',text_anchor='middle'),'φ and ψ are rotations around consecutive backbone bonds. The peptide torsion ω is comparatively constrained.',180)+r'''
<p>Rotating around a bond changes the orientation of everything beyond it without requiring that bond to stretch. A succession of such rotations can turn an extended chain into a compact shape. The bond lengths and bond angles can stay approximately fixed even while the overall conformation changes dramatically.</p>
<p>The two major adjustable backbone torsions are \(\phi\), around the nitrogen–alpha-carbon bond, and \(\psi\), around the alpha-carbon–carbonyl-carbon bond. The third, \(\omega\), lies around the peptide bond. That bond is approximately planar and usually trans, so \(\omega\) is much less flexible. This makes two torsions per residue a useful approximate backbone description.</p>
<p>“Approximately” matters: real bond lengths and angles fluctuate, and exceptions to the usual peptide geometry exist. A full atomic model also needs side-chain geometry. Different preferred side-chain torsional arrangements are called <strong>rotamers</strong>. Fixing bond lengths and angles reduces a model’s computational search space; it does not imply the remaining rotations are independent or all physically possible.</p>
''','16–19, 25, 51–53',['02'],['backbone','residue','phi psi omega','rotamers'],['l02-q02'])

add(2,4,'Why some backbone angles are rare',r'''<p>A model gives every residue a random pair of backbone angles, each between −180° and 180°. Many atoms overlap. Why is drawing angles uniformly a poor way to generate a plausible protein, and what would a Ramachandran plot reveal?</p>''',r'''
<p>The two backbone torsions \(\phi\) and \(\psi\) are useful coordinates, but their possible values are <strong>constrained by the surrounding atoms</strong>. An atom occupies space. Some angle combinations bring nonbonded atoms much too close, creating strong repulsion; others allow favorable packing and hydrogen bonds.</p>
'''+fig('Schematic Ramachandran map',line(55,30,55,168,width=1)+line(55,168,315,168,width=1)+f'<ellipse cx="109" cy="63" rx="36" ry="20" fill="#d7e8f4"/><ellipse cx="139" cy="120" rx="27" ry="17" fill="#dcefe1"/>'+text(109,68,'β region',text_anchor='middle')+text(139,125,'α region',text_anchor='middle')+text(239,103,'often clashes',text_anchor='middle')+text(185,202,'φ (degrees)',text_anchor='middle')+text(15,18,'ψ (degrees)')+text(55,184,'−180')+text(315,184,'180',text_anchor='end')+text(47,37,'180',text_anchor='end')+text(47,168,'−180',text_anchor='end'),'Schematic favored regions for a typical residue; these are not precise experimental boundaries.',210)+r'''
<p>A <strong>Ramachandran plot</strong> places one torsion on each axis. A dot represents a residue’s angle pair. Alternatively, a density map shows which pairs occur often in observed protein structures. Helices and sheets occupy characteristic regions because each uses a repeated backbone geometry.</p>
<p>Uniform random sampling ignores these preferences, wasting many trials on very unfavorable structures. The amino acid identity also matters: a side chain changes which arrangements fit. Glycine’s small side chain permits more flexibility, whereas proline’s ring constrains its backbone.</p>
<p>The plot is useful both for proposing plausible local geometries and for checking a model. Many unusual angle pairs suggest a problem worth inspecting. An unusual pair is not an automatic proof of error: local interactions can sometimes support it, and real experimental evidence should be considered. Moreover, locally favorable angle pairs do not guarantee a globally correct fold; distant parts of the chain must also fit together.</p>
''','29, 38, 51–53',['02'],['Ramachandran plot','steric constraints','secondary structure geometry'],['l02-q03'])

add(2,5,'Packing a protein in water or a membrane',r'''<p>A soluble protein has mostly hydrophobic groups buried inside. A membrane protein exposes many hydrophobic groups on its outside. Does the second protein violate the physical principle that explains the first?</p>''',r'''
<p><strong>The relevant question is what surrounds each surface.</strong> Hydrophilic groups are polar or charged and can interact favorably with water. Hydrophobic groups are largely nonpolar and cannot replace water’s favorable hydrogen-bonding interactions as effectively. In water, hydrophobic surfaces tend to cluster and reduce their exposure to solvent: the <strong>hydrophobic effect</strong>.</p>
'''+hydro_fig()+r'''
<p>For a soluble protein, burying hydrophobic side chains in the interior often favors folding, while polar groups can remain exposed to water. A buried polar group can also be favorable if it makes suitable interactions inside the protein; the rule is a tendency, not a requirement for every residue.</p>
<p>A membrane has a hydrophobic interior formed by lipid tails. A membrane protein can expose hydrophobic side chains toward those tails while exposing polar groups toward water above and below the membrane, or toward a water-filled pore. The same chemistry gives different preferred surfaces because the surroundings differ.</p>
<p>This effect is a property of the <strong>whole protein–solvent system</strong>, including the possible arrangements and interactions of water. It should not be treated as an extra covalent bond between hydrophobic residues. It explains why stripping all water and lipids from a model can change the preferred conformation even when the protein sequence remains identical.</p>
<p>To evaluate a proposed structure, identify which parts face water, lipid, another protein, or a ligand before deciding whether a particular exposed group looks surprising.</p>
''','5, 33–38',['02'],['hydrophobic effect','solvent','membrane environment'],['l02-q01'])

add(2,6,'Why opposite charges cannot collapse together',r'''<p>Two atoms have opposite partial charges. Their electrostatic attraction becomes more favorable as their separation shrinks. Why do the atoms not occupy the same position? Where do hydrogen bonds fit into this picture?</p>''',r'''
<p>An atom can carry a <strong>partial charge</strong>: electrons are shared unevenly within a molecule, so its effective charge need not be a whole elementary charge. Opposite charges attract, and like charges repel. Electrostatic interactions act between atoms in the same molecule and in different molecules.</p>
'''+table(['Interaction','At shorter separation'],[['Opposite-charge electrostatics','Attraction becomes stronger'],['van der Waals repulsion','Rises very steeply if electron clouds overlap'],['Combined interaction','Can have a preferred finite separation']])+r'''
<p>Electrostatics is only one contribution. <strong>van der Waals interactions</strong> include a steep repulsion at very short distances and a weaker attraction at longer distances. The repulsion prevents atoms from occupying the same space. A favorable arrangement balances these effects with the other forces in the system.</p>
<p>A <strong>hydrogen bond</strong> forms when hydrogen attached to an electronegative donor, such as nitrogen or oxygen, interacts favorably with an <strong>acceptor</strong>: usually oxygen or nitrogen with an available lone pair of electrons. Both distance and alignment matter. Merely putting two polar atoms near each other does not ensure a favorable hydrogen bond.</p>
<p>In the molecular mechanics description used in these lectures, hydrogen bonding emerges largely from the combined electrostatic and van der Waals interactions of the relevant atoms. It is not necessary to add a separate “hydrogen bond” term to every force field. Other modeling approaches may choose an explicit geometry-dependent term.</p>
<p>The practical lesson is to evaluate the <strong>total interaction</strong>. A favorable charge pair can still be part of an unfavorable arrangement if atoms clash, covalent bonds are distorted, or favorable interactions with water are lost.</p>
''','26, 30–35',['02','03'],['partial charges','electrostatics','van der Waals','hydrogen bonding'],['l02-q02'])

add(2,7,'Similar local shapes in unrelated proteins',r'''<p>Two proteins with very different sequences both contain alpha helices and beta sheets. Why can these local patterns recur? Does recognizing these patterns determine the proteins’ full structures?</p>''',r'''
<p>Although amino acid side chains differ, protein chains share the same repeating backbone. Its carbonyl groups and nitrogen-bound hydrogens can form <strong>backbone hydrogen bonds</strong>. Repeated, favorable hydrogen-bond arrangements stabilize common local geometries called <strong>secondary structures</strong>.</p>
'''+secondary_fig()+r'''
<p>In an <strong>alpha helix</strong>, one stretch of chain coils, bringing backbone groups separated along the sequence into a repeated hydrogen-bonding pattern. In a <strong>beta sheet</strong>, two or more extended beta strands lie alongside one another, with hydrogen bonds between strands. Strands in a sheet need not be consecutive in the sequence.</p>
<p>These patterns recur because the backbone chemistry recurs. Side chains still influence which pattern a region prefers and how well it fits its surroundings. Regions linking the regular elements are often called <strong>loops</strong>; a loop need not be completely unstructured or unimportant.</p>
<p>Knowing the secondary structure leaves a major problem unsolved: how are the helices, sheets, and loops arranged relative to one another in three dimensions? Different overall folds can contain similar collections of secondary structures. Side-chain packing, hydrogen bonds, electrostatics, and solvent interactions help determine that larger arrangement.</p>
<p>Thus secondary structure is a valuable local constraint for prediction, but it is not a complete coordinate model. A correct prediction of “helix here, sheet there” can coexist with an incorrect arrangement of whole domains or an incorrect binding site.</p>
''','40–46',['02'],['alpha helix','beta sheet','secondary structure','loops'],['l02-q03','l02-q06'])

add(2,8,'Chains and domains are different descriptions',r'''<p>A protein has two polypeptide chains and three compact structural domains. Is that description inconsistent? If one domain moves relative to another, must either domain unfold?</p>''',r'''
<p>A <strong>chain</strong> is a chemical description: a continuous sequence of residues joined through peptide bonds. A <strong>domain</strong> is a structural description: a compact region with many internal contacts and relatively few contacts to other regions. These partitions answer different questions.</p>
'''+fig('One chain can contain multiple structural domains',f'<ellipse cx="86" cy="94" rx="59" ry="44" fill="#dcefe1"/><ellipse cx="265" cy="94" rx="59" ry="44" fill="#e2eaf7"/>'+ '<path d="M40 95 C65 40 95 150 125 93 C170 56 184 142 218 96 C242 38 269 150 307 92" fill="none" stroke="#357c69" stroke-width="5"/>'+text(86,166,'Domain 1',text_anchor='middle')+text(265,166,'Domain 2',text_anchor='middle')+text(180,30,'One continuous chain',text_anchor='middle'),'A flexible connecting region can allow domains to move while each retains its internal fold.')+r'''
<p>One chain can form several domains. Conversely, a compact domain can contain segments from more than one chain. A protein containing multiple chains is a molecular assembly; the number of chains therefore need not equal the number of domains.</p>
<p>Because domains have many internal contacts, they can preserve their shapes while their relative orientation changes through a more flexible connection. This distinction matters when interpreting function: a receptor or enzyme may change shape through domain motion without losing its internal secondary structure.</p>
<p>It also matters in structure prediction and comparison. Two models can agree closely within each domain but disagree about how the domains are arranged. A single whole-protein error number can hide that pattern; inspect both the domains and their relationship.</p>
<p>Domains are not defined by a universal sharp contact threshold in this course. They are useful structural units, not an instruction to cut a chain wherever a diagram changes color. Likewise, a covalent disulfide bridge between cysteine side chains can connect distant sequence positions or different chains, but it is a chemical link rather than a definition of a domain.</p>
''','48–49, 54',['02'],['domain','chain','multimer','domain motion','disulfide'],['l02-q07'])

add(2,9,'RNA secondary structure is not an alpha helix',r'''<p>A program predicts exactly which bases pair in an RNA. Another predicts only that a protein segment is alpha-helical. Are these equivalent descriptions of “secondary structure”? Has either program necessarily determined a complete three-dimensional structure?</p>''',r'''
<p>The phrase <strong>secondary structure</strong> has related but distinct meanings. For RNA, it usually specifies <strong>which bases pair</strong>. For proteins, it usually specifies recurring local backbone patterns such as alpha helices and beta sheets.</p>
'''+fig('RNA hairpin and its base pairing', '<path d="M92 166 L92 67 C92 8 236 8 236 67 L236 166" fill="none" stroke="#357c69" stroke-width="5"/>'+''.join(line(102,y,226,y,'#b27540',2,stroke_dasharray='4 3') for y in (70,97,124,151))+text(73,72,'G',text_anchor='end')+text(73,99,'A',text_anchor='end')+text(248,72,'C')+text(248,99,'U')+text(164,195,'Pairing ≠ complete 3D geometry',text_anchor='middle'),'One RNA strand can pair with itself to form a stem and loop. RNA can also pair across strands.',215)+r'''
<p>An RNA strand can fold back so that complementary regions pair within the same molecule. Typical pairs include guanine–cytosine and adenine–uracil. Pairing creates stems, but loops, junctions, and longer-range contacts still determine how these pieces assemble in space. A base-pair map is therefore an important constraint, not a complete three-dimensional model.</p>
<p>Protein secondary structure also leaves global arrangement unresolved. A list of helices and sheets does not specify their relative positions or all side-chain coordinates. Both predictions reduce the range of possible structures without fully solving it.</p>
<p>The same underlying physical interactions apply to proteins, nucleic acids, and other biomolecules. Their chemical connectivity changes which shapes are possible. DNA commonly forms a double helix; RNA has a wider variety of functional folded architectures. Glycans can have branched connectivity, while small-molecule ligands can change conformation on binding. A method designed around a uniform protein backbone may therefore need a different representation before it can model these other molecules well.</p>
''','55–63',['03'],['RNA secondary structure','nucleic acid folding','representation scope'],['l02-q02','l02-q07'])


def bond_lab():
    xs=[-.5+i*.01 for i in range(101)];ys=[20*x*x for x in xs]
    v=chart('Energy rises for both compression and stretching',xs,ys,'b − b₀ (Å)','U (arbitrary energy units)',yrange=(0,6))
    v=v.replace('</g>',circle(241,144,6,'#b5642f').replace('<circle','<circle data-marker="bond"')+'</g>')
    return lab('bond','Stretch or compress the bond',v,range_control('stretch','Change from natural length (Å)',-.5,.5,.2,.01),'At +0.20 Å, U = 20 × 0.20² = 0.80 energy units. The force pulls the stretched bond back.')


def bond_geometry():
    return fig('Bond length uses two atoms; bond angle uses three',
        text(14,22,'Stretch: two atoms')+text(191,22,'Bend: three atoms')
        +line(36,78,129,78)+circle(36,78)+circle(129,78)+text(82,64,'b',text_anchor='middle')
        +line(210,47,270,95)+line(270,95,327,47)
        +circle(210,47)+circle(270,95)+circle(327,47)
        +'<path d="M253 82 Q270 62 286 81" fill="none" stroke="#b5743b" stroke-width="2"/>'
        +text(270,64,'θ',text_anchor='middle'),
        'The length b changes a separation; the angle θ changes the geometry around the middle atom.',115)


def torsion_lab():
    xs=[i*3 for i in range(121)];ys=[1+cos(3*x*pi/180) for x in xs]
    return lab('torsion','Inspect the periodic preferences',chart('A torsional energy has repeated minima',xs,ys,'Torsion φ (degrees)','U / k',yrange=(0,2.4)),range_control('angle','Torsion angle (degrees)',0,360,60,1),'At 60°, U / k = 0. The same minimum recurs at 180° and 300°.')


def boltzmann_figure(t=.6):
    xs=[-2+i*.02 for i in range(201)]
    us=[1.6*(x*x-1)**2+.35*(x+2) for x in xs]
    weights=[exp(-u/t) for u in us];z=sum(weights)*.02;ps=[w/z for w in weights]
    def path(vals,ybase,yscale):return ' '.join(('M' if i==0 else 'L')+f'{44+70*(x+2):.2f},{ybase-yscale*v:.2f}' for i,(x,v) in enumerate(zip(xs,vals)))
    b=text(12,18,'Potential U(q): held fixed')+line(44,30,44,114,width=1)+line(44,114,324,114,width=1)
    b+='<path d="'+path(us,114,4.7)+'" stroke="#b5642f" stroke-width="2.5" fill="none"/>'
    b+=text(12,139,'Probability density p(q): changes with T')+line(44,150,44,228,width=1)+line(44,228,324,228,width=1)
    b+='<path data-series="boltzmann" d="'+path(ps,228,20)+'" stroke="#237961" stroke-width="3" fill="none"/>'
    b+=text(37,114,'0',text_anchor='end')+text(37,39,'16',text_anchor='end')
    b+=text(37,229,'0',text_anchor='end')+text(37,159,'3.5',text_anchor='end')
    b+=text(44,247,'−2')+text(324,247,'2',text_anchor='end')+text(184,267,'Conformation coordinate q (toy units)',text_anchor='middle')
    return fig('Temperature changes probabilities on a fixed double-well potential',b,'Curve area, not peak height alone, gives a state’s probability. This is a one-dimensional toy landscape, not a measured protein.',280)


def population_figure(t=1,g=4):
    b=text(20,25,'A: 1 arrangement, U = 0')+text(20,47,f'B: {g} arrangements, U = 1',data_population_label='')
    p=g*exp(-1/t)/(1+g*exp(-1/t))
    b+=line(45,180,325,180,width=1)+line(45,75,45,180,width=1)
    b+=f'<rect data-bar="a" x="85" y="{180-100*(1-p):.2f}" width="65" height="{100*(1-p):.2f}" fill="#357c69"/><rect data-bar="b" x="220" y="{180-100*p:.2f}" width="65" height="{100*p:.2f}" fill="#b5743b"/>'
    b+=text(117,199,'State A',text_anchor='middle')+text(252,199,'State B',text_anchor='middle')+text(37,84,'1',text_anchor='end')+text(37,183,'0',text_anchor='end')+text(17,67,'Probability')
    return fig('Summing probabilities across many conformations changes state populations',b,'Energy is in fixed toy units; the temperature control sets kBT in the same units.',220)


def alignment_figure(aligned=False):
    b=text(17,20,'Same four atoms, translated copy')+line(35,160,325,160,width=1)+line(35,35,35,160,width=1)
    pts=[(0,0),(1,0),(1,1),(0,1)]
    for shift,col in [(0,'#357c69'),(0 if aligned else 5,'#b5642f')]:
        coords=[(54+32*(x+shift),140-54*y) for x,y in pts]
        b+='<g'+(' data-align-copy="true"' if col=='#b5642f' else '')+'>'
        b+='<polyline points="'+' '.join(f'{x},{y}' for x,y in coords+[coords[0]])+'" fill="none" stroke="'+col+'" stroke-width="3"/>'
        for x,y in coords:b+=circle(x,y,5,col)
        b+='</g>'
    b+=text(54,180,'0')+text(214,180,'5')+text(185,202,'x (Å); y shown vertically',text_anchor='middle')
    return fig('RMSD can reflect translation instead of a shape change',b,'Green: reference. Ochre: identical shape shifted by 5 Å.',215)


add(3,1,'What does an energy landscape describe?',r'''<p>A protein with 1,000 atoms is drawn on a two-dimensional energy landscape. A student reads the horizontal axis as the physical position of the whole protein. What has the drawing simplified, and why is the lowest point not the whole structural story?</p>''',r'''
<p>A <strong>potential energy function</strong> assigns a number to a complete atomic arrangement:</p>
<div class="math">\[U(\boldsymbol{x}),\qquad \boldsymbol{x}=(x_1,y_1,z_1,\ldots,x_N,y_N,z_N).\]</div>
<p>Here \(N\) is the number of atoms, \(\boldsymbol{x}\) collects their \(3N\) coordinates, and \(U\) is the total potential energy. If solvent is modeled explicitly, its atoms belong in this vector too. A 1,000-atom system therefore has 3,000 positional coordinates, not one.</p>
'''+chart('A one-dimensional slice through a molecular energy landscape',[-2+i*.04 for i in range(101)],[1.6*((-2+i*.04)**2-1)**2+.35*((-2+i*.04)+2) for i in range(101)],'One conformation coordinate q','Potential energy (toy units)','A one-dimensional slice illustrates wells and barriers. It cannot display all coupled atomic motions.',yrange=(0,16))+r'''
<p>A landscape drawing usually illustrates a simplified coordinate, a slice, or a projection of this enormous space. Moving along the horizontal axis means changing the conformation, not necessarily translating the entire protein. A rigid translation in a uniform environment need not change its internal energy at all.</p>
<p>Low regions represent favorable arrangements, while barriers separate them. But at nonzero temperature atoms keep moving: a system does not simply select the lowest-energy conformation and stop. We must ask both how likely each arrangement is and how many arrangements belong to a recognizable structural state.</p>
<p>Also distinguish a <strong>local minimum</strong>, lower than its nearby surroundings, from the <strong>global minimum</strong>, lowest across the whole space. A local search may find the first without finding the second. Even the global potential-energy minimum alone does not determine the most populated state at ordinary temperatures.</p>
''','5–13, 31–37',['03','04'],['energy function','3N dimensional space','landscape','local and global minima'],['l02-q01','l02-q02'])

add(3,2,'Doubling a bond distortion',r'''<p>Two identical bonds are stretched from their natural length by 0.1 Å and 0.2 Å. A third is compressed by 0.2 Å. How do their stretching energies compare? Would the same reasoning apply to a small bond-angle distortion?</p>''',r'''
<p>Near its preferred length, a covalent bond is modeled by a <strong>quadratic energy</strong>:</p>
<div class="math">\[U_b=k_b(b-b_0)^2.\]</div>
<p>The actual bond length is \(b\), its natural length is \(b_0\), and the positive constant \(k_b\) measures stiffness. The lecture absorbs any conventional factor of \(1/2\) into \(k_b\). At \(b=b_0\), this contribution is minimal. Moving either way increases it.</p>
'''+bond_geometry()+bond_lab()+r'''
<p>Doubling the displacement multiplies its square by four. Thus the 0.2 Å stretch costs four times as much as the 0.1 Å stretch. Compression by 0.2 Å has the same energy as stretching by 0.2 Å in this approximation, because squaring removes the sign. The direction of the restoring force differs: it pushes compressed atoms apart and pulls stretched atoms together.</p>
<p>Three connected atoms also have a preferred angle. For small deviations, the analogous term is</p>
<div class="math">\[U_\theta=k_\theta(\theta-\theta_0)^2.\]</div>
<p>Here \(\theta\) is the actual angle, \(\theta_0\) the preferred angle, and \(k_\theta\) its stiffness, with consistent angle units. Doubling a small angular distortion again quadruples this term.</p>
<p>These are <strong>local approximations</strong>, not descriptions of unlimited stretching or chemical bond breaking. A complete molecular energy sums these terms over bonds and angles, then adds torsional, electrostatic, and van der Waals contributions.</p>
''','16–17, 22–23',['03'],['harmonic bond','bond bending','quadratic scaling'],['l03-q01'])

add(3,3,'Why torsion needs a different energy curve',r'''<p>A model uses \(U=k(\phi-\phi_0)^2\) for a freely rotatable torsion across its full 360° range. What is wrong with that choice? Why can a torsion have several preferred angles?</p>''',r'''
<p>A torsion angle describes rotation about a bond. After a full turn, the atomic arrangement is the same: 0° and 360° must have the same energy. A single quadratic centered on one angle fails this <strong>periodicity</strong>; it also cannot naturally describe several equivalent or distinct preferred rotations.</p>
'''+torsion_lab()+r'''
<p>The lecture models torsional energy using periodic cosine terms:</p>
<div class="math">\[U_\phi=\sum_n k_{\phi,n}\bigl[1+\cos(n\phi-\phi_n)\bigr].\]</div>
<p>Here \(\phi\) is the torsion; \(n\) controls how many repeats occur in a full turn; \(k_{\phi,n}\) controls each contribution’s strength; and \(\phi_n\) shifts its preferred angles. The summation adds whichever periodic terms the model uses. In mathematical evaluation, angle units must match the cosine convention.</p>
<p>For the illustration, \(U/k=1+\cos(3\phi)\). There are three minima per turn, at 60°, 180°, and 300°. Multiple preferences arise because rotating the bond changes how nearby groups pack and interact. Real force fields can combine several cosine terms rather than insisting that every torsion has this exact pattern.</p>
<p>A torsion’s preferred angle is not necessarily the angle that minimizes the entire protein’s energy. Rotating it also moves other atoms, changing nonbonded interactions and possibly creating clashes elsewhere. The torsional term is one part of a total-energy calculation, so a locally favorable rotation can still be globally unfavorable.</p>
''','18, 22–23',['03'],['periodic torsion potential','dihedral barriers','additive energy'],['l02-q03','l03-q02'])

add(3,4,'Which interaction survives at long distance?',r'''<p>To accelerate a molecular calculation, you propose ignoring all atom pairs beyond a fixed distance. Why is that generally safer for van der Waals interactions than for electrostatics? How do both interactions prevent a simple “closer is better” rule?</p>''',r'''
<p>For two atoms separated by distance \(r\), the lecture writes the electrostatic term, with physical constants absorbed into the units, as</p>
<div class="math">\[U_{\mathrm{elec}}(r)=\frac{q_iq_j}{r}.\]</div>
<p>The partial charges \(q_i\) and \(q_j\) determine the sign. Opposite charges give negative energy, becoming more favorable at shorter distance; like charges give positive energy and repel. Its magnitude decreases slowly, in proportion to \(1/r\).</p>
'''+table(['If distance doubles','Energy magnitude becomes'],[[r'Electrostatic term \(1/r\)','1/2 as large'],[r'van der Waals attraction \(1/r^6\)','1/64 as large'],[r'Short-range repulsion \(1/r^{12}\)','1/4096 as large']])+r'''
<p>The typical van der Waals form is</p>
<div class="math">\[U_{\mathrm{vdW}}(r)=\frac{A_{ij}}{r^{12}}-\frac{B_{ij}}{r^6}.\]</div>
<p>The positive parameters \(A_{ij}\) and \(B_{ij}\) depend on the atom types. The first term rises very steeply when atoms approach too closely; the second gives a weaker attraction at intermediate separations. Together they create a minimum at a finite separation.</p>
<p>At large distance, both van der Waals terms fade much faster than electrostatics. Many individually weak distant charge interactions can still matter in total, so simply cutting them off can create substantial errors. More careful approximations are normally needed for long-range electrostatics.</p>
<p>Forces are energy slopes, so their distance powers differ from those shown in the table; the same relative conclusion holds. At short distance, evaluate the sum of interactions: even opposite charges cannot overcome the steep repulsive penalty of overlapping atoms in this model.</p>
''','19–22',['03','05'],['Coulomb energy','Lennard-Jones potential','distance scaling'],['l02-q06'])

add(3,5,'Does a better contact guarantee a better structure?',r'''<p>A mutation improves a favorable charge contact by 4 energy units, but strains a bond by 2 units and creates a steric penalty of 5 units. Has the modeled conformation become more favorable? Why should even this total be treated as an approximation?</p>''',r'''
<p>A <strong>molecular mechanics force field</strong> estimates total potential energy by adding contributions. Improving one contact does not ensure the full arrangement improves. For the stated changes, the energy difference is \(-4+2+5=+3\) units: the mutated arrangement is less favorable under this model.</p>
'''+table(['Changed contribution','Mutant minus original'],[['Electrostatics','−4'],['Bond distortion','+2'],['van der Waals clash','+5'],['Total potential energy','+3']])+r'''
<p>The standard decomposition is</p>
<div class="math">\[U=U_{\mathrm{stretch}}+U_{\mathrm{bend}}+U_{\mathrm{torsion}}+U_{\mathrm{elec}}+U_{\mathrm{vdW}}.\]</div>
<p>Each symbol on the right means a sum of that kind of interaction over the appropriate bonds, angles, torsions, or atom pairs. Nonbonded pairs must be handled without double-counting, with any exclusions or adjustments prescribed by the force field.</p>
<p>The functional forms and parameters are <strong>approximations</strong>. Preferred bond lengths and stiffnesses can be informed by experiments and quantum calculations. Torsional parameters are often adjusted after other terms and can compensate for errors elsewhere. Consequently, a “physics-based” model is not a flawless transcription of physical law; knowledge from observed structures and experiments also enters it.</p>
<p>Finally, the arithmetic compares two specified conformations, not the complete stability of two proteins. A mutation can change which conformations are available, how solvent rearranges, and the probabilities of folded and unfolded states. Those questions require a free-energy comparison of appropriate states, not just the potential energy of one chosen coordinate model.</p>
''','13, 22–23',['03','04'],['force-field sum','parameterization','potential versus stability'],['l03-q02','l03-q03','l03-q04'])

add(3,6,'Turning energies into probabilities',r'''<p>A toy system has three equally sized conformational bins with energies \(0\), \(k_BT\), and \(2k_BT\). Are their probabilities proportional to \(1\), \(1/2\), and \(1/3\)? Calculate the correct probabilities and explain the role of normalization.</p>''',r'''
<p>At equilibrium and constant temperature, energy affects probability <strong>exponentially</strong>. For a discrete collection of equal-volume conformational bins, the Boltzmann distribution is</p>
<div class="math">\[p_i=\frac{e^{-U_i/(k_BT)}}{Z},\qquad Z=\sum_j e^{-U_j/(k_BT)}.\]</div>
<p>Here \(U_i\) is bin \(i\)’s energy, \(T\) is absolute temperature, \(k_B\) is Boltzmann’s constant, and \(Z\), the <strong>partition function</strong>, adds the unnormalized weights of all bins. Dividing by \(Z\) makes their probabilities sum to one.</p>
'''+table(['Energy','Weight','Probability'],[['0','1','0.665'],[r'\(k_BT\)',r'\(e^{-1}\approx0.368\)','0.245'],[r'\(2k_BT\)',r'\(e^{-2}\approx0.135\)','0.090']])+r'''
<p>In this example, \(Z=1+e^{-1}+e^{-2}\approx1.503\). The highest-energy bin is visited less often, but its probability is not zero. Doubling energy does not simply halve probability: adding a fixed energy difference multiplies the weight by a fixed exponential factor.</p>
<p>For continuous atomic coordinates, the analogous expression is a <strong>probability density</strong> \(p(\boldsymbol{x})=e^{-U(\boldsymbol{x})/(k_BT)}/Z\), with normalization by an integral. The probability of a finite region is the area or volume under that density over the region. An exact continuous coordinate has zero probability by itself.</p>
<p>This distribution describes an equilibrated ensemble. A short simulation started in one arrangement may not have explored enough of the landscape to reproduce it. The equation specifies the equilibrium target; it does not guarantee rapid access to every region.</p>
''','27–31',['03','04'],['Boltzmann distribution','partition function','density','equilibrium'],['l03-q01'])

add(3,7,'Heating a fixed energy landscape',r'''<p>Two conformations have a fixed energy difference. When the temperature increases, does the higher-energy conformation become less likely because the atoms move faster? Explain what happens to their relative probabilities and to the underlying energy curve.</p>''',r'''
<p>Let \(U_B-U_A=\Delta U>0\), so conformation B has higher potential energy than A. Taking the ratio of their Boltzmann probabilities cancels the shared normalization:</p>
<div class="math">\[\frac{p_B}{p_A}=\exp\!\left(-\frac{\Delta U}{k_BT}\right).\]</div>
<p>Here \(p_A\) and \(p_B\) are probabilities for equal-sized conformational bins, \(k_B\) is Boltzmann’s constant, and \(T\) is absolute temperature in kelvin. Increasing \(T\) makes the negative exponent closer to zero, so the ratio moves toward one. <strong>Higher-energy arrangements become less strongly suppressed relative to lower-energy ones.</strong></p>
'''+lab('boltzmann','Heat the same potential landscape',boltzmann_figure(),range_control('temperature','kBT (fixed toy energy units)',.2,3,.6,.1),'The potential curve is unchanged. At low temperature, probability concentrates near low-energy conformations.')+r'''
<p>For example, if the energy gap equals \(k_B T_0\) at some reference temperature \(T_0\), the ratio is \(e^{-1}\approx0.37\). At twice that temperature, the same gap gives \(e^{-1/2}\approx0.61\). B is still less likely per bin, but the difference is smaller.</p>
<p>In the illustration, the <strong>potential energy function is held fixed</strong>. Heating changes the Boltzmann distribution, not that curve’s barriers or minima. The probability peaks flatten and broaden because higher-energy neighboring arrangements become more accessible.</p>
<p>Do not confuse this with a free-energy landscape, which summarizes whole sets of arrangements and can itself depend on temperature. Also, a complete state’s population depends on its width as well as the probabilities of its individual conformations.</p>
''','28–34',['03','04'],['temperature','Boltzmann ratio','potential versus free-energy landscape'],['l03-q06'])

add(3,8,'A broad state defeats a deeper minimum',r'''<p>State A contains one conformational bin of energy 0. State B contains four equal-sized bins, each of energy 1 in fixed units. Can B be more populated even though every one of its bins has higher energy? What changes on cooling?</p>''',r'''
<p>A <strong>conformational state</strong> is a set of related atomic arrangements. Its population is the sum of their probabilities, so both <strong>energy and multiplicity</strong> matter. Many moderately favorable arrangements can outweigh one exceptionally favorable arrangement.</p>
<p>For this toy model, A has one Boltzmann weight of 1, while B has four weights of \(e^{-1/(k_BT)}\). Thus</p>
<div class="math">\[\frac{P(B)}{P(A)}=4e^{-1/(k_BT)}.\]</div>
<p>Here \(P(A)\) and \(P(B)\) are whole-state probabilities, \(k_B\) is Boltzmann’s constant, and \(T\) is absolute temperature in kelvin. The number 1 in the exponent is the energy gap in the specified units.</p>
'''+lab('population','Change temperature and state width',population_figure(),range_control('temperature','kBT (fixed toy energy units)',.2,3,1,.1)+range_control('multiplicity','Number of bins in state B',1,12,4,1),'At kBT = 1, P(A) = 40.5% and P(B) = 59.5%. Each B bin is less likely than A, but the four together win.')+r'''
<p>At \(k_BT=1\), the ratio is \(4/e\approx1.47\), so B has about 59.5% of the total population. At \(k_BT=0.25\), the ratio is \(4e^{-4}\approx0.073\), so A dominates. Cooling strengthens the penalty for B’s higher energy.</p>
<p>A wide energy well is the continuous version of having many bins. Its probability is an integral over the whole well, not merely the height of its probability-density peak. Solvent arrangements count too: many water configurations can belong to the same approximate protein state.</p>
<p>The multiplicity advantage is an elementary illustration of <strong>entropy</strong>. Real states contain conformations with a range of energies, so one must sum their individual weights rather than multiplying a single weight by a count unless that simplification is justified.</p>
''','31–37',['03','04'],['macrostate','microstate','multiplicity','entropy'],['l03-q06','l03-q07'])

add(3,9,'Reading a free-energy difference',r'''<p>At equilibrium, a protein spends 80% of its time in state A and 20% in state B. Which has lower free energy? Does that mean B is an incorrect structure, or that A contains the single lowest-potential-energy conformation?</p>''',r'''
<p><strong>Free energy assigns an energy-like score to a whole conformational state.</strong> In the lecture’s normalized convention,</p>
<div class="math">\[G_A=-k_BT\ln P(A).\]</div>
<p>Here \(G_A\) is A’s free energy, \(P(A)\) its equilibrium probability, \(T\) absolute temperature, and \(k_B\) Boltzmann’s constant. Because the logarithm increases with its input and the coefficient is negative, a more probable state has lower free energy. An alternative convention can add the same constant to all states; differences are unchanged.</p>
'''+table(['State','Population',r'Free energy divided by \(k_BT\)'],[['A','0.80',r'\(-\ln(0.80)\approx0.223\)'],['B','0.20',r'\(-\ln(0.20)\approx1.609\)']])+r'''
<p>Subtracting eliminates any shared reference:</p>
<div class="math">\[G_B-G_A=-k_BT\ln\frac{P(B)}{P(A)}=k_BT\ln4.\]</div>
<p>Therefore B is higher by about \(1.386k_BT\). That is a population preference, not a prohibition: the protein still occupies B one fifth of the time in this setup.</p>
<p>Nor does A need to contain the lowest potential-energy arrangement. Its advantage could come from a larger set of moderately favorable conformations, including more possible solvent arrangements. Potential energy evaluates an individual atomic arrangement; free energy captures the probability of a defined set of arrangements.</p>
<p>This is why predicting a typical protein structure is more naturally related to finding a favorable <em>state</em> than to selecting the single deepest point of the potential. State definitions must be kept consistent: arbitrarily combining two states changes the probability, and hence the free energy, of the newly defined set.</p>
''','31–37',['04'],['free energy','probability ratio','state definition'],['l03-q08'])

add(3,10,'A large RMSD without a structural change',r'''<p>You make an exact copy of a protein and translate every atom by 5 Å. A program reports an RMSD of 5 Å. Has the protein changed shape? Explain the calculation that gives a meaningful comparison.</p>''',r'''
<p><strong>Root mean squared deviation (RMSD)</strong> compares corresponding atom positions. For \(N\) atom pairs,</p>
<div class="math">\[\mathrm{RMSD}=\sqrt{\frac1N\sum_{i=1}^{N}\|\boldsymbol{r}_i-\boldsymbol{s}_i\|^2}.\]</div>
<p>The three-dimensional vectors \(\boldsymbol{r}_i\) and \(\boldsymbol{s}_i\) are the coordinates of corresponding atom \(i\) in the two structures. The squared length inside the sum adds the squared differences in the three coordinate directions. Average over atoms, then take the square root to recover a distance.</p>
'''+lab('alignment','Remove rigid translation',alignment_figure(),'<button type="button" data-control="align">Align the translated copy</button>','Before alignment: every atom is displaced by 5 Å, so RMSD = 5 Å despite identical shape.')+r'''
<p>In the example, every squared displacement is \(25\) Å², so their average is also 25 Å² and the RMSD is 5 Å. The calculation correctly reports a coordinate difference, but that difference is entirely due to translation.</p>
<p>For a shape comparison, first find a <strong>rigid rotation and translation</strong> that best superimpose the selected atom pairs, minimizing RMSD. Rigid alignment preserves each molecule’s internal geometry. Here it removes the translation exactly, giving zero RMSD.</p>
<p>The atom selection matters: backbone-only RMSD can remain small while side chains differ substantially, and solvent is usually excluded when comparing protein shapes. Atom correspondence must also be correct. Finally, squaring gives large deviations extra weight, so one moving domain or flexible loop can dominate a whole-protein RMSD even if the remaining structure agrees well.</p>
''','38',['04'],['RMSD','rigid alignment','atom correspondence'],['l02-q08','l03-q01'])


def force_figure(q=.5):
    xs=[-1.2+i*.024 for i in range(101)]
    v=chart('Force points toward lower potential energy',xs,[x*x for x in xs],'Position q (toy length units)','U (toy energy units)',yrange=(0,1.8))
    x=45+280*(q+1.2)/2.4;y=160-120*q*q/1.8
    mark=circle(x,y,6,'#b5642f').replace('<circle','<circle data-marker="force"')
    return v.replace('</g>',mark+'</g>')


def timescale_figure():
    return fig('A small timestep requires a long sequence of updates',
        text(20,25,'Target: 1 microsecond of motion')
        + ''.join(f'<rect x="{22+i*33}" y="66" width="25" height="28" rx="4" fill="#dcefe1"/>' for i in range(8))
        + text(288,87,'…')+text(180,127,'500,000,000 sequential updates',text_anchor='middle',data_steps='')
        +text(180,153,'at 2 femtoseconds per update',text_anchor='middle',data_dt=''),
        'The boxes represent consecutive updates; each needs the coordinates from the previous step.',175)


add(4,1,'Zero force does not mean zero motion',r'''<p>An atom reaches a local minimum of the potential energy while moving. A student says it must stop because the force there is zero. What does Newton’s law actually predict, and how does an MD program obtain the force?</p>''',r'''
<p><strong>Force changes velocity; it does not directly set velocity.</strong> Newton’s law for atom \(i\) is \(\boldsymbol{F}_i=m_i\boldsymbol{a}_i\), where \(\boldsymbol{F}_i\) is force, \(m_i\) mass, and \(\boldsymbol{a}_i\) acceleration. Zero force means zero instantaneous acceleration. An atom already moving can continue through the minimum.</p>
<p>The force comes from the slope of the potential energy. Along one coordinate \(q\),</p>
<div class="math">\[F_q=-\frac{\partial U}{\partial q}.\]</div>
<p>The derivative measures how energy changes when \(q\) changes slightly, with the other coordinates fixed. The minus sign makes the force point toward decreasing energy; a steeper slope gives a larger force.</p>
'''+lab('force','Move an atom along a quadratic potential',force_figure(),range_control('position','Position q',-1,1,.5,.05),'For U = q² at q = 0.50, F = −2q = −1.00. The force points left, toward the minimum.')+r'''
<p>An MD simulation repeatedly computes every atom’s force and updates its velocity and position. A simple teaching update is</p>
<div class="math">\[\boldsymbol{v}_{\mathrm{new}}=\boldsymbol{v}+\Delta t\,\boldsymbol{F}/m,\qquad
\boldsymbol{r}_{\mathrm{new}}=\boldsymbol{r}+\Delta t\,\boldsymbol{v}.\]</div>
<p>Here \(\Delta t\) is the small time interval, \(\boldsymbol{v}\) velocity, and \(\boldsymbol{r}\) position. Practical integrators improve on this simplest scheme, but the dependencies remain: force determines acceleration, then velocity and position evolve.</p>
<p>Energy minimization instead moves coordinates toward a minimum without trying to reproduce physical motion. Confusing that optimization procedure with MD leads to the incorrect expectation that every atom should settle down and stop.</p>
''','4–5, 15–25',['04'],['force as negative gradient','Newton law','MD update','minimization versus dynamics'],['l03-q01','l03-q02'])

add(4,2,'Potential energy rises during a valid simulation',r'''<p>In an isolated MD simulation, potential energy rises for several steps while total energy stays almost constant. Is the simulation necessarily becoming less physical? How does the interpretation change when a thermostat is used?</p>''',r'''
<p>Atoms carry energy through both their arrangement and their motion. <strong>Potential energy</strong> \(U\) depends on coordinates. <strong>Kinetic energy</strong> \(K\) depends on speed:</p>
<div class="math">\[K=\sum_i \frac12m_i\|\boldsymbol{v}_i\|^2,\qquad E=U+K.\]</div>
<p>Here \(m_i\) and \(\boldsymbol{v}_i\) are atom \(i\)’s mass and velocity, and \(E\) is total energy. The sum adds the kinetic energy of all atoms.</p>
'''+table(['Snapshot','Potential U','Kinetic K','Total E'],[['1','2','8','10'],['2','5','5','10'],['3','3','7','10']],'Illustrative energy exchange in an isolated system')+r'''
<p>For an isolated system with exact conservative dynamics, total energy is conserved. Potential energy can rise while kinetic energy falls by the same amount. Atoms can therefore move uphill on a potential-energy landscape by using kinetic energy; they need not follow a monotonically descending path.</p>
<p>Numerical integration only approximates continuous motion. Small fluctuations in total energy can be expected, but systematic drift can warn that the timestep or numerical method is unsuitable. The purpose of monitoring energy is to diagnose the calculation, not to demand that potential energy always decrease.</p>
<p>A <strong>thermostat</strong> models exchange of energy with a surrounding heat reservoir to maintain a chosen temperature. The explicitly simulated system’s energy can then change because it exchanges heat; that change is not automatically numerical error. A properly chosen, equilibrated constant-temperature simulation samples the corresponding Boltzmann distribution.</p>
<p>Thus first identify what is being conserved in the simulated setup. A declining potential-energy trace is neither required for valid dynamics nor sufficient evidence that the ensemble is correct.</p>
''','21–26',['04'],['kinetic energy','energy conservation','thermostat','equilibrium ensemble'],['l04-q01','l03-q06'])

add(4,3,'Why a microsecond takes so many steps',r'''<p>You want one microsecond of simulated motion using a 2-femtosecond timestep. How many updates are needed? Why can you not obtain a thousand-fold speedup simply by making the timestep a thousand times larger?</p>''',r'''
<p><strong>Simulated time and computation time are different.</strong> One femtosecond is \(10^{-15}\) seconds; one microsecond is \(10^{-6}\) seconds. The number of sequential updates is the target physical duration divided by the timestep:</p>
<div class="math">\[n=\frac{10^{-6}}{2\times10^{-15}}=5\times10^8.\]</div>
<p>The symbol \(n\) counts updates, so this is <strong>500 million steps</strong>. Each step requires force calculations for many atoms before the next coordinates are available.</p>
'''+lab('timestep','Inspect the update count',timescale_figure(),range_control('dt','Timestep (femtoseconds)',.5,4,2,.5),'At 2 fs, one microsecond requires 500 million steps. A larger displayed value reduces the count but does not establish numerical stability.')+r'''
<p>The timestep must resolve the system’s fastest important motions, particularly rapid bond vibrations. If the step skips too much of that motion, the calculated forces are applied over an interval where they are no longer appropriate. Errors can accumulate, causing large energy drift or numerical instability.</p>
<p>Increasing the timestep is therefore a trade-off, not a free speedup. Constraining selected fast bond vibrations can permit a somewhat larger step, but it changes the mathematical model and still requires a suitable integration scheme.</p>
<p>Protein motions of interest may take microseconds, milliseconds, or longer. One millisecond would require a thousand times as many 2-fs updates as one microsecond. Faster hardware and algorithms help, but the dependency between consecutive steps remains. A long computation can still cover only a small fraction of a biologically relevant process.</p>
''','5, 22–23, 30, 38–41',['04','05'],['femtosecond timestep','sequential cost','numerical stability'],['l04-q01'])

add(4,4,'Two trajectories disagree about the favored state',r'''<p>Two simulations use the same force field and temperature. One starts in state A and spends 95% of its time there; the other starts in B and spends 90% of its time in B. Must the Boltzmann distribution be wrong?</p>''',r'''
<p>The Boltzmann distribution describes <strong>equilibrium populations</strong>, not the guaranteed outcome of a finite trajectory. If a substantial energy barrier separates A and B, a simulation can remain near its starting state for a long time even when another state is equally or more favorable.</p>
'''+fig('Starting-state dependence signals limited exploration',
    text(18,24,'Trajectory started in A')+line(38,60,265,60,'#357c69',5)+line(265,60,265,89,'#357c69',3)+line(265,89,320,89,'#357c69',5)
    +text(18,118,'Trajectory started in B')+line(38,152,290,152,'#b5743b',5)+line(290,152,290,130,'#b5743b',3)+line(290,130,320,130,'#b5743b',5)
    +text(36,186,'start')+text(320,186,'time →',text_anchor='end'),
    'Schematic state traces: long residence in the starting state can bias finite-time occupancy estimates.')+r'''
<p>Estimating a state’s equilibrium probability from a trajectory uses the fraction of time spent there. That estimate becomes reliable only with adequate sampling, including repeated transitions between relevant states. A million frames taken from one trapped residence are not equivalent to a million independent observations of the equilibrium system.</p>
<p>The disagreement suggests <strong>insufficient mixing</strong>: neither run has adequately forgotten its initial condition. Compare independent starting states, repeated transitions, and populations estimated from different time segments. Agreement provides useful evidence, but no finite diagnostic proves that every important unseen state has been explored.</p>
<p>This distinction also matters for binding. Observing one ligand bind and then remain bound establishes a possible event and pose; it does not reliably determine the equilibrium fraction bound. Many binding and unbinding events, or another valid free-energy method, are needed to infer affinity.</p>
<p>MD is valuable precisely because it can reveal motions and intermediate conformations that static structures hide. Those observations should still be separated from stronger claims about equilibrium populations or physical transition rates that the sampled duration may not support.</p>
''','7–11, 25, 30',['04','05'],['sampling','metastability','initial condition','equilibrium estimation'],['l03-q06','l03-q09','l04-q03'])

add(4,5,'Removing water is a modeling decision',r'''<p>You remove all surrounding water from a simulation to save time. A colleague instead uses an implicit-solvent model. Are these equivalent? Why do explicit-water simulations often use periodic boundaries?</p>''',r'''
<p>The surrounding <strong>solvent</strong> contributes to the forces and to the relative populations of protein conformations. Water hydrogen-bonds with polar groups, affects electrostatic interactions, and participates in the hydrophobic effect. Ions and membrane lipids can also matter. Omitting these effects can produce major artifacts.</p>
'''+table(['Model','What is represented'],[['Explicit solvent','Individual water molecules and often ions; their coordinates evolve'],['Implicit solvent','A mathematical approximation to average solvent effects'],['Protein in vacuum','No water molecules and no substitute solvent contribution']])+r'''
<p>An <strong>implicit-solvent</strong> model deliberately adds an approximation for the missing solvent’s average influence. It is not the same as simply deleting water. It reduces the number of coordinates and can accelerate calculations, but it may miss specific water-mediated interactions and aspects of solvent motion.</p>
<p><strong>Explicit solvent</strong> includes individual water molecules. This is more expensive, because water can make up most of the simulated atoms, but it represents local interactions in more detail. It still uses an approximate force field and finite sampling, so “explicit” does not mean exact.</p>
<p>With <strong>periodic boundary conditions</strong>, the simulation box is mathematically repeated in space. A particle that exits one face enters through the opposite face. This avoids surrounding a small droplet with an artificial vacuum boundary and helps approximate bulk solution.</p>
<p>Periodicity also imposes assumptions: the protein must not interact unrealistically with its own repeated copies, and the box must suit the intended setup. To choose a model, ask which solvent effects matter for the specific question rather than treating the fastest option as a physically interchangeable calculation.</p>
''','27–28',['04'],['explicit solvent','implicit solvent','periodic boundary conditions'],['l02-q05','l04-q01'])

add(4,6,'More simulation cannot fix the wrong physics',r'''<p>A standard MD trajectory never forms a new covalent bond during an enzyme reaction. You propose running it a thousand times longer. Why might that fail even with unlimited sampling, and what other source of error must be separated from sampling?</p>''',r'''
<p>Ordinary molecular mechanics starts from a specified <strong>bond topology</strong>: a list of atoms and covalent connections, with fixed interaction parameters. Bond stretching terms allow existing bonds to fluctuate, but they do not normally create new chemical bonds or remove old ones.</p>
'''+table(['Sampling','Suitable model','Unsuitable model'],[
    ['Limited','Sampling uncertainty','Sampling and model error'],
    ['Thorough','Converged for the model','Converged to wrong physics']
],'Model quality and sampling require separate checks.')+r'''
<p>If a reaction requires a bond to break or form, the necessary event may be absent from the model’s allowed behavior. Running longer cannot discover a process the model cannot represent. Proton gain or loss can pose a related problem when protonation states and charges are fixed.</p>
<p>Methods incorporating quantum mechanics, reactive force fields, or specialized treatments of protonation can address some of these processes. The important exam-level distinction is why standard fixed-topology MD is limited, rather than memorizing software names.</p>
<p>Even when no chemical reaction is involved, the force field remains approximate. Its parameters may favor one conformation too strongly or describe a particular interaction poorly. <strong>Sampling error</strong> means not exploring the chosen model long enough; <strong>model error</strong> means the model’s predictions differ from the physical system even with thorough exploration.</p>
<p>A stable energy trace or a large number of timesteps does not eliminate model error. Test the assumptions against the intended phenomenon and compare appropriate predictions with experimental evidence. More computation improves one limitation only when the underlying representation and interactions already support the process being studied.</p>
''','30–32',['05'],['fixed topology','chemical reactions','force-field accuracy','model versus sampling error'],['l03-q05','l04-q04'])

add(4,7,'Why adding processors has diminishing returns',r'''<p>A simulation becomes eight times larger in atom count. If all atom pairs are evaluated directly, how does the pairwise workload change? Why does assigning one future timestep to each processor not solve the runtime problem?</p>''',r'''
<p>For \(N\) atoms, the number of distinct unordered pairs is \(N(N-1)/2\). This grows approximately as \(N^2\). Increasing the atom count eight-fold therefore raises a direct all-pairs workload by roughly \(8^2=64\), not eight.</p>
'''+table(['Strategy','Benefit and constraint'],[['Parallelize within a step','Compute interactions simultaneously; processors must exchange information'],['Run independent trajectories','Explore multiple starts; does not automatically extend each trajectory’s duration'],['Improve interaction algorithms','Reduce work per step while controlling approximation error']])+r'''
<p>Nonbonded interactions dominate much of MD’s cost because they involve so many atom pairs. Nearby bonded interactions scale more nearly with the number of atoms. Fast neighbor searches and suitable approximations can avoid a literal all-pairs calculation, particularly for short-range interactions.</p>
<p>Consecutive timesteps are <strong>dependent</strong>. To compute the forces at a future step, we first need the coordinates resulting from earlier steps. We cannot simply give an unknown future step to another processor and compute it independently.</p>
<p>Within one step, work can be divided across processors or spatial regions. But atoms interact across region boundaries, so processors must communicate. Eventually that communication and coordination limit the benefit of adding more hardware. GPUs accelerate many arithmetic operations, but they do not remove the time dependency.</p>
<p>Independent short trajectories are useful for assessing reproducibility or exploring multiple initial conditions. However, many short runs are not automatically equivalent to one uninterrupted run long enough to cross a slow barrier. The appropriate acceleration strategy depends on whether the question needs equilibrium populations, rare events, or the physical timing of a process.</p>
''','37–41',['05'],['pair scaling','parallelization','sequential dependency','acceleration trade-offs'],['l03-q04','l04-q03','l04-q04'])

add(4,8,'Accepting an uphill move on purpose',r'''<p>A Monte Carlo method sometimes accepts a conformation with higher energy. Is that a bug? For a proposed increase of \(k_BT\), what is the acceptance probability, and can accepted moves be interpreted as a physical movie?</p>''',r'''
<p><strong>Monte Carlo sampling</strong> proposes random changes to a conformation and decides whether to accept them. It does not obtain each motion from Newton’s laws. With symmetric proposals—forward and reverse proposals equally likely—the Metropolis rule is</p>
<div class="math">\[a=\min\!\left(1,e^{-\Delta U/(k_BT)}\right).\]</div>
<p>Here \(\Delta U=U_{\mathrm{new}}-U_{\mathrm{old}}\) is the proposed energy change and \(a\) is its acceptance probability. Downhill or equal-energy moves are accepted; uphill moves are accepted with an exponentially decreasing probability.</p>
'''+lab('metropolis','Inspect acceptance of an uphill move',
    fig('Metropolis acceptance probability',text(18,25,'Acceptance probability')+f'<rect x="30" y="58" width="300" height="28" rx="5" fill="#e2e8e4"/><rect data-bar="accept" x="30" y="58" width="{300/exp(1):.2f}" height="28" rx="5" fill="#357c69"/>'+text(30,112,'0')+text(330,112,'1',text_anchor='end'),'An acceptance probability specifies a random decision, not a fraction of a move.',135),
    range_control('delta','Energy change ΔU (fixed units)',-2,5,1,.1)+range_control('temperature','kBT (same units)',.2,3,1,.1),
    'ΔU = 1 and kBT = 1 give acceptance probability e⁻¹ = 36.8%.')+r'''
<p>For \(\Delta U=k_BT\), the probability is \(e^{-1}\approx0.368\). Allowing uphill moves prevents the procedure from becoming a purely downhill minimizer trapped at its first local minimum. Given appropriate proposals and enough exploration, the rule yields the Boltzmann equilibrium distribution.</p>
<p>That agreement concerns <strong>populations</strong>, not physical pathways or rates. A proposed move may rotate several torsions at once in a way that real atoms would not execute as one step. The number of accepted moves is therefore not a physical clock.</p>
<p>Gradually lowering the sampling temperature makes uphill acceptance rarer; this turns the procedure toward optimization, called <strong>simulated annealing</strong>. For nonsymmetric proposal rules, an additional correction is needed; the simple formula above assumes symmetry.</p>
''','42–44',['05'],['Metropolis criterion','Monte Carlo','sampling versus kinetics','simulated annealing'],['l03-q06','l04-q01'])


def packing_figure():
    return fig('Compensating side-chain sizes preserve packing',
        text(180,24,'Toy side-chain cross-section',text_anchor='middle')
        +'<circle data-atom="a" cx="133" cy="93" r="25" fill="#357c69" fill-opacity=".72"/>'
        +'<circle data-atom="b" cx="183" cy="93" r="25" fill="#b5743b" fill-opacity=".72"/>'
        +text(133,143,'A',text_anchor='middle')+text(183,143,'B',text_anchor='middle')
        +line(133,161,183,161,width=1)+text(158,185,'50 units between centers',text_anchor='middle'),
        'The centers stay fixed. A larger side chain can clash unless its neighbor becomes smaller; real packing is three-dimensional.',205)


def denoise_figure(noise=.65):
    pts=[(55+i*12,105+40*sin(i*.45)) for i in range(21)]
    coords=[(x+noise*43*sin(i*2.7),y+noise*56*cos(i*1.9)) for i,(x,y) in enumerate(pts)]
    b=text(180,22,'Coordinate corruption / recovery',text_anchor='middle')
    b+='<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'" fill="none" stroke="#baccc3" stroke-width="2" stroke-dasharray="4 4"/>'
    for i,(x,y) in enumerate(coords):b+=f'<circle data-atom-index="{i}" cx="{x:.2f}" cy="{y:.2f}" r="5" fill="#357c69"/>'
    b+=text(180,203,'Dashed: target geometry for this illustration',text_anchor='middle')
    return fig('Denoising removes random coordinate perturbations',b,'A controlled schematic, not an AlphaFold execution or a physical folding trajectory. In real prediction the target coordinates are unknown.',220)


def confidence_figure():
    b=text(180,22,'Local accuracy and domain arrangement',text_anchor='middle')
    b+=f'<ellipse cx="93" cy="97" rx="57" ry="38" fill="#dcefe1"/><ellipse cx="266" cy="97" rx="57" ry="38" fill="#dcefe1"/>'
    b+='<path d="M143 98 Q180 43 215 98" fill="none" stroke="#c99754" stroke-width="6" stroke-dasharray="7 4"/>'
    b+=text(93,92,'Domain A',text_anchor='middle')+text(93,115,'confident',text_anchor='middle')
    b+=text(266,92,'Domain B',text_anchor='middle')+text(266,115,'confident',text_anchor='middle')
    b+=text(180,171,'Relative arrangement can remain uncertain',text_anchor='middle')
    return fig('High local confidence does not establish a correct domain relationship',b,'Inspect confidence at the level relevant to the question; a local score does not validate every long-range relationship.',190)


add(5,1,'Predicting a fold without simulating folding',r'''<p>A predictor produces a plausible native structure in minutes, but none of its intermediate structures resembles a physical folding pathway. Is that a failure? Why is direct MD folding not the usual solution to structure prediction?</p>''',r'''
<p><strong>Structure prediction asks for an arrangement; folding dynamics asks how that arrangement is reached.</strong> Given an amino acid sequence, a structure predictor aims to estimate a representative folded structure. It can use information from known sequences and structures without recreating the molecule’s physical history.</p>
'''+table(['Task','Required output'],[['Structure prediction','A plausible three-dimensional structure for the sequence'],['Folding mechanism','Pathways, intermediates, and timing of the physical process']])+r'''
<p>A computational optimization may jump between implausible intermediate coordinates yet finish with a useful model. Those intermediate states are steps in an algorithm, not automatically a proposed biological mechanism. A correct endpoint therefore does not establish how the protein folds.</p>
<p>MD takes a different approach: a force field and Newton’s laws generate a time-dependent trajectory. Some small, fast-folding proteins can fold in simulations, but typical folding times can exceed feasible simulation durations. In addition, force-field errors can favor the wrong arrangements, and standard fixed-topology MD cannot easily reproduce bond-formation events such as disulfide formation during folding.</p>
<p>Knowledge-based predictors avoid much of that cost by using regularities learned from existing biomolecular data. This can make prediction much faster than directly waiting for the physical process in simulation.</p>
<p>The output still depends on what the task specifies. Binding partners, modifications, and solution conditions can affect the relevant structure. If the scientific question concerns a transition pathway or a timescale, a static prediction alone is insufficient even when its final geometry is excellent.</p>
''','6–13, 88',['05','07'],['structure prediction versus folding','MD limitations','data-driven prediction'],['l04-q03','l04-q06'])

add(5,2,'A useful template with only 20% identity',r'''<p>A known protein structure is proposed as a template for a query protein with only 20% sequence identity. Why can this still produce a reasonable structural model? What would be too strong a conclusion from the percentage alone?</p>''',r'''
<p><strong>Sequence can change faster than overall structure during evolution.</strong> Proteins descended from a common ancestor are called <strong>homologs</strong>. Many substitutions can accumulate while selection preserves the overall fold and the function it supports.</p>
'''+sequence_fold_comparison()+r'''
<p><strong>Sequence identity</strong> is the fraction of aligned positions containing exactly the same amino acid. It discards useful chemical distinctions: replacing an acidic side chain with another acidic side chain can preserve an interaction even though the residues are no longer identical. Structural constraints can also be maintained by compensating changes at different positions.</p>
<p><strong>Template-based modeling</strong> uses the known structure of a related protein to guide the unknown structure. First identify a suitable template, align corresponding sequence positions, and transfer structural information to the query. If the fold has been conserved, that gives a strong starting model despite substantial sequence divergence.</p>
<p>The lecture emphasizes that even low-identity homologs can share similar structures. It does <em>not</em> mean that any pair of unrelated sequences with 20% identity must share a fold. The quality of the alignment, coverage, evolutionary evidence, and structural context matter.</p>
<p>Even a good template may be less reliable for altered loops, side chains, or a region that adopts a different state. A reasonable overall fold is useful evidence, but it does not guarantee atomic accuracy throughout a binding site or determine which conformation is favored under different conditions.</p>
''','17–25',['05','06'],['homology','sequence identity','fold conservation','template-based modeling'],['l02-q07','l05-q01'])

add(5,3,'A template covers only part of the sequence',r'''<p>Template A matches one domain of a query protein closely but leaves half the sequence unmatched. Template B matches both domains less closely. Why should a modeling program consider coverage and alignment rather than choosing by one similarity score alone?</p>''',r'''
<p>A template supplies structural information only where the query and template can be related meaningfully. <strong>Alignment</strong> identifies corresponding residues; <strong>coverage</strong> measures how much of the query is represented by that relationship. A very strong local match need not specify the rest of the molecule.</p>
'''+table(['Query region','Template A','Template B'],[['Domain 1','Close match','Weaker match'],['Domain 2','Unmatched','Weaker match']],'A high score over one domain does not establish the other domain’s geometry')+r'''
<p>Transferring coordinates through an incorrect alignment associates query residues with the wrong parts of the template. This can distort local structure even when the template’s own experimental model is accurate. Insertions and deletions also mean that the query cannot always be constructed by a simple one-to-one copy.</p>
<p>The available evidence should therefore be considered region by region. A strong match from A can inform the first domain, while another template or another prediction method may be needed for the second. Template-based modeling can use different templates for different portions of the same query.</p>
<p>However, good models for two individual domains do not automatically determine their relative orientation. The connection and interdomain contacts need suitable evidence too. This is the structural distinction between getting the parts right and getting their arrangement right.</p>
<p>A useful output should communicate where the model is supported and where uncertainty remains. Which template is preferable depends on the intended question: an experiment restricted to domain 1 may mainly need the well-matched region, whereas a proposed interaction spanning both domains depends on their full arrangement.</p>
''','23–25, 28–32, 89–91',['06','07'],['template coverage','alignment','local versus global accuracy'],['l02-q08','l05-q02'])

add(5,4,'Learning contacts from sequences alone',r'''<p>No structure is known for a protein family. Across related sequences, whenever one position changes to a bulky residue, another position tends to change to a smaller residue. How can this pattern help predict a three-dimensional structure?</p>''',r'''
<p>A <strong>multiple sequence alignment (MSA)</strong> places related protein sequences in rows so that columns represent corresponding positions. Even without any known structures, the rows provide many evolutionary examples of sequences that can sustain related folds and functions.</p>
<p>If two residues pack against one another, enlarging one can create a clash. A compensating change that makes the other smaller can restore packing. Such coupled changes are called <strong>covariation</strong> or <strong>coevolution</strong>. Charge changes can likewise compensate to maintain favorable interactions.</p>
'''+lab('packing','Test the packing explanation',packing_figure(),
    range_control('radiusA','Side-chain A radius (toy units)',10,40,25,1)+range_control('radiusB','Side-chain B radius (toy units)',10,40,25,1),
    'Radii 25 + 25 exactly fill the 50-unit separation. Enlarge A, then shrink B to restore the fit.')+r'''
<p>The prediction method uses patterns across many aligned sequences to infer that certain positions are likely to be close in space. Those positions can be far apart along the linear sequence: folding brings them together.</p>
<p>A single correlated pair does not uniquely determine a fold or prove direct physical contact. Many geometric constraints must be combined, and correlations can also reflect shared ancestry or indirect relationships. The lecture’s main insight is that evolutionary sequence variation contains substantial structural information, even when no homolog’s structure has been measured.</p>
<p>This requires enough relevant sequence diversity to reveal the pattern. Repeating the same sequence many times does not provide the same information as observing varied, related sequences. Modern prediction methods combine this evidence with other structural knowledge rather than treating every correlation as a perfect contact.</p>
''','37–41, 63',['06'],['MSA','coevolution','contact constraints','compensating mutations'],['l02-q06','l05-q02'])

add(5,5,'Can ab initio prediction still use known structures?',r'''<p>A method calls itself “ab initio,” yet uses statistics and short fragments obtained from experimentally determined proteins. Is that contradictory under this course’s definition? What information is it avoiding?</p>''',r'''
<p>In this course, <strong>ab initio</strong>, or <strong>de novo</strong>, structure prediction means prediction that does not exploit information about <strong>homologs of the query</strong>, including their sequences. It does not mean that the method has learned nothing from previously measured proteins.</p>
'''+table(['Information source','Role'],[['A homolog’s full structure','Query-specific structural template'],['Homologous sequences','Query-specific evolutionary information'],['Patterns across unrelated structures','General structural preferences'],['Short structural fragments','Plausible local backbone arrangements']])+r'''
<p>Known structures reveal recurring local geometries, typical atom contacts, and packing patterns. A method can use those general regularities even when no evolutionary relative of the query is available. Rosetta’s classical ab initio approach is an example.</p>
<p>A <strong>knowledge-based energy function</strong> assigns favorable scores to arrangements resembling common, plausible patterns in structural data. A fragment library supplies local backbone configurations drawn from measured structures. These are learned structural priors, rather than a whole homologous template for the particular target.</p>
<p>The distinction explains why “ab initio” does not guarantee a purely physics-based calculation. Conversely, an all-atom representation does not guarantee that its scoring function contains only fundamental physical interactions. The source of information and the level of structural detail are separate choices.</p>
<p>Without a close template, the method must still search a huge space of possible folds. General structural knowledge narrows that search but does not remove its difficulty. For an exam comparison, identify exactly what information each method is allowed to use instead of inferring the algorithm from its name alone.</p>
''','19, 42–46, 49–54',['06'],['ab initio definition','knowledge-based prior','information sources'],['l05-q02','l05-q04'])

add(5,6,'Why MD and Rosetta score different objects',r'''<p>Why is minimizing a conventional molecular-mechanics potential not the same structural-prediction strategy as minimizing an approximate Rosetta energy? Explain the difference even if both programs accept atomic coordinates as input.</p>''',r'''
<p>A conventional molecular-mechanics force field assigns <strong>potential energy to one precise atomic arrangement</strong>, usually including explicit solvent. Its derivatives determine the forces used in MD. Finding its lowest value chooses a microscopic arrangement; that alone does not account for how broad or populated the surrounding structural state is.</p>
'''+table(['Molecular mechanics for MD','Rosetta for structure prediction'],[['Potential of a particular arrangement','Approximate free energy of a structural state'],['Forces drive physical time evolution','Scores guide a conformational search'],['Usually explicit solvent','Solvent effects treated approximately']])+r'''
<p>Rosetta’s scoring functions aim to approximate <strong>free-energy preferences</strong> for sets of similar conformations. Many knowledge-based terms reward common structural patterns using negative logarithms of observed frequencies. The connection is</p>
<div class="math">\[G_A=-k_BT\ln P(A).\]</div>
<p>Here \(P(A)\) is a state’s probability and \(G_A\) its free energy under a chosen reference convention. More frequent states receive lower values. An empirical score may be inspired by this relation without being an exact, calibrated free energy for every protein and condition.</p>
<p>Searching for a minimum of such a score is consequently more closely related to finding a populated structural state. Still, the score is approximate and the search can get trapped. Classical protocols run many searches and inspect clusters of similar low-energy results, rather than trusting one isolated minimum.</p>
<p>Rosetta’s coarse representation and later all-atom score also make different simplifications. The all-atom score mixes physics-based and knowledge-based terms; “all-atom” describes representation, not a guarantee of exact thermodynamics. Always ask what the score is intended to mean.</p>
''','45–51',['06'],['potential versus free-energy scoring','knowledge-based energy','clustering'],['l03-q08','l03-q09','l05-q05'])

add(5,7,'Why fragment moves help a huge search',r'''<p>Two programs search for a protein structure. One changes every backbone angle independently at random. The other proposes short backbone fragments observed in known structures. Why can the second search be more effective, and why must it score the whole protein after a move?</p>''',r'''
<p>Most arbitrary angle combinations are poor candidates: they create clashes or local geometries rarely found in proteins. <strong>Fragment assembly</strong> makes more informed proposals by reusing short, experimentally observed backbone arrangements compatible with a local sequence.</p>
'''+table(['Coarse Rosetta search','Reason'],[['Choose a short query segment','Select where to propose a change'],['Replace its torsions with a library fragment','Propose plausible local geometry'],['Recompute the whole structure and score','Check global consequences'],['Accept or reject by a Monte Carlo rule','Balance improvement with exploration']])+r'''
<p>Classical Rosetta uses short fragments, commonly three or nine residues long. It copies their <strong>backbone torsions</strong>, not their amino acid identities. The query sequence remains the same while its proposed geometry changes.</p>
<p>A locally plausible fragment can be globally wrong. Changing torsions shifts the positions of downstream atoms and can bring distant sequence segments into contact or create clashes. The acceptance decision must therefore consider the entire resulting conformation.</p>
<p>Monte Carlo sampling can accept some uphill moves, allowing exploration beyond the first local minimum. A cheaper, coarse-grained representation helps search broadly; subsequent <strong>refinement</strong> adds side-chain detail and makes smaller adjustments using an all-atom score.</p>
<p>The search is repeated from different trials because no single trajectory is guaranteed to locate the best region. Similar low-energy results can be grouped into clusters to identify robust candidate states. This procedure is a search strategy, not a physical folding movie: substituting a nine-residue fragment in one computational step does not assert that a real protein moves that way.</p>
''','45–46, 52–57',['06'],['fragment assembly','coarse-to-fine search','Monte Carlo search','refinement'],['l02-q03','l04-q08','l05-q06'])

add(5,8,'Distances contain more information than contacts',r'''<p>One predictor reports whether each residue pair is “close.” Another predicts a probability distribution over their distances. Why can the second give stronger structural guidance, and why is an extra step needed to obtain a plausible 3D structure?</p>''',r'''
<p>A contact prediction reduces distance to a yes-or-no statement, such as “within a chosen cutoff.” It leaves many possibilities unresolved: two pairs classified as noncontacts could be separated by very different distances. A <strong>distance distribution</strong> expresses both preferred separations and uncertainty more precisely.</p>
'''+table(['Prediction','What it constrains'],[['Contact: distance below a cutoff','A broad allowed range'],['Distance concentrated around 8 Å','A narrower preferred separation'],['Broad or multimodal distance distribution','Uncertainty or several plausible separations']])+r'''
<p>The first generation of deep learning structure predictors, including the original AlphaFold approach, used information from multiple sequence alignments to predict inter-residue distances and related geometric features. Neural networks could recognize patterns involving groups of nearby sequence positions, not just one pair’s simple correlation.</p>
<p>These predicted distances are not yet atomic coordinates. A second stage searches for a three-dimensional arrangement that fits them while maintaining plausible local chemistry. A pre-existing structural energy function can penalize bad bond geometry, clashes, and other unrealistic arrangements.</p>
<p>Why is that needed? Independently preferred distances may be noisy or mutually incompatible. Three points, for example, cannot have two short sides and a third longer than their sum. The reconstruction must reconcile many constraints in a shared geometry rather than satisfy each prediction in isolation.</p>
<p>The distribution also matters: a tightly predicted distance should constrain the model more strongly than an uncertain one. These methods markedly improved prediction without close templates, but their separation of learned distance prediction from later structure building limited how directly all structural information could be combined.</p>
''','61–65',['06','07'],['distance prediction','contact versus distance','geometric consistency','first-generation deep learning'],['l05-q04'])

add(5,9,'What end-to-end structure prediction adds',r'''<p>A method already predicts residue-pair distances from an MSA. Why might learning the full structure using both templates and MSAs improve on that pipeline? Explain what each source contributes.</p>''',r'''
<p><strong>Templates</strong> provide known three-dimensional arrangements from related proteins. An <strong>MSA</strong> provides evolutionary variation across related sequences, including patterns that suggest contacts. Large collections of measured structures also teach which local geometries and side-chain arrangements are plausible.</p>
'''+table(['Evidence','Useful information'],[['Template structures','Spatial arrangements in related proteins'],['Multiple sequence alignment','Evolutionary constraints across positions'],['Training structures','General local geometry and packing preferences']])+r'''
<p>AlphaFold 2 and RoseTTAFold combine these sources in a learned architecture that produces the structure. <strong>End-to-end learning</strong> means the trainable components are optimized for the final structural prediction, rather than treating predicted distances as a complete handoff to a separately designed reconstruction method.</p>
<p>At a high level, AF2 repeatedly updates representations associated with sequence positions and pairs of positions. Information about one residue pair can influence other pairs and the interpretation of the MSA. A structure module then develops positions and orientations of residues, followed by side-chain geometry.</p>
<p>This integration allows complementary evidence to constrain one another. A template can guide the fold where reliable, evolutionary patterns can support contacts elsewhere, and learned local preferences can improve plausible atomic packing.</p>
<p>It remains a specialized predictor, not a generic network with no molecular assumptions. It uses both Cartesian and torsional representations and substantial preprocessing to identify and align related sequences and structures. Its internal iterations are computational refinements; they do not establish the physical path or speed of folding. Modern successors change some components, but the useful exam principle is how different sources of structural information are combined.</p>
''','66–72',['07'],['AF2','end-to-end learning','MSA templates','representations'],['l05-q02','l05-q04','l05-q08'])

add(5,10,'A confident complex is not proof of binding',r'''<p>A structure predictor is given proteins A and B and returns a high-confidence complex. Does this establish that A and B bind strongly in the cell? What additional input is needed when a complex contains several copies of a protein?</p>''',r'''
<p><strong>Predicting a complex’s geometry and establishing that the complex forms are different tasks.</strong> A structure model can propose how supplied components fit together. Its confidence estimates primarily concern the reliability of that structural prediction under the modeling setup.</p>
'''+table(['Question','Needed information'],[['What might the complex look like?','A structural prediction for supplied components'],['How many copies are present?','Stoichiometry: component identities and copy numbers'],['Does it form strongly at a concentration?','Binding affinity and the relevant conditions']])+r'''
<p>For a multimer, one must specify the component sequences and their <strong>stoichiometry</strong>—how many copies of each component belong in the assembly. Providing the wrong components or copy numbers can lead to a model for a different proposed complex.</p>
<p>A high structural confidence score is not a measured binding affinity or a calibrated probability that the proteins meet and bind in a cell. Affinity compares bound and unbound states; the cell also imposes concentrations, locations, competitors, modifications, and other conditions.</p>
<p>The live lecture specifically emphasizes this boundary. Confidence can sometimes help screen alternative proposed assemblies, but it was not designed as a universal binding-strength test. A confident geometric answer can therefore be useful without resolving whether the input molecules really form that complex under the conditions of interest.</p>
<p>To support a binding claim, seek appropriate interaction evidence and, when needed, an affinity measurement or validated affinity calculation. Use the predicted interface to design experiments or generate mechanistic hypotheses, while keeping the strength of the conclusion matched to the information the predictor actually provides.</p>
''','73, 89–92',['07'],['multimers','stoichiometry','structural confidence versus affinity'],['l03-q09','l05-q09'])

add(5,11,'Why arbitrary chemistry needs atom-level detail',r'''<p>A predictor represents every component as a standard amino acid with a backbone and side-chain angles. Why is that representation awkward for a drug molecule or a modified nucleotide? What conceptual change in AlphaFold 3 helps?</p>''',r'''
<p>A protein-specific representation takes advantage of a repeating chemical pattern: the backbone is similar from residue to residue, and standard side chains have known forms. This simplifies structure prediction, but a small-molecule drug need not have that pattern at all.</p>
'''+representation_fig()+r'''
<p>A drug can contain rings, branches, and a connectivity unlike any amino acid chain. Modified residues and nucleotides also introduce atoms or bonds that a fixed list of standard residues cannot fully specify. If the representation cannot express the molecule correctly, an accurate geometry is impossible regardless of the optimizer.</p>
<p>AlphaFold 3 combines <strong>residue-level and atom-level representations</strong>. Its inputs can describe sequences alongside ligands, ions, modifications, and covalent relationships. This broadens the kinds of biomolecules and complexes whose structures can be modeled.</p>
<p>Its final coordinate-generating stage uses <strong>denoising diffusion</strong>, which gradually converts noisy atomic positions into a proposed arrangement conditioned on information about the molecules. That is a change in how coordinates are generated, not a claim that arbitrary chemistry has become easy or exact.</p>
<p>Two limitations remain conceptually separate. First, the predicted atom positions can still be wrong. Second, even a correct ligand pose does not establish the ligand’s binding affinity, because affinity compares populations of bound and unbound states. Richer representation expands what the model can express; it does not automatically supply every property one might want from the structure.</p>
''','74–78',['07'],['AF3','all-atom representation','chemical diversity','ligand pose'],['l02-q02','l02-q09','l05-q10'])

add(5,12,'Denoising is not a folding movie',r'''<p>A structure predictor starts from a random cloud of atoms and gradually produces a folded protein. Is this evidence that the protein physically folds by following those same steps? Explain the training task that makes the procedure useful.</p>''',r'''
<p><strong>Denoising diffusion learns how to remove controlled coordinate noise.</strong> During training, start from known biomolecular structures and add random perturbations to atom positions, producing examples at different noise levels. The model learns to recover less noisy coordinates using both the corrupted positions and information about the molecule.</p>
'''+lab('denoise','Inspect coordinate noise',denoise_figure(),
    range_control('noise','Noise amount (schematic)',0,100,65,5),
    'Reducing this control removes a known synthetic perturbation. It illustrates the denoising task, not a learned predictor.')+r'''
<p>During prediction, the true structure is unavailable. The algorithm starts from a noisy arrangement and repeatedly applies its learned denoising procedure, conditioned on the supplied sequences, templates, evolutionary information, and chemical description. The resulting coordinates are a structural hypothesis.</p>
<p>These iterations do not use Newton’s law as an MD simulation does. Their noise schedule and update steps are designed to generate plausible structures, not to reproduce physical forces or elapsed time. Some intermediate geometries may even be chemically implausible.</p>
<p>Consequently, a convincing animation of the prediction process is not evidence about the real folding pathway, intermediate states, or folding rate. The genuine achievement is using learned structural regularities to infer a final arrangement from the molecular input.</p>
<p>Repeated predictions may differ because the generation process can be stochastic. That variation can help explore candidate structures, but it should not automatically be interpreted as a thermodynamically calibrated Boltzmann ensemble. A predictor’s sample frequency and a molecule’s equilibrium population are distinct unless a method has specifically established that connection.</p>
''','77–83, 88',['07'],['denoising training','conditional generation','algorithmic versus physical trajectory'],['l04-q01','l05-q01','l05-q11'])

add(5,13,'Choosing a structure for the actual question',r'''<p>A prediction has high confidence in two domains but uncertain confidence in a binding loop. You want to explain a ligand’s detailed contacts at a particular pH. Is the confident overall fold enough? How would your answer differ if you only wanted to identify the domain arrangement?</p>''',r'''
<p><strong>Required accuracy depends on the scientific question.</strong> A model that captures the overall fold can be very useful for locating domains, selecting constructs, or suggesting experiments. Detailed ligand interactions demand more: side-chain orientation, loop geometry, chemical states, and the relevant bound conformation can all matter.</p>
'''+confidence_figure()+r'''
<p>Modern predictors provide confidence measures that help identify reliable and uncertain regions. <strong>Local confidence</strong> concerns local structural accuracy. It does not automatically certify the relative placement of distant domains, an uncertain interface, or the strength of binding. Inspect the part and relationship actually used by the argument.</p>
<p>Low confidence can indicate a flexible or disordered region, insufficient predictive information, or other uncertainty. It does not by itself prove a particular physical explanation. Conversely, high confidence is a prediction about reliability, not direct experimental verification.</p>
<p>The specified pH also matters: protonation and interactions can change with conditions. The lecture highlights that many structural predictions do not specify experimental conditions sufficiently to answer such questions. Experimental structures have known measurement conditions, although their own resolution and uncertainty still need inspection.</p>
<p>For an approximate architectural question, a prediction may be sufficient if the relevant domain relationships are supported. For a fine-grained binding mechanism, an experimentally determined structure under suitable conditions, combined with other biochemical evidence, may be needed. Structure prediction can accelerate that experimental work; a high-confidence overall fold alone does not close the mechanistic question.</p>
''','89–92',['07'],['confidence interpretation','conditions','prediction versus experiment','application-specific accuracy'],['l02-q08','l05-q09','l05-q10'])


SOURCE_ISSUES = [
    'Lecture 3 uses a normalized free-energy convention G_A = −k_B T ln P(A). The deck keeps it and explains that a shared additive reference does not change differences.',
    'Continuous atomic coordinates have a probability density, while finite conformational regions have probabilities. Discrete examples explicitly use equal-sized bins.',
    'Heating a fixed potential changes the Boltzmann density; it does not redraw the potential-energy landscape. Free-energy landscapes can depend on temperature.',
    'The lowest-free-energy state is the most populated state, not the only state occupied.',
    'The simple Metropolis rule assumes symmetric proposals; a correction is needed for unequal forward and reverse proposal probabilities.',
    'Lecture 2 generalizes disulfide behavior across environments. The deck teaches covalent connectivity without implying that all biological compartments support equally easy disulfide formation.',
    'Lecture 5 slide 72 describes an AF2 post-processing step as short MD. The deck avoids this incidental implementation claim and teaches the principal architecture and representations.',
    'Optional-only Phyre2 implementation details, numerical-integrator details, neural-network force-field details, and the optional protein-language-model slide are not assigned dedicated exam questions.',
]
