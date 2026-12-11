from __future__ import annotations
import io, csv, zipfile, re, base64, json
from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from PIL import Image, ImageOps, ImageDraw
import plotly.graph_objects as go
import plotly.io as pio
import streamlit.components.v1 as components
Image.MAX_IMAGE_PIXELS = 220_000_000
st.set_page_config(page_title="LAM+ LineScan QC", page_icon="🧪", layout="wide")
COLS=["Position[mm]","Red","Green","Blue","l*","a*","b*"]
REASONS=["CRACK","VOID","DISTURBANCE","LOW_QUALITY","OTHER"]
REASON_LABEL={"CRACK":"Crack","VOID":"Void","DISTURBANCE":"Disturbance","LOW_QUALITY":"Low quality","OTHER":"Other"}
LANGS={"Português":"pt","English":"en"}
T={
"pt":{"title":"LAM+ LineScan QC","tag":"Controle de qualidade e composição de dados Avaatech Line Scan","project":"Identificação do projeto / testemunho","upload":"1 · Cadastro de seções","qc":"2 · Seções e QC","composite":"3 · Composite","export":"4 · Exportação","add":"Adicionar seção","sid":"Identificação da seção","txt":"Arquivo de cores Avaatech (TXT)","img":"Imagem Line Scan correspondente (opcional)","confirm":"Confirmar e adicionar seção","next":"Adicionar outra seção","loaded":"Seções cadastradas","active":"Seção ativa","geom":"Geometria física na sequência","rt":"Real Top (mm)","rb":"Real Base (mm)","origin":"Origem local do TXT (mm)","originhelp":"Primeira coordenada local do arquivo TXT. É usada para alinhar a coordenada local com o Real Top.","crop":"Recorte para análise","ct":"Crop Top (mm)","cb":"Crop Base (mm)","image":"Prévia da imagem e marcações QC","manual":"Intervalos QC manuais","start":"Início (mm)","end":"Fim (mm)","reason":"Motivo","action":"Ação","mark":"Apenas marcar","exclude":"Excluir da curva CLEAN","addint":"Adicionar intervalo","remove":"Remover seção","profile":"Perfil de cor da seção","make":"Gerar Composite","physicalgap":"Gaps físicos preservados","overlap":"Sobreposição detectada: exportação bloqueada","qcinfo":"Flag 0 = aceitável · Flag 1 = excluído/reduzido. QC mantém ambos; CLEAN mantém apenas Flag 0.","download":"Baixar pacote completo","language":"Idioma","none":"Nenhuma seção cadastrada.","saved":"Seção adicionada com sucesso.","select":"Selecione primeiro o TXT e associe a imagem correspondente antes de confirmar.","manualrecommended":"Recomendado: revise a imagem e cadastre os intervalos manualmente.","space":"Espaço de cor do perfil","lab":"CIELAB (L*, a*, b*)","rgb":"RGB (Red, Green, Blue)"},
"en":{"title":"LAM+ LineScan QC","tag":"Avaatech Line Scan data quality control and compositing","project":"Project / core identifier","upload":"1 · Add sections","qc":"2 · Sections & QC","composite":"3 · Composite","export":"4 · Export","add":"Add section","sid":"Section identifier","txt":"Avaatech color file (TXT)","img":"Corresponding Line Scan image (optional)","confirm":"Confirm and add section","next":"Add another section","loaded":"Registered sections","active":"Active section","geom":"Physical geometry in the sequence","rt":"Real Top (mm)","rb":"Real Base (mm)","origin":"TXT local origin (mm)","originhelp":"First local coordinate in the TXT file. Aligns local coordinates with Real Top.","crop":"Analysis crop","ct":"Crop Top (mm)","cb":"Crop Base (mm)","image":"Image preview and QC overlays","manual":"Manual QC intervals","start":"Start (mm)","end":"End (mm)","reason":"Reason","action":"Action","mark":"Mark only","exclude":"Exclude from CLEAN curve","addint":"Add interval","remove":"Remove section","profile":"Section color profile","make":"Build Composite","physicalgap":"Physical gaps preserved","overlap":"Overlap detected: export blocked","qcinfo":"Flag 0 = acceptable · Flag 1 = excluded/reduced quality. QC retains both; CLEAN retains Flag 0 only.","download":"Download complete package","language":"Language","none":"No sections registered.","saved":"Section added successfully.","select":"Select the TXT and its corresponding image before confirming.","manualrecommended":"Recommended: inspect the image and register intervals manually.","space":"Profile color space","lab":"CIELAB (L*, a*, b*)","rgb":"RGB (Red, Green, Blue)"}}
def tr(k): return T[st.session_state.get('lang','pt')].get(k,k)
def safe(s): return re.sub(r'[^A-Za-z0-9_.-]+','_',str(s)).strip('_') or 'Section'
def parse_txt(file):
    raw=file.getvalue() if hasattr(file,'getvalue') else Path(file).read_bytes(); lines=raw.decode('utf-8-sig',errors='replace').splitlines()
    if len(lines)<3: raise ValueError('TXT inválido: esperado cabeçalho, metadados e dados.')
    header=next(csv.reader([lines[0]],skipinitialspace=True)); meta=next(csv.reader([lines[1]],skipinitialspace=True))
    df=pd.read_csv(io.BytesIO(raw),skiprows=2,header=None,usecols=range(7),names=COLS,skipinitialspace=True,encoding='utf-8-sig')
    for c in COLS: df[c]=pd.to_numeric(df[c],errors='coerce')
    df=df.dropna(subset=['Position[mm]']).sort_values('Position[mm]').drop_duplicates('Position[mm]').reset_index(drop=True)
    if df.empty: raise ValueError('Nenhuma medição válida encontrada.')
    return header,meta,df,raw
