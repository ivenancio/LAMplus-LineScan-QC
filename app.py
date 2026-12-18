from __future__ import annotations
import io, csv, zipfile, re, base64, json, random, os, shutil
from datetime import datetime, timezone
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
"pt":{"title":"LAM+ LineScan QC","tag":"Controle de qualidade e composição de dados Avaatech Line Scan","project":"Identificação do projeto / testemunho","upload":"1 · Cadastro de seções","qc":"2 · Seções e QC","composite":"3 · Composite","export":"4 · Exportação","add":"Adicionar seção","sid":"Identificação da seção","txt":"Arquivo de cores Avaatech (TXT)","img":"Imagem Line Scan correspondente (opcional)","confirm":"Confirmar e adicionar seção","next":"Adicionar outra seção","loaded":"Seções cadastradas","active":"Seção ativa","geom":"Geometria física na sequência","rt":"Real Top (mm)","rb":"Real Base (mm)","origin":"Origem local do TXT (mm)","originhelp":"Primeira coordenada local do arquivo TXT. É usada para alinhar a coordenada local com o Real Top.","crop":"Recorte para análise","ct":"Crop Top (mm)","cb":"Crop Base (mm)","image":"Prévia da imagem e marcações QC","manual":"Intervalos QC manuais","start":"Início (mm)","end":"Fim (mm)","reason":"Motivo","action":"Ação","mark":"Apenas marcar","exclude":"Excluir da curva CLEAN","addint":"Adicionar intervalo","remove":"Remover seção","profile":"Perfil de cor da seção","make":"Gerar Composite","physicalgap":"Gaps físicos preservados","overlap":"Sobreposição detectada: exportação bloqueada","qcinfo":"Flag 0 = fora de intervalo QC · Flag 1 = intervalo sinalizado. MARK permanece no CLEAN; EXCLUDE é removido.","download":"Baixar pacote completo","language":"Idioma","none":"Nenhuma seção cadastrada.","saved":"Seção adicionada com sucesso.","select":"Selecione primeiro o TXT e associe a imagem correspondente antes de confirmar.","manualrecommended":"Recomendado: revise a imagem e cadastre os intervalos manualmente.","space":"Espaço de cor do perfil","lab":"CIELAB (L*, a*, b*)","rgb":"RGB (Red, Green, Blue)",
"project_id":"ID do projeto","core_id":"ID do testemunho","open_project":"Criar / abrir projeto","close_project":"Fechar projeto","prepare_project_copy":"Preparar cópia completa do projeto","download_project_copy":"Baixar cópia do projeto (.zip)","project_copy_help":"A cópia inclui os arquivos originais e o último estado salvo. Alterações ainda não finalizadas não entram no pacote.","finalize_before_close":"Finalize todas as seções antes de fechar o projeto.","project_open":"Projeto aberto","project_not_open":"Crie ou abra um projeto antes de adicionar seções.","project_required":"Preencha o ID do projeto e do testemunho.","project_created":"Projeto criado e pronto para uso.","project_loaded":"Projeto carregado. Estado salvo recuperado.","project_path":"Pasta do projeto","last_saved":"Último salvamento","finalize_section":"Finalizar seção e salvar","section_finalized":"Seção finalizada e salva com sucesso.","section_pending":"Esta seção tem alterações ainda não salvas. Finalize-a para registrar o estado atual.","all_sections_finalized":"Todas as seções precisam estar finalizadas antes de gerar o Composite.","save_error":"Não foi possível salvar o projeto. Os dados permanecem na sessão; verifique as permissões e o espaço em disco.","section":"Seção","txt_file":"Arquivo TXT","image_file":"Imagem","measurements":"Medições","not_associated":"Não associada","remove_selected":"Remover seção selecionada","geom_help":"Real Top/Base definem a posição física na sequência. Crop Top/Base definem apenas o trecho usado na análise. Local Origin é a menor coordenada local encontrada no TXT.","offset":"Deslocamento do Composite atual","apply_geom":"Aplicar alterações de geometria e Crop","geom_saved":"Geometria e Crop atualizados.","manual_help":"Preencha ou edite todas as linhas e clique em Aplicar intervalos QC. A curva CLEAN só será atualizada depois da confirmação.","apply_qc":"✓ Aplicar intervalos QC","incomplete":"Há uma linha incompleta. Preencha Início, Fim e Motivo antes de aplicar.","numeric":"Início e Fim precisam conter valores numéricos válidos.","bounds":"Os intervalos precisam estar dentro da extensão local do TXT","qc_saved":"Intervalos QC aplicados. A curva CLEAN foi atualizada.","metrics":"Medições","clean":"CLEAN","excluded":"Excluídas do CLEAN","qc_records":"Registros QC","excluded_short":"Excluídos","composite_title":"Composite CLEAN","gap_note":"Gaps entre seções são preservados. Nenhuma interpolação ou detecção automática é aplicada; o QC é realizado manualmente.","generate_first":"Gere o Composite antes de exportar.","export_title":"Preparação dos arquivos","export_help":"A exportação gera somente arquivos TXT. Clique abaixo uma vez para prepará-los; depois, os botões de download reutilizam os arquivos prontos.","prepare":"Preparar arquivos para exportação","preparing":"Preparando arquivos TXT e pacote ZIP...","prepared":"Arquivos preparados. Os downloads abaixo não precisam recalcular os resultados.","download_qc":"Composite QC · TXT","download_clean":"Composite CLEAN · TXT","download_report":"Relatório de processamento · TXT","download_zip":"Baixar ZIP de resultados","prepare_hint":"Clique em Preparar arquivos para exportação para gerar os arquivos uma única vez.","duplicate":"ID de seção já existe. Escolha outro ID ou remova a seção anterior.","help":"Ajuda e materiais de apoio","manual_pt":"Manual do usuário · Português (PDF)","manual_en":"User manual · English (PDF)","video_pt":"Tutorial em vídeo · Português (MP4)","video_en":"Video tutorial · English (MP4)","intro":"Materiais de consulta rápida e tutoriais do LAM+ LineScan QC.","project_guide":"Guia de projetos e salvamento automático (MD)","mark_legend":"Flag 1 · apenas marcado","hover_hint":"Passe o cursor sobre o perfil CLEAN para localizar a posição correspondente na imagem.","hover_label":"Passe o mouse no gráfico","position_label":"Posição[mm]","plot_local":"Profundidade local (mm)","plot_composite":"Profundidade composta (mm)","profile_lab":"Perfil CLEAN · L*, a*, b*","profile_rgb":"Perfil CLEAN · Red, Green, Blue","reason_crack":"Trinca","reason_void":"Vazio","reason_disturbance":"Perturbação","reason_low":"Baixa qualidade","reason_other":"Outro"},
"en":{"title":"LAM+ LineScan QC","tag":"Avaatech Line Scan data quality control and compositing","project":"Project / core identifier","upload":"1 · Add sections","qc":"2 · Sections & QC","composite":"3 · Composite","export":"4 · Export","add":"Add section","sid":"Section identifier","txt":"Avaatech color file (TXT)","img":"Corresponding Line Scan image (optional)","confirm":"Confirm and add section","next":"Add another section","loaded":"Registered sections","active":"Active section","geom":"Physical geometry in the sequence","rt":"Real Top (mm)","rb":"Real Base (mm)","origin":"TXT local origin (mm)","originhelp":"First local coordinate in the TXT file. Aligns local coordinates with Real Top.","crop":"Analysis crop","ct":"Crop Top (mm)","cb":"Crop Base (mm)","image":"Image preview and QC overlays","manual":"Manual QC intervals","start":"Start (mm)","end":"End (mm)","reason":"Reason","action":"Action","mark":"Mark only","exclude":"Exclude from CLEAN curve","addint":"Add interval","remove":"Remove section","profile":"Section color profile","make":"Build Composite","physicalgap":"Physical gaps preserved","overlap":"Overlap detected: export blocked","qcinfo":"Flag 0 = outside QC intervals · Flag 1 = flagged interval. MARK remains in CLEAN; EXCLUDE is removed.","download":"Download complete package","language":"Language","none":"No sections registered.","saved":"Section added successfully.","select":"Select the TXT and its corresponding image before confirming.","manualrecommended":"Recommended: inspect the image and register intervals manually.","space":"Profile color space","lab":"CIELAB (L*, a*, b*)","rgb":"RGB (Red, Green, Blue)",
"project_id":"Project ID","core_id":"Core ID","open_project":"Create / open project","close_project":"Close project","prepare_project_copy":"Prepare complete project copy","download_project_copy":"Download project copy (.zip)","project_copy_help":"The copy includes original files and the latest saved state. Pending edits that have not been finalized are not included.","finalize_before_close":"Finalize all sections before closing the project.","project_open":"Project open","project_not_open":"Create or open a project before adding sections.","project_required":"Enter both the project ID and core ID.","project_created":"Project created and ready.","project_loaded":"Project loaded. Saved state restored.","project_path":"Project folder","last_saved":"Last saved","finalize_section":"Finalize section and save","section_finalized":"Section finalized and saved successfully.","section_pending":"This section has unsaved changes. Finalize it to save the current state.","all_sections_finalized":"All sections must be finalized before building the Composite.","save_error":"The project could not be saved. Data remain in the session; check permissions and available disk space.","section":"Section","txt_file":"TXT file","image_file":"Image","measurements":"Measurements","not_associated":"Not associated","remove_selected":"Remove selected section","geom_help":"Real Top/Base define the physical position in the sequence. Crop Top/Base define only the interval used for analysis. Local Origin is the minimum local coordinate found in the TXT file.","offset":"Current Composite offset","apply_geom":"Apply geometry and Crop changes","geom_saved":"Geometry and Crop updated.","manual_help":"Fill in or edit all rows, then click Apply QC intervals. The CLEAN curve is updated only after confirmation.","apply_qc":"✓ Apply QC intervals","incomplete":"An incomplete row was found. Fill in Start, End, and Reason before applying.","numeric":"Start and End must contain valid numeric values.","bounds":"Intervals must fall within the local TXT extent","qc_saved":"QC intervals applied. The CLEAN curve has been updated.","metrics":"Measurements","clean":"CLEAN","excluded":"Excluded from CLEAN","qc_records":"QC records","excluded_short":"Excluded","composite_title":"Composite CLEAN","gap_note":"Gaps between sections are preserved. No interpolation or automatic detection is applied; QC is performed manually.","generate_first":"Build the Composite before exporting.","export_title":"File preparation","export_help":"Only TXT files are exported. Click below once to prepare them; the download buttons will then reuse the prepared files.","prepare":"Prepare files for export","preparing":"Preparing TXT files and ZIP package...","prepared":"Files are ready. Downloads below will not recalculate the results.","download_qc":"Composite QC · TXT","download_clean":"Composite CLEAN · TXT","download_report":"Processing report · TXT","download_zip":"Download results ZIP","prepare_hint":"Click Prepare files for export to generate the files once.","duplicate":"This section ID already exists. Choose another ID or remove the existing section.","help":"Help & Resources","manual_pt":"User manual · Portuguese (PDF)","manual_en":"User manual · English (PDF)","video_pt":"Video tutorial · Portuguese (MP4)","video_en":"Video tutorial · English (MP4)","intro":"Quick reference materials and tutorials for LAM+ LineScan QC.","project_guide":"Projects and autosave guide (MD)","mark_legend":"Flag 1 · marked only","hover_hint":"Hover over the CLEAN profile to locate the corresponding position in the image.","hover_label":"Hover over the plot","position_label":"Position [mm]","plot_local":"Local depth (mm)","plot_composite":"Composite depth (mm)","profile_lab":"CLEAN profile · L*, a*, b*","profile_rgb":"CLEAN profile · Red, Green, Blue","reason_crack":"Crack","reason_void":"Void","reason_disturbance":"Disturbance","reason_low":"Low quality","reason_other":"Other"}}
def tr(k): return T[st.session_state.get('lang','pt')].get(k,k)

