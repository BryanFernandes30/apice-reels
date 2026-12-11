import json
def sc(dur,html): return {"dur":dur,"html":html}
EY=lambda t:f"<div class='eyebrow' data-in='0'>{t}</div>"
CTA=lambda dur,t="Link na bio →":sc(dur,"<div class='eyebrow' data-in='0'>Estúdio de sites para empresas</div><div class='big' data-in='0.1'>Levamos sua empresa <span class='acc'>ao topo.</span></div><div class='sub' data-in='0.35'>Sites sob medida, hospedagem e suporte.</div><div class='btn' data-in='0.6'>"+t+"</div>")
def item(n,t,s,d=3.0): return sc(d,f"<div class='num' data-in='0'>{n}</div><div class='mid' data-in='0.1'>{t}</div><div class='sub' data-in='0.4'>{s}</div>")
V={
2:dict(name="mito-verdade",beat=0.6,shift=2,cx=420,cy=900,scenes=[
 sc(3.0,EY("Mito ou verdade")+"<div class='big' data-in='0.15'>“Meu Instagram já <span class='acc'>basta</span>.”</div>"),
 sc(3.6,"<div class='eyebrow' data-in='0'>Mito</div><div class='mid' data-in='0.1'>Rede social é suficiente para vender.</div><div class='sub' data-in='0.4'>É um bom começo, mas não é tudo.</div>"),
 sc(4.2,"<div class='eyebrow' data-in='0'>Verdade</div><div class='mid' data-in='0.1'>Rede social é <span class='acc'>aluguel</span>. O site é <span class='acc'>seu</span>.</div><div class='sub' data-in='0.4'>As regras da plataforma mudam. O seu endereço na internet fica com você.</div>"),
 CTA(3.6)]),
3:dict(name="checklist",beat=0.5,shift=-2,cx=700,cy=700,scenes=[
 sc(3.0,EY("Checklist")+"<div class='big' data-in='0.15'>O que todo site profissional <span class='acc'>precisa ter</span></div>"),
 item("01","Abrir <span class='acc'>rápido</span> no celular.","A maioria dos clientes chega pelo celular."),
 item("02","Botão de <span class='acc'>WhatsApp</span> à vista.","Sem o cliente precisar procurar."),
 item("03","Dizer o que você faz em <span class='acc'>5 segundos</span>.","Direto, sem enrolação."),
 item("04","Ser <span class='acc'>encontrado</span> no Google.","Título e descrição bem feitos ajudam."),
 CTA(3.5)]),
4:dict(name="erros",beat=0.6,shift=0,cx=640,cy=1000,scenes=[
 sc(3.0,EY("Atenção")+"<div class='big' data-in='0.15'>3 erros que <span class='acc'>afastam</span> clientes do seu site</div>"),
 item("01","Texto <span class='acc'>demais</span>.","Quem tem pressa não lê parágrafo longo."),
 item("02","Sem um <span class='acc'>caminho</span> para o contato.","O cliente quer saber como chamar você."),
 item("03","Não funciona <span class='acc'>bem</span> no celular.","Se trava ou corta, o cliente sai."),
 CTA(3.6,"Peça seu orçamento →")]),
5:dict(name="processo",beat=0.5,shift=3,cx=300,cy=760,scenes=[
 sc(3.0,EY("Bastidores")+"<div class='big' data-in='0.15'>Como a <span class='acc'>Ápice</span> trabalha</div>"),
 item("01","Entendemos o seu <span class='acc'>negócio</span>.","Antes de desenhar qualquer coisa."),
 item("02","Criamos um site <span class='acc'>sob medida</span>.","Pensado para o seu cliente."),
 item("03","Publicamos e cuidamos da <span class='acc'>hospedagem</span>.","Sem você se preocupar com a parte técnica."),
 item("04","Acompanhamos com <span class='acc'>suporte</span> e relatório mensal.","Você vê como o site está indo."),
 CTA(3.0)]),
6:dict(name="relatorio",beat=0.6,shift=-4,cx=760,cy=880,scenes=[
 sc(3.0,EY("Pergunta rápida")+"<div class='big' data-in='0.15'>Seu site te mostra <span class='acc'>números</span> todo mês?</div>"),
 item("01","Quantas pessoas <span class='acc'>visitaram</span>.","Para saber se o site é visto.",3.0),
 item("02","De onde elas <span class='acc'>vieram</span>.","Google, Instagram, indicação.",3.0),
 item("03","Quantas clicaram para <span class='acc'>chamar você</span>.","O número que importa para vender.",3.0),
 sc(3.6,"<div class='eyebrow' data-in='0'>Na Ápice</div><div class='big' data-in='0.1'>Isso vem <span class='acc'>incluso</span>.</div><div class='sub' data-in='0.35'>Relatório mensal de desempenho para cada cliente.</div><div class='btn' data-in='0.6'>Link na bio →</div>")]),
7:dict(name="rapido",beat=0.5,shift=5,cx=520,cy=1100,scenes=[
 sc(3.0,EY("Dica rápida")+"<div class='big' data-in='0.15'>Sua empresa tem um <span class='acc'>endereço</span> na internet?</div>"),
 sc(3.5,"<div class='mid' data-in='0.1'>Perfil de rede social <span class='acc'>não</span> é endereço próprio.</div><div class='sub' data-in='0.4'>O cliente que pesquisa no Google quer um site para conhecer sua empresa.</div>"),
 sc(3.5,"<div class='mid' data-in='0.1'>Um site simples e bem feito já <span class='acc'>passa confiança</span>.</div><div class='sub' data-in='0.4'>Serviços, contato e WhatsApp num só lugar.</div>"),
 CTA(3.5,"Peça seu orçamento →")]),
}
# visual de cada video: theme (escuro, claro, azul, verde, amarelo, coral, lilas, rosa, menta),
# bg (contours, rings, grid, stripes, blobs, waves), layout (left, center, card). Variar sempre.
VIS={2:("escuro","contours","left"),3:("claro","grid","left"),4:("coral","stripes","center"),
 5:("azul","rings","card"),6:("verde","waves","left"),7:("amarelo","blobs","center")}
for k,v in V.items():
    th,bg,lay=VIS[k]
    spec={"cx":v["cx"],"cy":v["cy"],"theme":th,"bg":bg,"layout":lay,"scenes":v["scenes"]}
    json.dump(spec,open(f"v{k:02d}.json","w"),ensure_ascii=False)
    tot=sum(s["dur"] for s in v["scenes"]); t=0; cuts=[]
    for s in v["scenes"][:-1]: t+=s["dur"]; cuts.append(round(t,2))
    print(k,v["name"],tot,v["beat"],v["shift"],",".join(map(str,cuts)))
