# Reviewer-widget tests in headless Chrome: mimics Anki swapping card HTML on
# one page (scripts re-run in order, window state persists).
# Run: python tests/test_widget.py
import json, os, re, html, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "llm_answer_grader"))
import webui

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FRONT = "<div id=q data-llm-question>OWN Q</div>"
BACK = FRONT + "<hr id=answer><div id=a data-llm-answer>OWN A</div><div id=rule>RULE</div>"
GEN = {"id": "g1", "question": "GENERATED Q", "answer": "RÉPONSE GÉNÉRÉE"}
W = lambda cid, gen, side, opts=None: webui.widget_html(cid, None, {}, None, gen, side, opts)
HIDE = {"hideAnswerWhenGraded": True}
P = {"A_q": FRONT + W(1, GEN, "question"), "A_a": BACK + W(1, GEN, "answer")}
for i in range(2, 9):
    P[f"q{i}"] = FRONT + W(i, {"pending": True}, "question")
    P[f"a{i}"] = BACK + W(i, None, "answer")
P["F_q"] = "<div>Static front</div>" + W(20, dict(GEN, id="g20"), "question")
P["F_a"] = "<div>Static front</div><hr id=answer><div>Static back</div>" + W(20, dict(GEN, id="g20"), "answer")
P["P_q"] = "<div>Static front</div>" + W(21, {"pending": True}, "question")
P["K_q"] = FRONT + W(30, dict(GEN, id="g30"), "question", HIDE)
P["K_a"] = BACK + W(30, dict(GEN, id="g30"), "answer", HIDE)
P["L_q"] = FRONT + W(31, None, "question", HIDE)
P["L_a"] = BACK + W(31, None, "answer", HIDE)
P["M_a"] = BACK + W(32, None, "answer", HIDE)
P["N_q"] = FRONT + W(33, None, "question")
P["N_a"] = BACK + W(33, None, "answer")