# Approved, discreet LAM+ messages (v1.2.0).
FUNNY = {
    'install': {
        'pt': [
            'Instalação concluída. Pode trazer os testemunhos!',
            'Sobreviveu à instalação. Já é um bom começo.',
            'Agora sim: seu laboratório está oficialmente mais colorido.',
            'Instalado com sucesso. Nenhum sedimento foi compactado nesse processo.',
            'Foi mais rápido que uma mudança climática abrupta!',
        ],
        'en': [
            'Installation complete. Bring on the sediment cores!',
            'You survived the installation. That’s a good start.',
            'Your lab just got a little more colorful.',
            'Successfully installed. No sediment was compacted in the process.',
            'Faster than an abrupt climate shift!',
        ],
    },
    'processing': {
        'pt': ['Calma, estamos sedimentando os resultados...', 'Organizando as cores para não deixar nenhum dado fora da escala.', 'Até os dados precisam de um tempo para se depositar.'],
        'en': ['Please be patient. Good science takes sedimentation.', 'Making sure no pixel gets left behind.', 'Even data need time to settle.'],
    },
    'export': {
        'pt': ['Preparando seus dados para deixar o testemunho e ganhar o mundo.', 'Separando o que fica, o que sai e o que conta a história.', 'Empacotando ciência, um arquivo de cada vez.', 'Quase pronto! Seus dados estão em boas camadas.', 'A última camada está quase no lugar.'],
        'en': ['Preparing your data to leave the core and face the world.', 'Separating what stays, what goes, and what tells the story.', 'Packing science, one file at a time.', 'Almost ready! Your data are in good layers.', 'The final layer is almost in place.'],
    },
    'done': {
        'pt': ['Dados organizados. Agora é publicar!', 'Tudo em seu devido lugar. Pelo menos até a próxima análise.', 'Mais um testemunho organizado, menos um problema no laboratório.', 'Pronto! Pode começar a procurar um padrão nos dados.', 'Seus arquivos estão livres para circular pelo mundo científico.'],
        'en': ['Data organized. Now go publish!', 'Everything in its place. At least until the next analysis.', 'One more core organized, one less lab problem.', 'Done! Time to look for patterns in the data.', 'Your files are now free to travel the scientific world.'],
    },
}
def fun(stage):
    lang = st.session_state.get('lang', 'pt')
    return random.choice(FUNNY[stage]['en' if lang == 'en' else 'pt'])