def make_section(sid,txt,img):
    h,m,d,raw=parse_txt(txt); name=txt.name
    match=re.search(r'(?<!\d)(\d+)-(\d+)mm',name,re.I)
    rt=float(match.group(1)) if match else float(d['Position[mm]'].min()); rb=float(match.group(2)) if match else float(d['Position[mm]'].max())
    origin=float(d['Position[mm]'].min()); span=rb-rt
    return {'id':sid,'txt_name':name,'image_name':img.name if img else None,'header':h,'metadata':m,'raw':d,'raw_bytes':raw,'image_bytes':img.getvalue() if img else None,'real_top':rt,'real_base':rb,'local_origin':origin,'crop_top':origin,'crop_base':min(float(d['Position[mm]'].max()),origin+span),'intervals':pd.DataFrame(columns=['Start_mm','End_mm','Reason','Action']),'candidates':pd.DataFrame()}
@st.cache_data(show_spinner=False, max_entries=24)
def process_cached(raw, crop_top, crop_base, local_origin, real_top, real_base, interval_records):
    d=raw.loc[raw['Position[mm]'].between(float(crop_top),float(crop_base),inclusive='both')].copy()
    d['QC_Flag']=0; d['QC_Reason']='OK'; d['QC_Action']='KEEP'; d['Data_Type']='MEASURED'; d['Gap_ID']=''
    for r in interval_records:
        a,b=sorted((float(r['Start_mm']),float(r['End_mm'])))
        mask=d['Position[mm]'].between(a,b)
        d.loc[mask,'QC_Flag']=1; d.loc[mask,'QC_Reason']=str(r['Reason'])
        action=str(r.get('Action','EXCLUDE') or 'EXCLUDE').upper()
        if action not in ('MARK','EXCLUDE'): action='EXCLUDE'
        d.loc[mask,'QC_Action']=action
    d['Section_ID']=''; d['Real_Top_mm']=float(real_top); d['Real_Base_mm']=float(real_base)
    d['Composite_Position_mm']=float(real_top)+(d['Position[mm]']-float(local_origin))
    return d.reset_index(drop=True)
def process(sec):
    lo,hi=float(sec['crop_top']),float(sec['crop_base']); origin=float(sec['local_origin'])
    if lo>=hi: raise ValueError(f"{sec['id']}: Crop Top precisa ser menor que Crop Base.")
    if sec['real_top']>=sec['real_base']: raise ValueError(f"{sec['id']}: Real Top precisa ser menor que Real Base.")
    raw=sec['raw']
    if lo<raw['Position[mm]'].min()-1e-6 or hi>raw['Position[mm]'].max()+1e-6: raise ValueError('Recorte fora dos dados TXT.')
    if lo<origin-1e-6 or hi>origin+(sec['real_base']-sec['real_top'])+1e-6: raise ValueError('Recorte excede a extensão física da seção.')
    records=sec['intervals'].dropna(subset=['Start_mm','End_mm','Reason']).to_dict('records')
    for record in records:
        record.setdefault('Action','EXCLUDE')
    d=process_cached(raw,lo,hi,origin,sec['real_top'],sec['real_base'],records)
    d['Section_ID']=sec['id']
    return d