JS = r"""
var calls=[]; window.pycmd=function(m){calls.push(m)};
function show(h){var qa=document.getElementById('qa');qa.innerHTML=h;
 Array.from(qa.querySelectorAll('script')).forEach(function(o){var s=document.createElement('script');s.text=o.text;o.replaceWith(s);});}
var log=[];
function txt(sel){var e=document.querySelector(sel);return e?e.textContent:null}
function vis(sel){var e=document.querySelector(sel);return !!e && e.style.display!=='none'}
function box(){return txt('.lag-box')||''}
function check(n,c,d){log.push((c?'PASS ':'FAIL ')+n+(c?'':'  :: '+d));}
function feedback(id){LLMGrader.showFeedback({cardId:id, grading:{verdict:'correct',score:100,corrected_version:'',feedback:[],alternatives:[],suggested_rating:'easy'}});}
// A: generation ready at mount
show(P.A_q); check('A generated shown', txt('#q')==='GENERATED Q', txt('#q'));
check('A genshown sent', calls.some(function(m){return m.indexOf('genshown')>=0 && m.indexOf('"g1"')>=0}), calls.join());
show(P.A_a); check('A back', txt('#q')==='GENERATED Q' && txt('#a')==='RÉPONSE GÉNÉRÉE', txt('#a'));
// B: pending -> held -> arrives
show(P.q2); check('B held, no old question', txt('#q')==='…', txt('#q'));
check('B status + link', box().indexOf('Writing a fresh question')>=0 && !!document.querySelector('.lag-link'), box());
LLMGrader.showGeneration({cardId:2, gen:{id:'g2',question:'GQ2',answer:'GA2'}});
check('B swapped in', txt('#q')==='GQ2' && !document.querySelector('.lag-q-pending'), txt('#q'));
show(P.a2); check('B back', txt('#q')==='GQ2' && txt('#a')==='GA2', txt('#a'));
// C: typing while held still gets the generated question
show(P.q3); var ta=document.querySelector('.lag-textarea'); ta.value='x'; ta.dispatchEvent(new Event('input'));
LLMGrader.showGeneration({cardId:3, gen:{id:'g3',question:'GQ3',answer:'GA3'}});
check('C applied despite typing', txt('#q')==='GQ3', txt('#q'));
// G: "use the card's own"
show(P.q4); document.querySelector('.lag-link').click();
check('G own revealed', txt('#q')==='OWN Q' && !document.querySelector('.lag-q-pending'), txt('#q'));
LLMGrader.showGeneration({cardId:4, gen:{id:'g4',question:'GQ4',answer:'GA4'}});
check('G late gen ignored', txt('#q')==='OWN Q', txt('#q'));
show(P.a4); check('G back is own pair', txt('#q')==='OWN Q' && txt('#a')==='OWN A', txt('#a'));
// D: flip while held
show(P.q5); show(P.a5); check('D back own pair', txt('#q')==='OWN Q' && txt('#a')==='OWN A', txt('#q'));
// E: failure
show(P.q6); LLMGrader.generationFailed({cardId:6, message:'Rate limited'});
check('E own revealed + message', txt('#q')==='OWN Q' && box().indexOf("Couldn't generate a fresh question: Rate limited")>=0, box());
// F: template without markers
show(P.F_q); check('F question in widget', txt('.lag-genq')==='GENERATED Q', box());
show(P.F_a); check('F reference in widget', box().indexOf('RÉPONSE GÉNÉRÉE')>=0, box());
show(P.P_q); check('F pending keeps static front', txt('#qa div')==='Static front' && box().indexOf('start typing')>=0, box());
// K: hide answer key once graded (graded on the front)
show(P.K_q); feedback(30); show(P.K_a);
check('K answer key hidden after grading', !vis('#a') && txt('#lag-show-answer')==='Show answer key', txt('#lag-show-answer'));
check('K rule still visible', vis('#rule'), '');
document.getElementById('lag-show-answer').click();
check('K link reveals key', vis('#a') && txt('#a')==='RÉPONSE GÉNÉRÉE' && !document.getElementById('lag-show-answer'), txt('#a'));
// L: not graded -> key shown
show(P.L_q); show(P.L_a); check('L ungraded shows key', vis('#a') && !document.getElementById('lag-show-answer'), '');
// M: graded while on the back -> key folds away
show(P.M_a); check('M before grading shown', vis('#a'), ''); feedback(32);
check('M after grading hidden', !vis('#a') && !!document.getElementById('lag-show-answer'), '');
// N: option off -> key stays after grading
show(P.N_q); feedback(33); show(P.N_a); check('N option off keeps key', vis('#a') && !document.getElementById('lag-show-answer'), '');
// H/I: timeout falls back; next card gets its own timer
LLMGrader.genTimeoutMs = 60; show(P.q7); check('H held before timeout', txt('#q')==='…', txt('#q'));
setTimeout(function(){
  check('H timed out -> own', txt('#q')==='OWN Q' && box().indexOf('took too long')>=0, box());
  show(P.q8); setTimeout(function(){
    check('I next card times out too', txt('#q')==='OWN Q', txt('#q'));
    document.getElementById('out').textContent=log.join('\n');
  }, 200);
}, 200);
"""

page = ('<!doctype html><html><head><meta charset="utf-8"></head><body><div id=qa></div><pre id=out></pre><script>var P='
        + json.dumps(P).replace("</", "<\\/") + ";" + JS + "</script></body></html>")
with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "harness.html")
    open(path, "w", encoding="utf-8").write(page)
    dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=5000",
                          "--dump-dom", "file://" + path], capture_output=True, text=True, timeout=90).stdout
m = re.search(r'<pre id="out">(.*?)</pre>', dom, re.S)
out = html.unescape(m.group(1)) if m else ""
print(out or "NO OUTPUT (script error)")
sys.exit(0 if out and "FAIL" not in out else 1)