def safe(s): return re.sub(r'[^A-Za-z0-9_.-]+','_',str(s)).strip('_') or 'Section'

# Local project persistence (v1.3.0)
PROJECT_ROOT = Path.home() / "Documents" / "LAMplus_Projects"
APP_STATE_DIR = Path.home() / ".lamplus_linescan_qc"
LAST_PROJECT_FILE = APP_STATE_DIR / "last_project.json"
PROJECT_SCHEMA_VERSION = 1

def _atomic_write_bytes(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)

def _atomic_write_json(path, data, keep_backup=True):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.flush()
        os.fsync(f.fileno())
    if keep_backup and path.exists():
        shutil.copy2(path, path.with_suffix(path.suffix + ".bak"))
    os.replace(tmp, path)

def _project_folder(project, core):
    return PROJECT_ROOT / f"{safe(project)}_{safe(core)}"

def _section_record(sec):
    return {
        "id": sec["id"], "txt_name": sec["txt_name"],
        "image_name": sec.get("image_name"),
        "txt_relpath": sec["txt_relpath"],
        "image_relpath": sec.get("image_relpath"),
        "measurement_count": int(sec.get("measurement_count", len(sec["raw"]) if sec.get("raw") is not None else 0)),
        "real_top": float(sec["real_top"]), "real_base": float(sec["real_base"]),
        "local_origin": float(sec["local_origin"]),
        "crop_top": float(sec["crop_top"]), "crop_base": float(sec["crop_base"]),
        "intervals": sec["intervals"].fillna("").to_dict("records"),
        "finalized": bool(sec.get("finalized", False)),
    }

def _write_project_manifest():
    project_path = Path(st.session_state.active_project_path)
    manifest = {
        "schema_version": PROJECT_SCHEMA_VERSION,
        "project": st.session_state.active_project_name or st.session_state.project,
        "core": st.session_state.active_core_name or st.session_state.core,
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "composite_generated_at": st.session_state.get("composite_generated_at"),
        "sections": list(st.session_state.committed_sections.values()),
    }
    _atomic_write_json(project_path / "project.json", manifest)
    st.session_state.last_saved_at = manifest["updated_at"]
    st.session_state.pop("project_copy_zip", None)
    try:
        APP_STATE_DIR.mkdir(parents=True, exist_ok=True)
        _atomic_write_json(LAST_PROJECT_FILE, {"path": str(project_path)}, keep_backup=False)
    except OSError as pointer_error:
        st.session_state.project_notice = f"Project saved, but automatic startup recovery could not be updated: {pointer_error}"