def _apply_original_plot_style(fig, xcol, title, height=390):
    """Restore the dark interactive Plotly appearance shown in the original v1 UI."""
    dark_bg = '#171717'
    muted_text = '#b8b8b8'
    grid = 'rgba(210,210,210,0.13)'
    fig.update_layout(
        template='plotly_dark',
        title=dict(text=title, x=0.0, xanchor='left',
                   font=dict(size=16, family='Arial', color='#f0f0f0')),
        height=height,
        margin=dict(l=52, r=18, t=42, b=54),
        hovermode='x',
        hoverlabel=dict(bgcolor='#242424', bordercolor='#555555',
                        font=dict(color='#eeeeee', family='Arial', size=12)),
        legend=dict(orientation='h', yanchor='top', y=-0.13,
                    xanchor='left', x=0.0,
                    font=dict(size=11, family='Arial', color=muted_text),
                    bgcolor='rgba(0,0,0,0)'),
        paper_bgcolor=dark_bg,
        plot_bgcolor=dark_bg,
        font=dict(family='Arial', size=11, color=muted_text),
    )
    fig.update_xaxes(
        title_text='Profundidade local (mm)' if xcol == 'Position[mm]' else 'Profundidade composta (mm)',
        showgrid=True, gridcolor=grid, gridwidth=1,
        zeroline=False, showline=False,
        ticks='outside', tickcolor=muted_text, tickfont=dict(color=muted_text),
        title_font=dict(color=muted_text, size=12),
    )
    fig.update_yaxes(
        title_text='', showgrid=True, gridcolor=grid, gridwidth=1,
        zeroline=False, showline=False,
        ticks='outside', tickcolor=muted_text, tickfont=dict(color=muted_text),
    )
    return fig


def profile_fig(df,xcol='Position[mm]',title=None,space='CIELAB'):
    cols=['l*','a*','b*'] if space=='CIELAB' else ['Red','Green','Blue']
    title=title or ('Perfil L*, a*, b*' if space=='CIELAB' else 'Perfil Red, Green, Blue')
    # Space-specific colors: CIELAB follows the positive axis directions; RGB uses channel colors.
    colors = (['#D9D9D9', '#FF6B6B', '#FFD166'] if space == 'CIELAB'
              else ['#FF4D4D', '#45D483', '#4D9FFF'])
    fig=go.Figure()
    for col,color in zip(cols,colors):
        fig.add_trace(go.Scatter(x=df[xcol],y=df[col],mode='lines',name=col,
                                 line={'color':color,'width':1.15},
                                 hovertemplate='%{x:.3f}<br>'+col+': %{y:.3f}<extra></extra>'))
    bad=df[df['QC_Flag'].eq(1)]
    if len(bad):
        fig.add_trace(go.Scatter(x=bad[xcol],y=bad[cols[0]],mode='markers',
                                 name='Flag 1 ('+cols[0]+')',
                                 marker={'color':'#ff9f43','size':3},
                                 hovertemplate='QC Flag 1<br>%{x:.3f}<extra></extra>'))
    return _apply_original_plot_style(fig,xcol,title,height=390)


