"""Small worked examples. Each state includes a result and the reason it changes."""
from html import escape

def experiment(name, question, labels, states, start=0):
    assert len(labels) == len(states)
    buttons = ''.join(f'<button type="button" aria-pressed="{str(i == start).lower()}">{escape(v)}</button>' for i,v in enumerate(labels))
    panels = ''.join(f'<div class="state"{"" if i == start else " hidden"}>{v}</div>' for i,v in enumerate(states))
    return f'''<figure class="lab" data-experiment="{name}"><strong>{question}</strong>
<div class="lab-controls" role="group" aria-label="{escape(name)}">{buttons}</div>
<div class="states" aria-live="polite" aria-atomic="true">{panels}</div></figure>'''

def freshness():
    def attempt(m,valid):
        fresh = m != "7"
        checks = ''.join(f'<span class="{"yes" if flag else "no"}">{"✓" if flag else "×"} {test}</span>'
                         for flag,test in [(valid,"Valid signature"),(fresh,"New message")])
        why = ("The challenger already signed 7. Sending the same pair again is a replay." if not fresh else
               "The message is new, but a rejected signature earns no win." if not valid else
               "The verifier accepts a signature for 8, which the challenger never signed. Both conditions hold.")
        return f'<div class="checks">{checks}</div><p><strong>{"Win" if valid and fresh else "No win"}.</strong> {why}</p>'
    return experiment("Forgery game", "Only update 7 was signed. Which submission wins?",
                      ["7 · valid", "8 · invalid", "8 · valid"],[attempt("7",True),attempt("8",False),attempt("8",True)])

def lamport():
    def grid(bits):
        s = '<table class="matrix"><thead><tr><th>Bit</th><th>1st</th><th>2nd</th><th>3rd</th></tr></thead><tbody>'
        for b in "01":
            s += '<tr><th scope="row">'+b+'</th>'
            for i,bit in enumerate(bits,1):
                attr = ' class="seen"' if bit == b else ''
                s += f'<td{attr}>$x_{{{i},{b}}}$</td>'
            s += '</tr>'
        diff = [str(i) for i,(l,r) in enumerate(zip("101",bits),1) if l != r]
        msg = ("This is the original signature. All three required secrets are already visible." if not diff else
               ("You need a new secret in column "+diff[0]+"." if len(diff)==1 else "You need new secrets in columns "+", ".join(diff)+".")+
               " The signature on 101 never revealed "+("it." if len(diff)==1 else "them."))
        return s+'</tbody></table><p>'+msg+'</p>'
    options = ["101","111","001","010"]
    return experiment("Lamport secrets", "Which secrets would the chosen message reveal? Look at the shaded cells.", options,[grid(b) for b in options])

def dlog():
    def check(s):
        residue = (1+2*s)%5
        v = (3*pow(9,s,11))%11
        assert v == pow(3,residue,11)
        reason = "The verifier gets 4, the required public value." if v == 4 else "The verifier needs 4. This candidate fails."
        return (rf'<div class="equation">$3^1\cdot9^{s}\bmod 11={v}$</div>'
                rf'<p><strong>{"Accept" if v==4 else "Reject"}.</strong> {reason} The exponent of $3$ is $1+2\cdot{s}$, which leaves {residue} modulo $5$.</p>')
    return experiment("DLog verification","The message is 1. Which signature makes the public check pass?",
                      list('01234'),[check(s) for s in range(5)],4)

def certificates():
    return experiment("Key in a forgery",r"Only keys $u_1,u_2$ were certified. Which key appears in the forgery?",
            ["First key","Second key","New key"],[
            r'<p><strong>One-time forgery.</strong> The certificate for $u_1$ could be copied, but the new message needed its own valid signature under $u_1$. </p>',
            r'<p><strong>One-time forgery.</strong> The certificate for $u_2$ is old. Its signature on the new message is the forgery.</p>',
            r'<p><strong>Certificate forgery.</strong> The long-term signer never certified this third key. A valid certificate on it is the forgery.</p>'])

def merkle():
    def tree(i):
        other = (i-1)^1
        left = i<=2
        def node(name,style):
            return f'<span class="{style}">{name}</span>'
        leaves = ''.join(node(rf'$h_{j+1}$','seen' if j==i-1 else 'sent' if j==other else '') for j in range(4))
        parents = node('$L$','seen' if left else 'sent') + node('$R$','sent' if left else 'seen')
        sib = other+1
        pair = 'L' if left else 'R'
        far = 'R' if left else 'L'
        x,y = sorted([i,sib])
        return rf'''<div class="tree">
<div>{node('Root','seen')}</div>
<svg viewBox="0 0 240 17" aria-hidden="true"><path d="M60 17L120 0 180 17"/></svg>
<div>{parents}</div>
<svg viewBox="0 0 240 17" aria-hidden="true"><path d="M30 17L60 0 90 17M150 17L180 0 210 17"/></svg>
<div>{leaves}</div></div>
<p>Send the <b class="sent">siblings</b> $h_{sib}$ and ${far}$. Compute ${pair}=H(h_{x}\parallel h_{y})$, then $H(L\parallel R)$. Compare the result with the trusted root.</p>'''
    return experiment("Merkle path", r"Choose leaf $i$ with hash $h_i$. Here $L,R$ are the left and right parents, $H$ hashes and $\parallel$ joins values in order.",
                      ['1','2','3','4'], [tree(i) for i in range(1,5)], 2)

def fdh():
    base = r'''<table class="matrix"><thead><tr><th>Message</th><th>Hash</th><th>Root</th></tr></thead>
<tbody><tr class="{}"><td>blue</td><td>9</td><td>4</td></tr>
<tr class="{}"><td>red</td><td>13</td><td>{}</td></tr></tbody></table>'''
    return experiment("Simulated RSA requests",r"Try each request from the same starting table.",
        ['Sign blue','Sign red','Forge red'], [
          base.format('seen','','?')+r'<p><strong>Return 4.</strong> The reduction chose 4 first, so it knows a signature. Indeed $4^3=64$ leaves $9$ modulo $55$.</p>',
          base.format('','sent','?')+r'<p><strong>Abort this run.</strong> Red holds the challenge 13. The reduction has no stored root for it. It guessed the wrong message to leave unsigned.</p>',
          base.format('','seen','7')+r'<p><strong>Extract 7.</strong> Suppose the forger supplies 7 for unsigned red. Its cube is 343, which leaves 13 modulo 55. The forgery solves the challenge.</p>'])

LABS = {1:{"Fresh or replayed?":freshness}, 2:{"Signing 101":lamport}, 3:{"Sign a number":dlog},
        4:{"Two ways to forge":certificates,"The four-leaf path":merkle}, 5:{"Signing without the key":fdh}}