def _store_section_assets(sec, project_path):
    section_dir = project_path / "sections" / safe(sec["id"])
    section_dir.mkdir(parents=True, exist_ok=True)
    txt_rel = (Path("sections") / safe(sec["id"]) / "original.txt").as_posix()
    txt_path = project_path / txt_rel
    if not txt_path.exists():
        _atomic_write_bytes(txt_path, sec["raw_bytes"])
    image_rel = None
    if sec.get("image_bytes") is not None:
        ext = Path(sec.get("image_name") or "image.tif").suffix.lower()
        if ext not in {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp"}:
            ext = ".img"
        image_rel = (Path("sections") / safe(sec["id"]) / f"linescan{ext}").as_posix()
        image_path = project_path / image_rel
        if not image_path.exists():
            _atomic_write_bytes(image_path, sec["image_bytes"])
    sec["txt_relpath"] = txt_rel
    sec["image_relpath"] = image_rel
    sec["image_path"] = str(project_path / image_rel) if image_rel else None
    sec["raw_path"] = str(txt_path)

def _load_project(project_path, update_widget_ids=False):
    project_path = Path(project_path)
    manifest_path = project_path / "project.json"
    used_backup = False
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        backup = manifest_path.with_suffix(manifest_path.suffix + ".bak")
        if not backup.exists():
            raise ValueError("Project manifest is unreadable and no valid backup was found.")
        manifest = json.loads(backup.read_text(encoding="utf-8"))
        used_backup = True
    if manifest.get("schema_version") != PROJECT_SCHEMA_VERSION:
        raise ValueError("Unsupported project schema version.")
    if used_backup:
        # Restore the last valid manifest before any subsequent save can rotate backups.
        _atomic_write_json(manifest_path, manifest, keep_backup=False)
    sections = {}
    committed = {}
    for record in manifest.get("sections", []):
        txt_path = project_path / record["txt_relpath"]
        if not txt_path.is_file():
            raise FileNotFoundError(f"Missing source TXT for section {record['id']}: {txt_path}")
        image_rel = record.get("image_relpath")
        image_path = project_path / image_rel if image_rel and (project_path / image_rel).is_file() else None
        intervals = pd.DataFrame(record.get("intervals", []),
                                 columns=["Start_mm", "End_mm", "Reason", "Action"])
        sec = {
            "id": record["id"], "txt_name": record["txt_name"],
            "image_name": record.get("image_name"), "header": [], "metadata": [],
            "raw": None, "raw_bytes": None, "raw_path": str(txt_path),
            "measurement_count": int(record.get("measurement_count", 0)),
            "image_bytes": None, "image_path": str(image_path) if image_path else None,
            "txt_relpath": record["txt_relpath"], "image_relpath": image_rel,
            "real_top": float(record["real_top"]), "real_base": float(record["real_base"]),
            "local_origin": float(record["local_origin"]),
            "crop_top": float(record["crop_top"]), "crop_base": float(record["crop_base"]),
            "intervals": intervals, "candidates": pd.DataFrame(),
            "finalized": bool(record.get("finalized", False)),
        }
        sections[sec["id"]] = sec
        committed[sec["id"]] = record
    st.session_state.sections = sections
    st.session_state.committed_sections = committed
    if update_widget_ids:
        st.session_state.project = manifest.get("project", project_path.name)
        st.session_state.core = manifest.get("core", "")
    st.session_state.active_project_path = str(project_path)
    st.session_state.active_project_name = manifest.get("project", project_path.name)
    st.session_state.active_core_name = manifest.get("core", "")
    st.session_state.last_saved_at = manifest.get("updated_at")
    st.session_state.composite_generated_at = manifest.get("composite_generated_at")
    for key in ("qc", "clean", "gaps", "overlaps", "export_artifacts", "project_copy_zip"):
        st.session_state.pop(key, None)
    try:
        APP_STATE_DIR.mkdir(parents=True, exist_ok=True)
        _atomic_write_json(LAST_PROJECT_FILE, {"path": str(project_path)}, keep_backup=False)
    except OSError as pointer_error:
        st.session_state.project_notice = f"Project loaded, but automatic startup recovery could not be updated: {pointer_error}"

def _create_or_open_project(project, core):
    project_path = _project_folder(project, core)
    project_path.mkdir(parents=True, exist_ok=True)
    manifest_path = project_path / "project.json"
    if manifest_path.exists():
        _load_project(project_path)
    else:
        st.session_state.sections = {}
        st.session_state.committed_sections = {}
        st.session_state.active_project_path = str(project_path)
        st.session_state.active_project_name = project
        st.session_state.active_core_name = core
        st.session_state.last_saved_at = None
        st.session_state.composite_generated_at = None
        _write_project_manifest()
    return project_path

def _save_imported_section(sec):
    project_path = Path(st.session_state.active_project_path)
    _store_section_assets(sec, project_path)
    sec["finalized"] = False
    st.session_state.committed_sections[sec["id"]] = _section_record(sec)
    sec["raw_bytes"] = None
    sec["image_bytes"] = None
    st.session_state.composite_generated_at = None
    _write_project_manifest()

def _finalize_section(sec):
    # Validate first, then commit transactionally. A failed disk write must not
    # make the in-memory UI claim that an unsaved section was finalized.
    process(sec)
    sid = sec["id"]
    previous_record = st.session_state.committed_sections.get(sid)
    previous_finalized = bool(sec.get("finalized", False))
    previous_composite = st.session_state.get("composite_generated_at")
    sec["finalized"] = True
    st.session_state.committed_sections[sid] = _section_record(sec)
    st.session_state.composite_generated_at = None
    try:
        _write_project_manifest()
    except Exception:
        sec["finalized"] = previous_finalized
        if previous_record is None:
            st.session_state.committed_sections.pop(sid, None)
        else:
            st.session_state.committed_sections[sid] = previous_record
        st.session_state.composite_generated_at = previous_composite
        raise

def parse_txt(file):
    raw=file.getvalue() if hasattr(file,'getvalue') else Path(file).read_bytes(); lines=raw.decode('utf-8-sig',errors='replace').splitlines()
    if len(lines)<3: raise ValueError('Invalid TXT: expected header, metadata, and data rows.' if st.session_state.get('lang')=='en' else 'TXT inválido: esperado cabeçalho, metadados e dados.')
    header=next(csv.reader([lines[0]],skipinitialspace=True)); meta=next(csv.reader([lines[1]],skipinitialspace=True))
    df=pd.read_csv(io.BytesIO(raw),skiprows=2,header=None,usecols=range(7),names=COLS,skipinitialspace=True,encoding='utf-8-sig')
    for c in COLS: df[c]=pd.to_numeric(df[c],errors='coerce')
    df=df.dropna(subset=['Position[mm]']).sort_values('Position[mm]').drop_duplicates('Position[mm]').reset_index(drop=True)
    if df.empty: raise ValueError('No valid measurements found.' if st.session_state.get('lang')=='en' else 'Nenhuma medição válida encontrada.')
    return header,meta,df,raw
def _ensure_section_data(sec):
    if sec.get('raw') is None:
        raw_path = sec.get('raw_path')
        if not raw_path:
            raise FileNotFoundError(f"Original TXT path is not available for section {sec['id']}.")
        raw_bytes = Path(raw_path).read_bytes()
        header, metadata, raw_df, _ = parse_txt(io.BytesIO(raw_bytes))
        sec['header'], sec['metadata'], sec['raw'] = header, metadata, raw_df
        sec['measurement_count'] = len(raw_df)
    return sec['raw']

def _release_section_data(sec):
    sec['raw'] = None
    sec['raw_bytes'] = None
    sec['image_bytes'] = None
    sec['header'] = []
    sec['metadata'] = []

def make_section(sid,txt,img):
    h,m,d,raw=parse_txt(txt); name=txt.name
    match=re.search(r'(?<!\d)(\d+)-(\d+)mm',name,re.I)
    rt=float(match.group(1)) if match else float(d['Position[mm]'].min()); rb=float(match.group(2)) if match else float(d['Position[mm]'].max())
    origin=float(d['Position[mm]'].min()); span=rb-rt
    return {'id':sid,'txt_name':name,'image_name':img.name if img else None,'header':h,'metadata':m,'raw':d,'raw_bytes':raw,'raw_path':None,'measurement_count':len(d),'image_bytes':img.getvalue() if img else None,'real_top':rt,'real_base':rb,'local_origin':origin,'crop_top':origin,'crop_base':min(float(d['Position[mm]'].max()),origin+span),'intervals':pd.DataFrame(columns=['Start_mm','End_mm','Reason','Action']),'candidates':pd.DataFrame()}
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
    if lo>=hi: raise ValueError((f"{sec['id']}: Crop Top must be lower than Crop Base." if st.session_state.get('lang')=='en' else f"{sec['id']}: Crop Top precisa ser menor que Crop Base."))
    if sec['real_top']>=sec['real_base']: raise ValueError((f"{sec['id']}: Real Top must be lower than Real Base." if st.session_state.get('lang')=='en' else f"{sec['id']}: Real Top precisa ser menor que Real Base."))
    raw=_ensure_section_data(sec)
    if lo<raw['Position[mm]'].min()-1e-6 or hi>raw['Position[mm]'].max()+1e-6: raise ValueError('Crop is outside the TXT data range.' if st.session_state.get('lang')=='en' else 'Recorte fora dos dados TXT.')
    if lo<origin-1e-6 or hi>origin+(sec['real_base']-sec['real_top'])+1e-6: raise ValueError('Crop exceeds the physical section extent.' if st.session_state.get('lang')=='en' else 'Recorte excede a extensão física da seção.')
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
        title_text=tr('plot_local') if xcol == 'Position[mm]' else tr('plot_composite'),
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
    title=title or (('Perfil L*, a*, b*' if st.session_state.get('lang')=='pt' else 'Profile L*, a*, b*') if space=='CIELAB' else ('Perfil Red, Green, Blue' if st.session_state.get('lang')=='pt' else 'Profile Red, Green, Blue'))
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
    title=title or (tr('profile_lab') if space=='CIELAB' else tr('profile_rgb'))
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
                                 name=tr('mark_legend'),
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
    image_block=f'<div style="position:relative;width:100%;margin-top:8px"><img src="{data_uri}" style="display:block;width:100%;height:auto"/><div id="depth-marker" style="position:absolute;top:0;bottom:0;left:0%;width:2px;background:#00e676;box-shadow:0 0 3px #111;pointer-events:none"></div><div id="depth-label" style="position:absolute;top:4px;left:4px;background:rgba(0,0,0,.72);color:white;padding:3px 7px;border-radius:4px;font:12px sans-serif;pointer-events:none">{tr("hover_label")}</div></div>'
    html=f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0;font-family:Arial,sans-serif}} .hint{{font-size:12px;color:#666;margin:3px 0 6px}}</style></head><body>{plot_html}<div class="hint">{tr('hover_hint')}</div>{image_block}<script>
    const gd=document.getElementById({json.dumps(div_id)});
    const marker=document.getElementById('depth-marker'); const label=document.getElementById('depth-label');
    const xMin={x0}, xMax={x1};
    if(gd){{gd.on('plotly_hover',function(ev){{if(!ev.points||!ev.points.length)return;const x=Number(ev.points[0].x);const pct=Math.max(0,Math.min(100,((x-xMin)/(xMax-xMin||1))*100));marker.style.left=pct+'%';label.style.left=Math.min(82,Math.max(0,pct))+'%';label.textContent={json.dumps('Position [mm]: ' if st.session_state.get('lang')=='en' else 'Posição [mm]: ')}+x.toFixed(3);}});gd.on('plotly_unhover',function(){{label.textContent={json.dumps(tr('hover_label'))};}});}}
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

def _build_project_copy():
    project_path = Path(st.session_state.active_project_path)
    buff = io.BytesIO()
    with zipfile.ZipFile(buff, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=1) as archive:
        for file_path in project_path.rglob("*"):
            if not file_path.is_file() or file_path.name.endswith(".tmp"):
                continue
            archive.write(file_path, arcname=file_path.relative_to(project_path.parent))
    return buff.getvalue()

# session state
for k,v in {'sections':{},'committed_sections':{},'project':'','core':'','lang':'pt',
            'draft_id':'','draft_txt_sig':'','active_project_path':None,'active_project_name':None,'active_core_name':None,
            'last_saved_at':None,'composite_generated_at':None,'project_notice':None}.items():
    if k not in st.session_state: st.session_state[k]=v

# Recover the last opened project on startup. Image files are loaded lazily only
# when their section is viewed, keeping startup memory and I/O low.
if not st.session_state.active_project_path and LAST_PROJECT_FILE.exists():
    try:
        _last = json.loads(LAST_PROJECT_FILE.read_text(encoding='utf-8'))
        _last_path = Path(_last.get('path', ''))
        if _last_path.exists() and (_last_path / 'project.json').exists():
            _load_project(_last_path, update_widget_ids=True)
            st.session_state.project_notice = tr('project_loaded')
    except Exception as _restore_error:
        st.session_state.project_notice = f"Project recovery warning: {_restore_error}"
with st.sidebar:
    st.selectbox(tr('language'),list(LANGS),index=0 if st.session_state.lang=='pt' else 1,key='lang_choice',on_change=lambda:st.session_state.update(lang=LANGS[st.session_state.lang_choice]))
    st.subheader(tr('project'))
    _project_is_open = bool(st.session_state.active_project_path)
    st.text_input(tr('project_id'),key='project',disabled=_project_is_open,placeholder=('e.g. DGL1905' if st.session_state.lang=='en' else 'Ex.: DGL1905'))
    st.text_input(tr('core_id'),key='core',disabled=_project_is_open,placeholder=('e.g. T1' if st.session_state.lang=='en' else 'Ex.: T1'))
    if not _project_is_open:
        if st.button(tr('open_project'),type='primary',use_container_width=True):
            if not st.session_state.project.strip() or not st.session_state.core.strip():
                st.error(tr('project_required'))
            else:
                try:
                    _existing = _project_folder(st.session_state.project, st.session_state.core).exists()
                    _create_or_open_project(st.session_state.project.strip(), st.session_state.core.strip())
                    st.session_state.project_notice = tr('project_loaded') if _existing else tr('project_created')
                    st.rerun()
                except Exception as _project_error:
                    st.error(f"{tr('save_error')} ({_project_error})")
    else:
        st.caption(f"{tr('project_open')}: {st.session_state.active_project_name} / {st.session_state.active_core_name}")
        st.caption(f"{tr('project_path')}: {st.session_state.active_project_path}")
        if st.session_state.last_saved_at:
            st.caption(f"{tr('last_saved')}: {st.session_state.last_saved_at}")
        st.caption(tr('project_copy_help'))
        if st.button(tr('prepare_project_copy'),use_container_width=True):
            try:
                st.session_state.project_copy_zip = _build_project_copy()
            except Exception as _copy_error:
                st.error(f"{tr('save_error')} ({_copy_error})")
        if st.session_state.get('project_copy_zip'):
            _copy_name = f"{safe(st.session_state.active_project_name)}_{safe(st.session_state.active_core_name)}_project.zip"
            st.download_button(tr('download_project_copy'),st.session_state.project_copy_zip,_copy_name,'application/zip',use_container_width=True)
        if st.button(tr('close_project'),use_container_width=True):
            if any(not section.get('finalized', False) for section in st.session_state.sections.values()):
                st.error(tr('finalize_before_close'))
            else:
                LAST_PROJECT_FILE.unlink(missing_ok=True)
                st.session_state.active_project_path = None
                st.session_state.active_project_name = None
                st.session_state.active_core_name = None
                st.session_state.sections = {}
                st.session_state.committed_sections = {}
                for _key in ('qc','clean','gaps','overlaps','export_artifacts','project_copy_zip'):
                    st.session_state.pop(_key,None)
                st.rerun()
    if st.session_state.project_notice:
        st.info(st.session_state.project_notice)
        st.session_state.project_notice = None
    st.caption(tr('qcinfo'))
    st.divider()
    st.markdown('### '+tr('help'))
    st.caption(tr('intro'))
    _res=Path(__file__).parent/'resources'
    st.download_button(tr('manual_pt'),(_res/'Manual_LAMplus_LineScan_QC_PT.pdf').read_bytes(),'LAMplus_LineScan_QC_Manual_PT.pdf','application/pdf',use_container_width=True)
    st.download_button(tr('manual_en'),(_res/'Manual_LAMplus_LineScan_QC_EN.pdf').read_bytes(),'LAMplus_LineScan_QC_Manual_EN.pdf','application/pdf',use_container_width=True)
    st.download_button(tr('video_pt'),(_res/'LAMplus_Tutorial_PT.mp4').read_bytes(),'LAMplus_LineScan_QC_Tutorial_PT.mp4','video/mp4',use_container_width=True)
    st.download_button(tr('video_en'),(_res/'LAMplus_Tutorial_EN.mp4').read_bytes(),'LAMplus_LineScan_QC_Tutorial_EN.mp4','video/mp4',use_container_width=True)
    st.download_button(tr('project_guide'),(Path(__file__).parent/'PROJECTS_AND_AUTOSAVE.md').read_bytes(),'LAMplus_Projects_and_Autosave.md','text/markdown',use_container_width=True)
st.title(tr('title')); st.caption(tr('tag'))
tabs=st.tabs([tr('upload'),tr('qc'),tr('composite'),tr('export')])
with tabs[0]:
    st.subheader(tr('add'))
    with st.form('section_add_form',clear_on_submit=True):
        sid=st.text_input(tr('sid'),placeholder=('e.g. T1_S1A' if st.session_state.lang=='en' else 'Ex.: T1_S1A'))
        txt=st.file_uploader(tr('txt'),type=['txt','csv'])
        img=st.file_uploader(tr('img'),type=['png','jpg','jpeg','webp','tif','tiff'])
        submit=st.form_submit_button(tr('confirm'),type='primary')
    if submit:
        if not txt: st.error(tr('select'))
        elif not st.session_state.active_project_path: st.error(tr('project_not_open'))
        else:
            suggested=sid.strip()
            if not suggested:
                m=re.search(r'(T\d+_S\d+[A-Z]?)',txt.name,re.I); suggested=m.group(1).upper() if m else Path(txt.name).stem
            if suggested in st.session_state.sections: st.error(tr('duplicate'))
            else:
                try:
                    _new_section = make_section(suggested,txt,img)
                    st.session_state.sections[suggested] = _new_section
                    _save_imported_section(_new_section)
                    st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None)
                    st.success(tr('saved')+(f' {suggested} · {len(_new_section["raw"]):,} measurements.' if st.session_state.lang=='en' else f' {suggested} · {len(_new_section["raw"]):,} medições.'))
                except Exception as e:
                    st.session_state.sections.pop(suggested, None)
                    st.session_state.committed_sections.pop(suggested, None)
                    if st.session_state.active_project_path:
                        shutil.rmtree(Path(st.session_state.active_project_path) / 'sections' / safe(suggested), ignore_errors=True)
                    st.error(f"{tr('save_error')} ({e})")
    if st.session_state.sections:
        st.markdown('#### '+tr('loaded'))
        st.dataframe(pd.DataFrame([{tr('section'):s['id'],tr('txt_file'):s['txt_name'],tr('image_file'):s['image_name'] or tr('not_associated'),tr('measurements'):s.get('measurement_count', len(s['raw']) if s.get('raw') is not None else 0)} for s in st.session_state.sections.values()]),use_container_width=True,hide_index=True)
        remove=st.selectbox(tr('remove'),list(st.session_state.sections),key='remove_section')
        if st.button(tr('remove_selected')):
            _removed_section = st.session_state.sections.pop(remove)
            _removed_record = st.session_state.committed_sections.pop(remove, None)
            _removed_composite = st.session_state.get('composite_generated_at')
            st.session_state.composite_generated_at = None
            try:
                _write_project_manifest()
                shutil.rmtree(Path(st.session_state.active_project_path) / 'sections' / safe(remove), ignore_errors=True)
                st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None)
                st.rerun()
            except Exception as e:
                st.session_state.sections[remove] = _removed_section
                if _removed_record is not None:
                    st.session_state.committed_sections[remove] = _removed_record
                st.session_state.composite_generated_at = _removed_composite
                st.error(f"{tr('save_error')} ({e})")
    else: st.info(tr('none'))