def clean_profile(df, xcol='Position[mm]', title=None, space='CIELAB'):
    """CLEAN profile with real gaps and the original dark Plotly appearance."""
    cols=['l*','a*','b*'] if space=='CIELAB' else ['Red','Green','Blue']
    title=title or ('Perfil CLEAN · L*, a*, b*' if space=='CIELAB' else 'Perfil CLEAN · Red, Green, Blue')
    plot=df.copy()
    excluded=plot['QC_Action'].eq('EXCLUDE') if 'QC_Action' in plot.columns else plot['QC_Flag'].eq(1)
    for col in cols:
        plot.loc[excluded,col]=np.nan
    colors = (['#D9D9D9', '#FF6B6B', '#FFD166'] if space == 'CIELAB'
              else ['#FF4D4D', '#45D483', '#4D9FFF'])
    fig=go.Figure()
    for col,color in zip(cols,colors):
        fig.add_trace(go.Scatter(x=plot[xcol],y=plot[col],mode='lines',name=col,
                                 connectgaps=False,line={'color':color,'width':1.15},
                                 hovertemplate='%{x:.3f}<br>'+col+': %{y:.3f}<extra></extra>'))
    marked=df[df['QC_Flag'].eq(1) & df.get('QC_Action',pd.Series('EXCLUDE',index=df.index)).eq('MARK')]
    if len(marked):
        fig.add_trace(go.Scatter(x=marked[xcol],y=marked[cols[0]],mode='markers',
                                 name='Flag 1 · apenas marcado',
                                 marker={'color':'#ff9f43','size':3}))
    return _apply_original_plot_style(fig,xcol,title,height=390)

