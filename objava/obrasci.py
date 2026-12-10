"""Spaja sve obrasce u site/ na Web3Forms (upiti stižu na info@fielnode.hr).
Pokreće ga objava/pripremi.sh nakon kopiranja pregleda."""
import glob, re, sys

KLJUC = "80a42a11-ff94-4add-90e6-99e82cb795ce"  # Web3Forms Access Key (javni po dizajnu)
STARI = "f.addEventListener('submit',function(e){e.preventDefault();var s=f.querySelector('.sent');if(s)s.hidden=false;});"
NOVI = ("f.addEventListener('submit',function(e){e.preventDefault();"
  "var s=f.querySelector('.sent'),b=f.querySelector('[type=submit]');"
  "if(!f.checkValidity()){f.reportValidity();return;}"
  "var d={access_key:'" + KLJUC + "',subject:'Novi upit s fielnode.hr',from_name:'fielnode.hr',"
  "stranica:location.pathname,botcheck:''};"
  "[].forEach.call(f.elements,function(el){if(!el.name||el.type==='file'||el.type==='submit'||el.type==='button')return;"
  "if((el.type==='checkbox'||el.type==='radio')&&!el.checked)return;"
  "d[el.name]=d[el.name]?d[el.name]+', '+el.value:el.value;});"
  "var hp=f.querySelector('[name=botcheck]');if(hp&&hp.checked)return;"
  "if(b){b.disabled=true;b.dataset.t=b.textContent;b.textContent='Šaljem...';}"
  "fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)})"
  ".then(function(r){return r.json();}).then(function(j){if(!j.success)throw 0;"
  "if(s){s.innerHTML='Hvala, upit je poslan. Javit ćemo vam se u najkraćem roku.';s.hidden=false;}"
  "if(b)b.textContent='Poslano';f.querySelectorAll('input,select,textarea').forEach(function(x){if(x.name!=='botcheck')x.disabled=true;});})"
  ".catch(function(){if(s){s.innerHTML='Slanje nije uspjelo. Nazovite nas na <a href=\"tel:+38598802490\">+385 98 802 490</a> ili pišite na <a href=\"mailto:info@fielnode.hr\">info@fielnode.hr</a>.';s.hidden=false;}"
  "if(b){b.disabled=false;b.textContent=b.dataset.t;}});});")
HONEYPOT = '<input type="checkbox" name="botcheck" class="hp" style="display:none" tabindex="-1" autocomplete="off">'
NACRTI = re.compile(r'<label for="c-nacrti">.*?</label>', re.S)
NACRTI_NOVO = '<p class="hint">Tlocrt, nacrt ili fotografije (nije obavezno) pošaljite nakon upita na <a href="mailto:info@fielnode.hr">info@fielnode.hr</a>.</p>'

PRIVATNOST = ('<p style="font-size:.75rem;opacity:.65;margin:.6rem 0 0">Podatke iz upita koristimo samo za odgovor i ponudu. '
              '<a href="pravila-privatnosti.html" style="color:inherit">Pravila privatnosti</a></p>')

greske = 0
for p in sorted(glob.glob(sys.argv[1] + "/*.html")):
    s = open(p).read()
    if "<form" not in s:
        continue
    if STARI not in s:
        print("UPOZORENJE: nije nađen stari handler u", p); greske += 1; continue
    s = s.replace(STARI, NOVI)
    s = re.sub(r'(<form class="form[^"]*" id="[^"]+" novalidate>)', r'\1' + HONEYPOT, s)
    s = re.sub(r'<p class="sent" hidden>.*?</p>', PRIVATNOST + '<p class="sent" hidden></p>', s, flags=re.S)
    s = NACRTI.sub(NACRTI_NOVO, s)
    open(p, "w").write(s)
    print("obrazac spojen:", p)
sys.exit(1 if greske else 0)