with tabs[1]:
    if not st.session_state.sections: st.info(tr('none'))
    else:
        sid=st.selectbox(tr('active'),list(st.session_state.sections),key='active_section')
        for _other_id, _other_sec in st.session_state.sections.items():
            if _other_id != sid:
                _release_section_data(_other_sec)
        sec=st.session_state.sections[sid]; raw=_ensure_section_data(sec); mn=float(raw['Position[mm]'].min()); mx=float(raw['Position[mm]'].max())
        st.markdown('#### '+tr('geom'))
        st.caption(tr('geom_help'))
        with st.form(f'edit_geometry_{sid}'):
            a,b,c=st.columns(3)
            rt=a.number_input(tr('rt'),value=float(sec['real_top']),step=1.0,key=f'rt_{sid}')
            rb=b.number_input(tr('rb'),value=float(sec['real_base']),step=1.0,key=f'rb_{sid}')
            origin=c.number_input(tr('origin'),value=float(sec['local_origin']),step=.025,format='%.3f',key=f'origin_{sid}',help=tr('originhelp'))
            st.caption(f"{tr('offset')} = {sec['real_top']-sec['local_origin']:.3f} mm")
            st.markdown('#### '+tr('crop'))
            a,b=st.columns(2)
            ct=a.number_input(tr('ct'),min_value=mn,max_value=mx,value=float(np.clip(sec['crop_top'],mn,mx)),step=1.0,key=f'ct_{sid}')
            cb=b.number_input(tr('cb'),min_value=mn,max_value=mx,value=float(np.clip(sec['crop_base'],mn,mx)),step=1.0,key=f'cb_{sid}')
            apply_geometry=st.form_submit_button(tr('apply_geom'),type='primary')
        if apply_geometry:
            sec['real_top']=float(rt); sec['real_base']=float(rb); sec['local_origin']=float(origin)
            sec['crop_top']=float(ct); sec['crop_base']=float(cb)
            sec['finalized'] = False
            st.session_state.composite_generated_at = None
            st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None)
            st.success(tr('geom_saved'))
        st.markdown('#### '+tr('manual'))
        st.caption(tr('manual_help'))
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
                    'Reason':st.column_config.SelectboxColumn(tr('reason'),options=REASONS,format_func=lambda x: {'CRACK':tr('reason_crack'),'VOID':tr('reason_void'),'DISTURBANCE':tr('reason_disturbance'),'LOW_QUALITY':tr('reason_low'),'OTHER':tr('reason_other')}.get(x,x)),
                    'Action':st.column_config.SelectboxColumn(tr('action'),options=['EXCLUDE','MARK'],format_func=lambda x: tr('exclude') if x=='EXCLUDE' else tr('mark'))
                })
            apply_qc=st.form_submit_button(tr('apply_qc'),type='primary')
        if apply_qc:
            candidate=edit[['Start_mm','End_mm','Reason','Action']].copy().reset_index(drop=True)
            candidate['Action']=candidate['Action'].fillna('EXCLUDE')
            nonempty=candidate[['Start_mm','End_mm','Reason']].notna().any(axis=1)
            candidate=candidate.loc[nonempty].copy()
            incomplete=candidate[['Start_mm','End_mm','Reason']].isna().any(axis=1)
            if incomplete.any():
                st.error(tr('incomplete'))
            elif (pd.to_numeric(candidate['Start_mm'],errors='coerce').isna().any()
                  or pd.to_numeric(candidate['End_mm'],errors='coerce').isna().any()):
                st.error(tr('numeric'))
            elif ((candidate['Start_mm'].astype(float)<mn).any()
                  or (candidate['Start_mm'].astype(float)>mx).any()
                  or (candidate['End_mm'].astype(float)<mn).any()
                  or (candidate['End_mm'].astype(float)>mx).any()):
                st.error(f"{tr('bounds')} ({mn:.3f}–{mx:.3f} mm).")
            else:
                sec['intervals']=candidate.reset_index(drop=True)
                sec['finalized'] = False
                st.session_state.composite_generated_at = None
                st.session_state.pop(editor_key,None)
                st.session_state.pop('qc',None); st.session_state.pop('export_artifacts',None)
                st.success(tr('qc_saved'))
                st.rerun()
        if sec.get('finalized'):
            st.success(tr('section_finalized'))
        else:
            st.warning(tr('section_pending'))
        st.markdown('#### '+tr('image'))
        try:
            if sec.get('image_path') and sec.get('image_bytes') is None:
                sec['image_bytes'] = Path(sec['image_path']).read_bytes()
            pr=process(sec)
            m1,m2,m3=st.columns(3); m1.metric(tr('metrics'),f'{len(pr):,}')
            m2.metric(tr('clean'),f'{(~pr.QC_Action.eq("EXCLUDE")).sum():,}')
            m3.metric(tr('excluded'),f'{(pr.QC_Action=="EXCLUDE").sum():,}')
            space_label=st.selectbox(tr('space'),[tr('lab'),tr('rgb')],key=f'profile_space_{sid}')
            profile_space='CIELAB' if space_label==tr('lab') else 'RGB'
            linked_preview(sec,pr,space=profile_space)
        except Exception as e: st.error(str(e))
        st.caption(tr('manualrecommended'))
        if st.button(tr('finalize_section'),type='primary',key=f'finalize_section_{sid}'):
            try:
                _finalize_section(sec)
                st.success(tr('section_finalized'))
                st.rerun()
            except Exception as e:
                st.error(f"{tr('save_error')} ({e})")