def linked_preview(sec, df, space='CIELAB'):
    """Render profile and image with fixed crop/QC overlays and a linked hover marker."""
    fig=clean_profile(df,space=space)
    fig.update_layout(height=370,margin=dict(l=45,r=20,t=42,b=68),paper_bgcolor='#171717',plot_bgcolor='#171717')
    plot_html=pio.to_html(fig,full_html=False,include_plotlyjs=True,config={'responsive':True,'displaylogo':False})
    import re as _re
    m=_re.search(r'<div id="([^"]+)" class="plotly-graph-div"',plot_html)
    div_id=m.group(1) if m else None
    image_bytes=sec.get('image_bytes')
    if not image_bytes:
        components.html(plot_html,height=400,scrolling=False)
        return
    # Fixed image overlays: blue crop boundaries and translucent red manual-QC intervals.
    im=image_thumbnail(image_bytes).copy().convert('RGBA')
    w,h=im.size; draw=ImageDraw.Draw(im,'RGBA')
    x0=float(sec['raw']['Position[mm]'].min()); x1=float(sec['raw']['Position[mm]'].max())
    def px(depth): return int(np.clip((float(depth)-x0)/max(x1-x0,1e-9)*(w-1),0,w-1))
    for depth in [sec['crop_top'],sec['crop_base']]:
        x=px(depth); draw.line((x,0,x,h),fill=(35,125,255,245),width=max(2,round(w/1100)))
    for r in sec['intervals'].itertuples():
        if pd.isna(r.Start_mm) or pd.isna(r.End_mm): continue
        xa,xb=sorted((px(r.Start_mm),px(r.End_mm)))
        if xb<=xa: xb=min(w-1,xa+1)
        is_mark=getattr(r,'Action','EXCLUDE')=='MARK'
        fill=(255,159,67,42) if is_mark else (235,45,45,58)
        edge=(255,159,67,175) if is_mark else (235,45,45,190)
        draw.rectangle((xa,0,xb,h),fill=fill,outline=edge,width=max(1,round(w/1800)))
    buf=io.BytesIO(); im.save(buf,format='PNG')
    data_uri='data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode('ascii')
    x0=float(sec['raw']['Position[mm]'].min()); x1=float(sec['raw']['Position[mm]'].max())
    image_block=f'<div style="position:relative;width:100%;margin-top:8px"><img src="{data_uri}" style="display:block;width:100%;height:auto"/><div id="depth-marker" style="position:absolute;top:0;bottom:0;left:0%;width:2px;background:#00e676;box-shadow:0 0 3px #111;pointer-events:none"></div><div id="depth-label" style="position:absolute;top:4px;left:4px;background:rgba(0,0,0,.72);color:white;padding:3px 7px;border-radius:4px;font:12px sans-serif;pointer-events:none">Passe o mouse no gráfico</div></div>'
    html=f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0;font-family:Arial,sans-serif}} .hint{{font-size:12px;color:#666;margin:3px 0 6px}}</style></head><body>{plot_html}<div class="hint">Passe o cursor sobre o perfil CLEAN para localizar a posição correspondente na imagem.</div>{image_block}<script>
    const gd=document.getElementById({json.dumps(div_id)});
    const marker=document.getElementById('depth-marker'); const label=document.getElementById('depth-label');
    const xMin={x0}, xMax={x1};
    if(gd){{gd.on('plotly_hover',function(ev){{if(!ev.points||!ev.points.length)return;const x=Number(ev.points[0].x);const pct=Math.max(0,Math.min(100,((x-xMin)/(xMax-xMin||1))*100));marker.style.left=pct+'%';label.style.left=Math.min(82,Math.max(0,pct))+'%';label.textContent='Position[mm]: '+x.toFixed(3);}});gd.on('plotly_unhover',function(){{label.textContent='Passe o mouse no gráfico';}});}}
    </script></body></html>"""
    components.html(html,height=760,scrolling=False)

@st.cache_data(show_spinner=False, max_entries=12)
def image_thumbnail(image_bytes, max_width=2200):
    im=ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert('RGB')
    if im.width>max_width:
        nh=max(1,round(im.height*max_width/im.width))
        im=im.resize((max_width,nh),Image.Resampling.LANCZOS)
    return im
@st.cache_data(show_spinner=False, max_entries=12)
def get_image_dimensions(image_bytes):
    with Image.open(io.BytesIO(image_bytes)) as im:
        return ImageOps.exif_transpose(im).size
def overlay_image(sec):
    if not sec.get('image_bytes'): return None
    im=image_thumbnail(sec['image_bytes']).copy().convert('RGBA')
    w,h=im.size; draw=ImageDraw.Draw(im,'RGBA')
    # Calibração linear: eixo horizontal corresponde à extensão local completa do TXT.
    x0=float(sec['raw']['Position[mm]'].min()); x1=float(sec['raw']['Position[mm]'].max())
    def px(depth): return int(np.clip((float(depth)-x0)/max(x1-x0,1e-9)*w,0,w-1))
    for depth in [sec['crop_top'],sec['crop_base']]:
        x=px(depth); draw.line((x,0,x,h),fill=(0,255,110,230),width=2)
    for r in sec['intervals'].itertuples():
        if pd.isna(r.Start_mm) or pd.isna(r.End_mm): continue
        a,b=sorted((px(r.Start_mm),px(r.End_mm)))
        if b<=a: b=a+1
        draw.rectangle((a,0,b,h),fill=(255,35,35,65),outline=(255,40,40,210),width=1)
    return im

# session state
for k,v in {'sections':{},'project':'','core':'','lang':'pt','draft_id':'','draft_txt_sig':''}.items():
    if k not in st.session_state: st.session_state[k]=v
with st.sidebar:
    st.selectbox(tr('language'),list(LANGS),index=0 if st.session_state.lang=='pt' else 1,key='lang_choice',on_change=lambda:st.session_state.update(lang=LANGS[st.session_state.lang_choice]))
    st.subheader(tr('project'))
    st.text_input('Project ID',key='project',placeholder='Ex.: DGL1905')
    st.text_input('Core ID',key='core',placeholder='Ex.: T1')
    st.caption(tr('qcinfo'))
st.title(tr('title')); st.caption(tr('tag'))
tabs=st.tabs([tr('upload'),tr('qc'),tr('composite'),tr('export')])
with tabs[0]:
    st.subheader(tr('add'))
    with st.form('section_add_form',clear_on_submit=True):
        sid=st.text_input(tr('sid'),placeholder='Ex.: T1_S1A')
        txt=st.file_uploader(tr('txt'),type=['txt','csv'])
        img=st.file_uploader(tr('img'),type=['png','jpg','jpeg','webp','tif','tiff'])
        submit=st.form_submit_button(tr('confirm'),type='primary')
    if submit:
        if not txt: st.error(tr('select'))
        else:
            suggested=sid.strip()
            if not suggested:
                m=re.search(r'(T\d+_S\d+[A-Z]?)',txt.name,re.I); suggested=m.group(1).upper() if m else Path(txt.name).stem
            if suggested in st.session_state.sections: st.error('ID de seção já existe. Escolha outro ID ou remova a seção anterior.')
            else:
                try:
                    st.session_state.sections[suggested]=make_section(suggested,txt,img)
                    st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None)
                    st.success(tr('saved')+f' {suggested} · {len(st.session_state.sections[suggested]["raw"]):,} medições.')
                except Exception as e: st.error(str(e))
    if st.session_state.sections:
        st.markdown('#### '+tr('loaded'))
        st.dataframe(pd.DataFrame([{'Seção':s['id'],'TXT':s['txt_name'],'Imagem':s['image_name'] or 'Não associada','Medições':len(s['raw'])} for s in st.session_state.sections.values()]),use_container_width=True,hide_index=True)
        remove=st.selectbox(tr('remove'),list(st.session_state.sections),key='remove_section')
        if st.button(tr('remove')+' selecionada'):
            del st.session_state.sections[remove]; st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None); st.rerun()
    else: st.info(tr('none'))
with tabs[1]:
    if not st.session_state.sections: st.info(tr('none'))
    else:
        sid=st.selectbox(tr('active'),list(st.session_state.sections),key='active_section')
        sec=st.session_state.sections[sid]; raw=sec['raw']; mn=float(raw['Position[mm]'].min()); mx=float(raw['Position[mm]'].max())
        st.markdown('#### '+tr('geom'))
        st.caption('Real Top/Base definem a posição física na sequência. Crop Top/Base definem apenas o trecho usado na análise. Local Origin é a menor coordenada local encontrada no TXT.')
        with st.form(f'edit_geometry_{sid}'):
            a,b,c=st.columns(3)
            rt=a.number_input(tr('rt'),value=float(sec['real_top']),step=1.0,key=f'rt_{sid}')
            rb=b.number_input(tr('rb'),value=float(sec['real_base']),step=1.0,key=f'rb_{sid}')
            origin=c.number_input(tr('origin'),value=float(sec['local_origin']),step=.025,format='%.3f',key=f'origin_{sid}',help=tr('originhelp'))
            st.caption(f"Composite Offset atual = {sec['real_top']-sec['local_origin']:.3f} mm")
            st.markdown('#### '+tr('crop'))
            a,b=st.columns(2)
            ct=a.number_input(tr('ct'),min_value=mn,max_value=mx,value=float(np.clip(sec['crop_top'],mn,mx)),step=1.0,key=f'ct_{sid}')
            cb=b.number_input(tr('cb'),min_value=mn,max_value=mx,value=float(np.clip(sec['crop_base'],mn,mx)),step=1.0,key=f'cb_{sid}')
            apply_geometry=st.form_submit_button('Aplicar alterações de geometria e Crop',type='primary')
        if apply_geometry:
            sec['real_top']=float(rt); sec['real_base']=float(rb); sec['local_origin']=float(origin)
            sec['crop_top']=float(ct); sec['crop_base']=float(cb)
            st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None)
            st.success('Geometria e Crop atualizados.')
        st.markdown('#### '+tr('manual'))
        st.caption('Preencha ou edite todas as linhas e clique em “Aplicar intervalos QC”. A curva CLEAN só será atualizada depois da confirmação. Isso evita atualizações durante a edição.')
        editor_key=f'qc_editor_{sid}'
        # Display a sequential row number as the dataframe index, not as a required data field.
        # The index is regenerated from the committed interval rows and is excluded from QC data.
        intervals_for_editor=sec['intervals'].copy().reset_index(drop=True)
        intervals_for_editor.index=pd.RangeIndex(1,len(intervals_for_editor)+1,name='Nº')
        with st.form(f'qc_interval_form_{sid}', clear_on_submit=False):
            edit=st.data_editor(intervals_for_editor,num_rows='dynamic',key=editor_key,use_container_width=True,
                column_config={
                    'Start_mm':st.column_config.NumberColumn(tr('start'),format='%.3f'),
                    'End_mm':st.column_config.NumberColumn(tr('end'),format='%.3f'),
                    'Reason':st.column_config.SelectboxColumn(tr('reason'),options=REASONS),
                    'Action':st.column_config.SelectboxColumn(tr('action'),options=['EXCLUDE','MARK'],format_func=lambda x: tr('exclude') if x=='EXCLUDE' else tr('mark'))
                })
            apply_qc=st.form_submit_button('✓ Aplicar intervalos QC',type='primary')
        if apply_qc:
            candidate=edit[['Start_mm','End_mm','Reason','Action']].copy().reset_index(drop=True)
            candidate['Action']=candidate['Action'].fillna('EXCLUDE')
            nonempty=candidate[['Start_mm','End_mm','Reason']].notna().any(axis=1)
            candidate=candidate.loc[nonempty].copy()
            incomplete=candidate[['Start_mm','End_mm','Reason']].isna().any(axis=1)
            if incomplete.any():
                st.error('Há uma linha incompleta. Preencha Início, Fim e Motivo antes de aplicar.')
            elif (pd.to_numeric(candidate['Start_mm'],errors='coerce').isna().any()
                  or pd.to_numeric(candidate['End_mm'],errors='coerce').isna().any()):
                st.error('Início e Fim precisam conter valores numéricos válidos.')
            elif ((candidate['Start_mm'].astype(float)<mn).any()
                  or (candidate['Start_mm'].astype(float)>mx).any()
                  or (candidate['End_mm'].astype(float)<mn).any()
                  or (candidate['End_mm'].astype(float)>mx).any()):
                st.error(f'Os intervalos precisam estar dentro da extensão local do TXT ({mn:.3f}–{mx:.3f} mm).')
            else:
                sec['intervals']=candidate.reset_index(drop=True)
                st.session_state.pop(editor_key,None)
                st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None)
                st.success('Intervalos QC aplicados. A curva CLEAN foi atualizada.')
                st.rerun()
        st.markdown('#### '+tr('image'))
        try:
            pr=process(sec)
            m1,m2,m3=st.columns(3); m1.metric('Medições',f'{len(pr):,}')
            m2.metric('CLEAN',f'{(~pr.QC_Action.eq("EXCLUDE")).sum():,}')
            m3.metric('Excluídas do CLEAN',f'{(pr.QC_Action=="EXCLUDE").sum():,}')
            space_label=st.selectbox(tr('space'),[tr('lab'),tr('rgb')],key=f'profile_space_{sid}')
            profile_space='CIELAB' if space_label==tr('lab') else 'RGB'
            linked_preview(sec,pr,space=profile_space)
        except Exception as e: st.error(str(e))
        st.caption(tr('manualrecommended'))
with tabs[2]:
    if not st.session_state.sections: st.info(tr('none'))
    elif st.button(tr('make'),type='primary'):
        ordered=sorted(st.session_state.sections.values(),key=lambda x:x['real_top']); gaps=[];over=[]
        for a,b in zip(ordered,ordered[1:]):
            delta=float(b['real_top'])-float(a['real_base'])
            if delta>1e-6:gaps.append({'Depois':a['id'],'Antes':b['id'],'Início':a['real_base'],'Fim':b['real_top'],'Gap_mm':delta})
            elif delta< -1e-6:over.append({'Seção A':a['id'],'Seção B':b['id'],'Sobreposição_mm':-delta})
        qc=pd.concat([process(s) for s in ordered],ignore_index=True).sort_values('Composite_Position_mm').reset_index(drop=True)
        clean=qc[~qc.QC_Action.eq('EXCLUDE')].copy().reset_index(drop=True)
        st.session_state.qc=qc;st.session_state.clean=clean;st.session_state.gaps=gaps;st.session_state.overlaps=over;st.session_state.pop('export_artifacts',None)
    if 'qc' in st.session_state:
        qc=st.session_state.qc; clean=st.session_state.clean
        a,b,c,d=st.columns(4);a.metric('Registros QC',f'{len(qc):,}');b.metric('Flag 1',f'{(qc.QC_Flag==1).sum():,}');c.metric('Excluídos',f'{(qc.QC_Action=="EXCLUDE").sum():,}');d.metric('CLEAN',f'{len(clean):,}')
        if st.session_state.gaps:st.warning(tr('physicalgap'));st.dataframe(pd.DataFrame(st.session_state.gaps),use_container_width=True,hide_index=True)
        if st.session_state.overlaps:st.error(tr('overlap'));st.dataframe(pd.DataFrame(st.session_state.overlaps),use_container_width=True,hide_index=True)
        comp_space_label=st.selectbox(tr('space'),[tr('lab'),tr('rgb')],key='composite_profile_space')
        comp_space='CIELAB' if comp_space_label==tr('lab') else 'RGB'
        comp_title='Composite CLEAN · '+('L*, a*, b*' if comp_space=='CIELAB' else 'Red, Green, Blue')
        st.plotly_chart(clean_profile(qc,'Composite_Position_mm',comp_title,space=comp_space),use_container_width=True)
        st.caption('Gaps entre seções são preservados. Nenhuma interpolação ou detecção automática é aplicada; o QC é realizado manualmente.')
with tabs[3]:
    if 'qc' not in st.session_state: st.info('Gere o Composite antes de exportar.')
    else:
        qc=st.session_state.qc; clean=st.session_state.clean; blocked=bool(st.session_state.overlaps)
        if blocked: st.error(tr('overlap'))
        proj=safe(st.session_state.project or 'Project'); core=safe(st.session_state.core or 'Core'); base=f'{proj}_{core}'
        st.markdown('### Preparação dos arquivos')
        st.caption('A exportação gera somente arquivos TXT. Clique abaixo uma vez para prepará-los; depois, os botões de download reutilizam os arquivos prontos.')

        def txtb(df):
            return df.to_csv(index=False,sep='\t',encoding='utf-8-sig',lineterminator='\n').encode('utf-8-sig')

        def build_export_artifacts():
            report_lines=['LAM+ LineScan QC · Processing report',f'Project ID: {proj}',f'Core ID: {core}','','Sections:']
            for sec in st.session_state.sections.values():
                report_lines.append(f"- {sec['id']}: Real Top={sec['real_top']} mm; Real Base={sec['real_base']} mm; Local Origin={sec['local_origin']} mm; Crop Top={sec['crop_top']} mm; Crop Base={sec['crop_base']} mm; TXT={sec['txt_name']}; Image source={sec['image_name'] or 'None'}")
            report_lines += ['', 'Physical gaps:']
            report_lines += [f"- {g['Depois']} -> {g['Antes']}: {g['Gap_mm']} mm" for g in st.session_state.gaps] or ['- None']
            report_lines += ['', 'Overlaps:']
            report_lines += [f"- {o['Seção A']} / {o['Seção B']}: {o['Sobreposição_mm']} mm" for o in st.session_state.overlaps] or ['- None']
            report_lines += ['', 'QC: Flag 0 = acceptable; Flag 1 = manually flagged.', 'Action EXCLUDE is removed from CLEAN; Action MARK remains in CLEAN.', 'CLEAN contains all records except intervals explicitly set to EXCLUDE.', 'No interpolation or automatic crack detection is applied.']
            report_txt=('\n'.join(report_lines)+'\n').encode('utf-8-sig')
            qc_txt=txtb(qc); clean_txt=txtb(clean)
            buff=io.BytesIO()
            # O pacote contém somente arquivos TXT; sem planilhas ou imagens pesadas.
            with zipfile.ZipFile(buff,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=1) as z:
                z.writestr(f'{base}_composite_QC.txt',qc_txt)
                z.writestr(f'{base}_composite_CLEAN.txt',clean_txt)
                z.writestr(f'{base}_processing_report.txt',report_txt)
                for sec in st.session_state.sections.values():
                    d=process(sec)
                    z.writestr(f"sections/{safe(sec['id'])}_QC.txt",txtb(d))
            return {'base':base,'qc_txt':qc_txt,'clean_txt':clean_txt,'report_txt':report_txt,'zip':buff.getvalue()}

        if not blocked:
            if st.button('Preparar arquivos para exportação',type='primary'):
                with st.spinner('Preparando arquivos TXT e pacote ZIP...'):
                    st.session_state.export_artifacts=build_export_artifacts()
                st.success('Arquivos preparados. Os downloads abaixo não precisam recalcular os resultados.')
        artifacts=st.session_state.get('export_artifacts')
        if artifacts and artifacts.get('base') != base:
            st.session_state.pop('export_artifacts',None); artifacts=None
        if artifacts:
            c1,c2=st.columns(2)
            with c1:
                st.download_button('Composite QC · TXT',artifacts['qc_txt'],f'{base}_composite_QC.txt','text/plain; charset=utf-8',disabled=blocked)
            with c2:
                st.download_button('Composite CLEAN · TXT',artifacts['clean_txt'],f'{base}_composite_CLEAN.txt','text/plain; charset=utf-8',disabled=blocked)
            st.download_button('Relatório de processamento · TXT',artifacts['report_txt'],f'{base}_processing_report.txt','text/plain; charset=utf-8')
            st.download_button('Baixar ZIP de resultados',artifacts['zip'],f'{base}_LineScan_QC_package.zip','application/zip',disabled=blocked)
        else:
            st.info('Clique em “Preparar arquivos para exportação” para gerar os arquivos uma única vez.')
