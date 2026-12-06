"""Build outbox/index.html: one card per unsent lead with tap-to-send links (WhatsApp, text, email, form). Usage: python3 tools/outbox.py"""
import re, json, html
SIGN = 'LOLCorp PVT LTD · sales@lolcorp.co.uk · WhatsApp +44 7576 280031'
SKIP = {'Ignite Heating Services', 'ADW Plumbing & Heating', 'Julie Nicholas Florist'}  # declined or already sent
# extra contact details from leads.md (mobiles may have WhatsApp)
EXTRA = {
 'Scott Davidson Plumbing and Heating': dict(mobile='07949 170843', town='Kendal'),
 'Grant Bond Plumbing & Heating': dict(mobile='07507 461500', town='Kendal'),
 'JM Plumbing & Heating': dict(mobile='07776 208068', town='Kendal'),
 'Botanique': dict(mobile='07719 062331', town='Shrewsbury'),
 'Teasel & Bloom': dict(mobile='07479 607203', form='https://www.teaselandbloom.com/contact-1', town='Shrewsbury'),
 'The Florist, Spring Gardens': dict(form='https://www.theshrewsburyflorist.co.uk/contact-us', town='Shrewsbury'),
 'Juliet Chilton': dict(form='https://julietchilton.co.uk/pages/contact', town='Shrewsbury'),
 'Argyle House': dict(phone='01947 821877', town='Whitby'), 'Abbotsleigh of Whitby': dict(phone='01947 601118', town='Whitby'),
 'Riviera Guesthouse': dict(form='https://rivierawhitby.com/contact/', town='Whitby'), 'Lavinia House': dict(phone='01947 602945', town='Whitby'),
 'Haven Crest': dict(phone='01947 605187', town='Whitby'),
 'BeBaBo': dict(phone='01423 500660', form='https://bebabo.co.uk/', town='Harrogate'), 'The Phoenix Lounge': dict(phone='01423 522530', town='Harrogate'),
 'Charles Hanson': dict(phone='01423 567977', town='Harrogate'), 'Kin & Co': dict(phone='01423 541203', town='Harrogate'),
 'Peter Gotthard': dict(phone='01423 504301', town='Harrogate'),
 'Awaken Images': dict(mobile='07751 604315', form='https://awakenimages.co.uk/contact', town='Bury St Edmunds'),
 'Sharon Cudworth': dict(mobile='07912 091533', town='Bury St Edmunds'), 'Frances Foster': dict(town='Bury St Edmunds'),
 'Paul Fox': dict(form='https://www.paulfoxphotography.net/', town='Bury St Edmunds'),
 'Bethany Smith': dict(form='https://bethanysmithphotography.co.uk/contact', town='Bury St Edmunds'),
 'Candlesticks': dict(phone='01780 764033', town='Stamford'),
 'Café au Chocolat': dict(mobile='07825 543538', form='https://www.cafeauchocolat.co.uk/contact', town='Stamford'),
 'Myriad Organics': dict(phone='01584 872665', town='Ludlow'),
 'Andrew Francis Butchers': dict(phone='01584 874572', town='Ludlow'),
 'Arden Books': dict(phone='01497 820471', town='Hay-on-Wye'),
 'Francis Edwards': dict(phone='01497 820071', form='https://www.francisedwards.co.uk/contact.php', town='Hay-on-Wye'),
 'Rye Pottery': dict(phone='01797 223038', town='Rye'),
 'Halcyon Days Rye': dict(mobile='07968 625130', town='Rye'),
 'Paw Prints Cattery': dict(phone='01278 722252', town='Burtle'),
 'Muchelney Cattery': dict(mobile='07521 261437', phone='01458 250080', form='https://muchelneycattery.co.uk/', town='Muchelney'),
 'Dance at 8': dict(phone='01905 427511', town='Worcester'),
 'Worcester Dance Centre': dict(mobile='07818 406108', phone='01905 424415', form='http://www.theworcesterdancecentre.co.uk/contactregisterinterest.html', town='Worcester'),
 'Ivy Upholstery': dict(mobile='07725 369731', town='Blofield'),
 'Perkins & Gibbs': dict(phone='01986 896655', town='Earsham'),
 'Dundry Nurseries': dict(phone='01452 713124', town='Cheltenham'),
 'Gotherington Nurseries': dict(phone='01242 676722', town='Gotherington'),
}
leads = []
for sec in re.split(r'^## ', open('drafts.md').read(), flags=re.M)[1:]:
    head, *rest = sec.split('\n'); body = '\n'.join(rest)
    name = re.sub(r'\s*\(.*$', '', head).strip()
    if name in SKIP or name not in EXTRA: continue
    subj = re.search(r'^Subject: (.+)$', body, re.M)
    msg = re.search(r'^(Hi|Hello)\b.+$', body, re.M).group(0).strip()
    email = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', head)
    url = re.search(r'https://outreach\.lolcorp\.co\.uk/previews/[\w-]+/', msg)
    leads.append(dict(name=name, subject=subj.group(1) if subj else f'A free website concept for {name}', msg=msg + '\n\n' + SIGN,
                      email=email.group(0).rstrip('.') if email else '', preview=url.group(0) if url else '', **EXTRA[name]))
data = json.dumps(leads, ensure_ascii=False).replace('</', '<\\/')
page = open('tools/outbox_template.html').read().replace('/*DATA*/[]', data)
open('outbox/index.html', 'w').write(page)
print(len(leads), 'leads;', sum(1 for l in leads if l.get('mobile')), 'with a mobile')