with tabs[2]:
    if not st.session_state.sections:
        st.info(tr('none'))
    else:
        if st.button(tr('make'),type='primary'):
            if any(not section.get('finalized', False) for section in st.session_state.sections.values()):
                st.error(tr('all_sections_finalized'))
            else:
                ordered=sorted(st.session_state.sections.values(),key=lambda x:x['real_top']); gaps=[];over=[]
                for a,b in zip(ordered,ordered[1:]):
                    delta=float(b['real_top'])-float(a['real_base'])
                    if delta>1e-6:gaps.append({'After' if st.session_state.lang=='en' else 'Depois':a['id'],'Before' if st.session_state.lang=='en' else 'Antes':b['id'],'Start' if st.session_state.lang=='en' else 'Início':a['real_base'],'End' if st.session_state.lang=='en' else 'Fim':b['real_top'],'Gap_mm':delta})
                    elif delta< -1e-6:over.append({'Section A' if st.session_state.lang=='en' else 'Seção A':a['id'],'Section B' if st.session_state.lang=='en' else 'Seção B':b['id'],'Overlap_mm' if st.session_state.lang=='en' else 'Sobreposição_mm':-delta})
                qc=pd.concat([process(s) for s in ordered],ignore_index=True).sort_values('Composite_Position_mm').reset_index(drop=True)
                for _section in ordered:
                    _release_section_data(_section)
                clean=qc[~qc.QC_Action.eq('EXCLUDE')].copy().reset_index(drop=True)
                st.session_state.qc=qc;st.session_state.clean=clean;st.session_state.gaps=gaps;st.session_state.overlaps=over;st.session_state.pop('export_artifacts',None)
                st.session_state.composite_generated_at = datetime.now(timezone.utc).isoformat()
                try:
                    _write_project_manifest()
                except Exception as e:
                    st.warning(f"{tr('save_error')} ({e})")
        if 'qc' in st.session_state:
            qc=st.session_state.qc; clean=st.session_state.clean
            a,b,c,d=st.columns(4);a.metric(tr('qc_records'),f'{len(qc):,}');b.metric('Flag 1',f'{(qc.QC_Flag==1).sum():,}');c.metric(tr('excluded_short'),f'{(qc.QC_Action=="EXCLUDE").sum():,}');d.metric(tr('clean'),f'{len(clean):,}')
            if st.session_state.gaps: st.warning(tr('physicalgap')); st.dataframe(pd.DataFrame(st.session_state.gaps),use_container_width=True,hide_index=True)
            if st.session_state.overlaps: st.error(tr('overlap')); st.dataframe(pd.DataFrame(st.session_state.overlaps),use_container_width=True,hide_index=True)
            comp_space_label=st.selectbox(tr('space'),[tr('lab'),tr('rgb')],key='composite_profile_space')
            comp_space='CIELAB' if comp_space_label==tr('lab') else 'RGB'
            comp_title=tr('composite_title')+' · '+('L*, a*, b*' if comp_space=='CIELAB' else 'Red, Green, Blue')
            st.plotly_chart(clean_profile(qc,'Composite_Position_mm',comp_title,space=comp_space),use_container_width=True)
            st.caption(tr('gap_note'))

with tabs[3]:
    if 'qc' not in st.session_state: st.info(tr('generate_first'))
    else:
        qc=st.session_state.qc; clean=st.session_state.clean; blocked=bool(st.session_state.overlaps)
        if blocked: st.error(tr('overlap'))
        proj=safe(st.session_state.active_project_name or st.session_state.project or 'Project'); core=safe(st.session_state.active_core_name or st.session_state.core or 'Core'); base=f'{proj}_{core}'
        st.markdown('### '+tr('export_title'))
        st.caption(tr('export_help'))
        st.caption(fun('export'))

        def txtb(df):
            return df.to_csv(index=False,sep='\t',encoding='utf-8-sig',lineterminator='\n').encode('utf-8-sig')

        def build_export_artifacts():
            report_lines=[('LAM+ LineScan QC · Processing report' if st.session_state.lang=='en' else 'LAM+ LineScan QC · Relatório de processamento'),f'Project ID: {proj}',f'Core ID: {core}','','Sections:' if st.session_state.lang=='en' else 'Seções:']
            for sec in st.session_state.sections.values():
                report_lines.append((f"- {sec['id']}: Real Top={sec['real_top']} mm; Real Base={sec['real_base']} mm; Local Origin={sec['local_origin']} mm; Crop Top={sec['crop_top']} mm; Crop Base={sec['crop_base']} mm; TXT={sec['txt_name']}; Image source={sec['image_name'] or 'None'}" if st.session_state.lang=='en' else f"- {sec['id']}: Real Top={sec['real_top']} mm; Real Base={sec['real_base']} mm; Origem local={sec['local_origin']} mm; Crop Top={sec['crop_top']} mm; Crop Base={sec['crop_base']} mm; TXT={sec['txt_name']}; Imagem={sec['image_name'] or 'Não associada'}"))
            report_lines += ['', 'Physical gaps:' if st.session_state.lang=='en' else 'Gaps físicos:']
            report_lines += [(f"- {g['Depois' if st.session_state.lang=='pt' else 'After']} -> {g['Antes' if st.session_state.lang=='pt' else 'Before']}: {g['Gap_mm']} mm" if st.session_state.lang=='pt' else f"- {g['Depois' if st.session_state.lang=='pt' else 'After']} -> {g['Antes' if st.session_state.lang=='pt' else 'Before']}: {g['Gap_mm']} mm") for g in st.session_state.gaps] or ['- None']
            report_lines += ['', 'Overlaps:' if st.session_state.lang=='en' else 'Sobreposições:']
            report_lines += [f"- {o['Seção A' if st.session_state.lang=='pt' else 'Section A']} / {o['Seção B' if st.session_state.lang=='pt' else 'Section B']}: {o['Sobreposição_mm' if st.session_state.lang=='pt' else 'Overlap_mm']} mm" for o in st.session_state.overlaps] or ['- None']
            report_lines += ['', ('QC: Flag 0 = acceptable; Flag 1 = manually flagged.' if st.session_state.lang=='en' else 'QC: Flag 0 = aceitável; Flag 1 = marcado manualmente.'), ('Action EXCLUDE is removed from CLEAN; Action MARK remains in CLEAN.' if st.session_state.lang=='en' else 'Ação EXCLUDE é removida do CLEAN; ação MARK permanece no CLEAN.'), ('CLEAN contains all records except intervals explicitly set to EXCLUDE.' if st.session_state.lang=='en' else 'CLEAN contém todos os registros, exceto intervalos definidos como EXCLUDE.'), ('No interpolation or automatic crack detection is applied.' if st.session_state.lang=='en' else 'Não há interpolação nem detecção automática de cracks.')]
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
            for sec in st.session_state.sections.values():
                _release_section_data(sec)
            return {'base':base,'qc_txt':qc_txt,'clean_txt':clean_txt,'report_txt':report_txt,'zip':buff.getvalue()}

        if not blocked:
            if st.button(tr('prepare'),type='primary'):
                with st.spinner(tr('preparing') + '  ·  ' + fun('processing')):
                    st.session_state.export_artifacts=build_export_artifacts()
                st.success(tr('prepared'))
                st.caption(fun('done'))
        artifacts=st.session_state.get('export_artifacts')
        if artifacts and artifacts.get('base') != base:
            st.session_state.pop('export_artifacts',None); artifacts=None
        if artifacts:
            c1,c2=st.columns(2)
            with c1:
                st.download_button(tr('download_qc'),artifacts['qc_txt'],f'{base}_composite_QC.txt','text/plain; charset=utf-8',disabled=blocked)
            with c2:
                st.download_button(tr('download_clean'),artifacts['clean_txt'],f'{base}_composite_CLEAN.txt','text/plain; charset=utf-8',disabled=blocked)
            st.download_button(tr('download_report'),artifacts['report_txt'],f'{base}_processing_report.txt','text/plain; charset=utf-8')
            st.download_button(tr('download_zip'),artifacts['zip'],f'{base}_LineScan_QC_package.zip','application/zip',disabled=blocked)
        else:
            st.info(tr('prepare_hint'))
