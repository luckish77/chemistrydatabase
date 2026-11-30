import streamlit as st
import streamlit.components.v1 as components
import html

st.set_page_config(
    page_title="Chemistry Database | Chemistry Virtual Lab",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Visual theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --navy:#211B3A;
    --blue:#493B83;
    --cyan:#43D6B5;
    --ice:#F5F2FF;
    --ink:#28233F;
}

html, body, [class*="css"] {
    font-family:'DM Sans',sans-serif;
}

.stApp {
    background:linear-gradient(145deg,#F8F6FF 0%,#F0EDFA 55%,#f5fbff 100%);
    color:var(--ink);
}

.block-container {
    max-width:1180px;
    padding-top:1.2rem;
    padding-bottom:3rem;
}

header[data-testid="stHeader"] {
    background:rgba(248,246,255,.88);
}

#MainMenu, footer {
    visibility:hidden;
}

.hero {
    background:linear-gradient(115deg,#211B3A 0%,#493B83 58%,#7257E8 100%);
    color:white;
    padding:28px 30px;
    border-radius:24px;
    position:relative;
    overflow:hidden;
    box-shadow:0 16px 38px rgba(16,43,70,.15);
}

.hero:after {
    content:"";
    position:absolute;
    width:230px;
    height:230px;
    border:1px solid rgba(255,255,255,.18);
    border-radius:50%;
    right:-60px;
    top:-95px;
    box-shadow:0 0 0 24px rgba(255,255,255,.04),
               0 0 0 50px rgba(255,255,255,.035);
    pointer-events:none;
}

.eyebrow {
    color:#B8FFE9;
    text-transform:uppercase;
    letter-spacing:2px;
    font-size:11px;
    font-weight:700;
}

.hero h1 {
    font-family:Manrope,sans-serif;
    font-size:clamp(28px,4vw,42px);
    line-height:1.1;
    margin:8px 0 10px;
    color:white;
}

.hero p {
    color:#E9E3FF;
    margin:0;
    max-width:650px;
    font-size:15px;
}

.section-label {
    color:#7257E8;
    text-transform:uppercase;
    font-size:11px;
    letter-spacing:1.8px;
    font-weight:800;
    margin:8px 0 10px;
}

.molecule-card {
    border:1px solid #E5DFF4;
    border-radius:18px;
    padding:16px;
    background:rgba(255,255,255,.88);
    box-shadow:0 7px 20px rgba(23,72,99,.05);
    min-height:110px;
}

.molecule-card.active {
    border:1.5px solid #43D6B5;
    box-shadow:0 8px 24px rgba(24,184,200,.13);
    background:#F2FFF9;
}

.molecule-card h3 {
    font-family:Manrope,sans-serif;
    margin:5px 0 3px;
    font-size:18px;
    color:#282044;
}

.molecule-card p {
    margin:0;
    color:#77718E;
    font-size:12px;
}

.pill {
    display:inline-block;
    background:#E4FFF5;
    color:#168C73;
    border-radius:20px;
    padding:4px 9px;
    font-size:11px;
    font-weight:700;
}

.panel {
    background:#FFFEFF;
    border:1px solid #E7E1F3;
    border-radius:20px;
    padding:18px;
    box-shadow:0 8px 24px rgba(16,67,95,.055);
}

.panel-title {
    color:#282044;
    font-family:Manrope,sans-serif;
    font-weight:800;
    font-size:18px;
    margin-bottom:4px;
}

.muted {
    color:#77718E;
    font-size:13px;
}

.metric {
    background:#F3F0FC;
    border:1px solid #E5DFF4;
    border-radius:14px;
    padding:12px 14px;
    min-height:76px;
    overflow-wrap:anywhere;
}

.metric-label {
    color:#77718E;
    font-size:11px;
    font-weight:700;
    text-transform:uppercase;
    letter-spacing:.7px;
}

.metric-value {
    color:#282044;
    font-family:Manrope,sans-serif;
    font-size:20px;
    font-weight:800;
    margin-top:4px;
    overflow-wrap:anywhere;
}

.smiles-box {
    background:#F2FFF9;
    border:1px solid #C9F4E7;
    border-radius:14px;
    padding:13px 15px;
    margin-top:12px;
}

.smiles-value {
    color:#168C73;
    font-family:monospace;
    font-size:17px;
    font-weight:700;
    overflow-wrap:anywhere;
    word-break:break-word;
    margin-top:7px;
}

.info-title {
    font-family:Manrope,sans-serif;
    font-size:14px;
    color:#168C73;
    font-weight:800;
    margin:12px 0 4px;
}

div.stButton > button {
    border-radius:12px;
    border:1px solid #D9D1EE;
    min-height:44px;
    font-weight:700;
}

div.stButton > button[kind="primary"] {
    background:linear-gradient(90deg,#7257E8,#43D6B5);
    color:white;
    border:0;
}

/* Modern pill navigation tabs */
div[data-testid="stRadio"] > div {
    gap:10px !important;
    flex-wrap:wrap;
}

div[data-testid="stRadio"] label {
    background:#FFFFFF !important;
    border:1px solid #DDD5F0 !important;
    border-radius:999px !important;
    padding:8px 18px !important;
    transition:all .2s ease;
}

div[data-testid="stRadio"] label:hover {
    border-color:#7257E8 !important;
    background:#F3F0FC !important;
}

div[data-testid="stRadio"] label:has(input:checked) {
    background:linear-gradient(100deg,#7257E8,#493B83) !important;
    border-color:#7257E8 !important;
    box-shadow:0 4px 12px rgba(114,87,232,.22);
}

div[data-testid="stRadio"] label:has(input:checked) p {
    color:white !important;
}

div[data-testid="stRadio"] label p {
    font-weight:700 !important;
    margin:0 !important;
}

div[data-testid="stRadio"] label div[data-testid="stMarkdownContainer"] p {
    color:#493B83;
}

.viewer-note {
    background:#E7FFF5;
    color:#326B5C;
    border-radius:10px;
    padding:9px 12px;
    font-size:12px;
    margin-top:8px;
}

.stAlert {
    border-radius:12px;
}

/* Premium redesign additions */
.block-container {max-width:1320px; padding-top:1rem !important;}
.stApp {background:linear-gradient(135deg,#F7F8FC 0%,#F1F0FA 48%,#EDF8F7 100%);}
.hero {padding:36px 38px; border:1px solid rgba(255,255,255,.12); box-shadow:0 22px 50px rgba(33,27,58,.18);}
.hero h1 {letter-spacing:-1.2px;}
.molecule-card {min-height:145px; padding:20px; transition:transform .2s ease,box-shadow .2s ease,border .2s ease;}
.molecule-card:hover {transform:translateY(-4px);box-shadow:0 14px 32px rgba(72,58,130,.12);}
.panel {box-shadow:0 12px 30px rgba(36,28,72,.06); border-color:#E4E0EF;}
.metric {background:linear-gradient(135deg,#F7F5FF,#EEF8F7);}
/* Navigation row */
div[data-testid="stRadio"] > div {background:rgba(255,255,255,.7);border:1px solid #E5DFF4;border-radius:999px;padding:5px;width:max-content;}
div[data-testid="stRadio"] label {padding:8px 20px !important;border:1px solid transparent !important;}
.stButton > button {transition:all .18s ease;}
.stButton > button:hover {transform:translateY(-2px);box-shadow:0 8px 18px rgba(72,58,130,.12);}
.viewer-note {border:1px solid #C9F4E7;}
@media (max-width:700px) {
    .block-container {
        padding-left:.8rem;
        padding-right:.8rem;
    }

    .hero {
        padding:22px 20px;
        border-radius:18px;
    }

    .panel {
        padding:13px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------- Molecule database ----------
MOLECULES = {
    "Methane": {
        "cid": 297, "formula": "CH₄", "mass": "16.04 g/mol",
        "smiles": "C", "group": "Alkane (saturated hydrocarbon)",
        "geometry": "Tetrahedral", "state": "Gas", "color": "#43D6B5",
        "summary": "The simplest alkane, consisting of one carbon atom bonded to four hydrogen atoms.",
        "properties": ["Nonpolar molecule with tetrahedral geometry.", "Combustible gas.", "The C–H bonds are arranged symmetrically."],
        "uses": ["Fuel in natural gas.", "Feedstock for hydrogen and chemical production.", "Used in energy and industrial applications."],
        "geometry_note": "Methane has tetrahedral geometry with bond angles of approximately 109.5°."
    },
    "Ethanol": {
        "cid": 702, "formula": "C₂H₆O", "mass": "46.07 g/mol",
        "smiles": "CCO", "group": "Alcohol (hydroxyl group, –OH)",
        "geometry": "Tetrahedral carbon centers", "state": "Liquid", "color": "#F07867",
        "summary": "A two-carbon alcohol with a hydroxyl group and a range of solvent and fuel uses.",
        "properties": ["Polar due to its hydroxyl group.", "Volatile and flammable liquid.", "Can form hydrogen bonds."],
        "uses": ["Laboratory and industrial solvent.", "Fuel and fuel additive.", "Used in chemical and pharmaceutical manufacturing."],
        "geometry_note": "The carbon atoms have approximately tetrahedral geometry; the hydroxyl group enables hydrogen bonding."
    },
    "Caffeine": {
        "cid": 2519, "formula": "C₈H₁₀N₄O₂", "mass": "194.19 g/mol",
        "smiles": "Cn1c(=O)c2c(ncn2C)n(C)c1=O", "group": "Heterocyclic organic compound (nitrogen-containing rings)",
        "geometry": "Mostly planar fused ring system", "state": "Solid", "color": "#E66B59",
        "summary": "A naturally occurring alkaloid found in coffee, tea and several other plants.",
        "properties": ["Contains two carbonyl groups and nitrogen atoms.", "Its fused ring system is largely planar.", "Commonly studied as an organic compound."],
        "uses": ["Studied in organic and biochemistry.", "Naturally present in coffee and tea.", "Used in food and beverage formulations."],
        "geometry_note": "Caffeine has a fused heterocyclic ring system that is largely planar."
    }
}
# ---------- Session state ----------
if "selected_molecule" not in st.session_state:
    st.session_state.selected_molecule = "Methane"


if "page" not in st.session_state:
    st.session_state.page = "Virtual Lab"


# ---------- Header and navigation ----------
st.markdown(
    """
    <div style="
        font-family:Manrope,sans-serif;
        font-weight:800;
        font-size:24px;
        color:#282044;
        padding:8px 0 4px;">
        🧪 Chemistry Database
    </div>
    <div style="font-size:11px;color:#77718E;letter-spacing:1.5px;text-transform:uppercase;margin:0 0 12px 2px;">Explore molecules · Learn chemistry</div>
    """,
    unsafe_allow_html=True
)

selected_page = st.radio(
    "Main navigation",
    ["Virtual Lab", "About"],
    horizontal=True,
    label_visibility="collapsed",
    key="main_navigation",
)

st.markdown(
    '<div style="height:8px"></div>',
    unsafe_allow_html=True
)


# ---------- About page ----------
if selected_page == "About":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">ABOUT THE PROJECT</div>
        <h1>About Chemistry Database</h1>
        <p>
            An interactive Chemistry Virtual Lab designed to make
            molecular structures and chemical concepts easier to explore.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="panel">
        <div class="panel-title">Project overview</div>
        <p style="font-size:14px;line-height:1.7;color:#77718E">
            Chemistry Database is a mobile-friendly educational website for
            exploring Methane, Ethanol and Caffeine. It combines
            interactive 3D molecular models with information about
            molecular formula, molar mass, SMILES notation, geometry,
            bonding, physical state, chemical properties and applications.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    about_left, about_right = st.columns(2, gap="large")

    with about_left:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">Developer</div>
            <div style="
                font-family:Manrope,sans-serif;
                font-size:25px;
                font-weight:800;
                color:#7257E8;
                margin:12px 0 5px;">
                LUCKISH
            </div>
            <div class="muted">
                College assignment · Chemistry Virtual Lab
            </div>
            <p style="color:#5C5576;line-height:1.7;margin-top:14px">
                Created as a learning project to present chemistry
                concepts through a clear, responsive and interactive interface.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with about_right:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">Technology used</div>
            <p style="color:#5C5576;line-height:1.9;margin-top:12px">
                <b>Python & Streamlit</b> — web app and interface<br>
                <b>3Dmol.js</b> — interactive 3D molecule viewer<br>
                <b>PubChem</b> — molecular structure source<br>
                <b>SMILES</b> — text-based molecular notation
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "For educational use. Molecular structures are visual "
        "representations; follow appropriate laboratory safety guidance."
    )

    st.markdown("---")
    st.caption("Chemistry Database · Developed by LUCKISH")
    st.stop()


# ---------- Virtual Lab hero ----------
st.markdown("""
<div class="hero">
    <div class="eyebrow">CHEMISTRY • INTERACTIVE LEARNING • BUILT BY CHEMISTRY STUDENT</div>
    <h1>Chemistry Database</h1>
    <p>
        A pocket-sized virtual lab to explore molecular shape,
        bonding and real-world chemistry. Select a molecule,
        then rotate and zoom its 3D structure.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------- Molecule selection ----------
st.markdown(
    '<div class="section-label">01 / Molecule collection</div>',
    unsafe_allow_html=True
)

names = list(MOLECULES.keys())
cols = st.columns(3)

symbols = {
    "Methane": "◌",
    "Ethanol": "◉",
    "Caffeine": "⬡"
}

for col, molecule_name in zip(cols, names):

    info = MOLECULES[molecule_name]

    with col:

        active = (
            st.session_state.selected_molecule == molecule_name
        )

        st.markdown(
            f'<div class="molecule-card {"active" if active else ""}">'
            f'<span class="pill">{info["formula"]}</span>'
            f'<h3>{symbols[molecule_name]} &nbsp; {molecule_name}</h3>'
            f'<p>{info["group"]}</p>'
            f'</div>',
            unsafe_allow_html=True
        )

        if st.button(
            "Explore " + molecule_name,
            key="select_" + molecule_name,
            type="primary" if active else "secondary",
            use_container_width=True
        ):
            st.session_state.selected_molecule = molecule_name
            st.rerun()


# ---------- Selected molecule ----------
name = st.session_state.selected_molecule
mol = MOLECULES[name]

st.markdown(
    '<div class="section-label">02 / Molecular workspace</div>',
    unsafe_allow_html=True
)

info_col, viewer_col = st.columns([0.88, 1.12], gap="large")


# ---------- Molecular information panel ----------
with info_col:

    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-title">{name}</div>
            <div class="muted">{mol["summary"]}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # Formula and molar mass
    m1, m2 = st.columns(2)

    with m1:
        st.markdown(
            f"""
            <div class="metric">
                <div class="metric-label">Formula</div>
                <div class="metric-value">{mol["formula"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with m2:
        st.markdown(
            f"""
            <div class="metric">
                <div class="metric-label">Molar mass</div>
                <div class="metric-value" style="font-size:17px">
                    {mol["mass"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    # Geometry and physical state
    m3, m4 = st.columns(2)

    with m3:
        st.markdown(
            f"""
            <div class="metric">
                <div class="metric-label">Geometry</div>
                <div class="metric-value" style="font-size:15px">
                    {mol["geometry"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with m4:
        st.markdown(
            f"""
            <div class="metric">
                <div class="metric-label">At room temperature</div>
                <div class="metric-value">{mol["state"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------- NEW: SMILES notation ----------
    smiles_safe = html.escape(mol["smiles"])

    st.markdown(
        f"""
        <div class="smiles-box">
            <div class="metric-label">
                SMILES NOTATION
            </div>
            <div class="smiles-value">{smiles_safe}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        "SMILES (Simplified Molecular Input Line Entry System) "
        "represents molecular structures as text."
    )

    # Copyable SMILES string
    with st.expander("View and copy SMILES"):

        st.write(f"**{name} — SMILES notation**")

        st.code(mol["smiles"], language=None)

        st.caption(
            "Select the code above to copy the molecular notation."
        )

    # Bonding and functional group
    st.markdown(
        '<div class="info-title">Bonding & functional group</div>',
        unsafe_allow_html=True
    )

    st.write(mol["group"])

    # Chemical properties
    st.markdown(
        '<div class="info-title">Key chemical properties</div>',
        unsafe_allow_html=True
    )

    for item in mol["properties"]:
        st.markdown(f"- {item}")

    # Applications
    st.markdown(
        '<div class="info-title">Applications & uses</div>',
        unsafe_allow_html=True
    )

    for item in mol["uses"]:
        st.markdown(f"- {item}")

    # Geometry explanation
    with st.expander("Geometry note"):
        st.write(mol["geometry_note"])


# ---------- 3D molecular viewer ----------
with viewer_col:

    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-title">3D molecular viewer</div>
            <div class="muted">
                {name} · PubChem 3D structure ·
                Drag to rotate, pinch or scroll to zoom
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    viewer_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <script src="https://3Dmol.org/build/3Dmol-min.js"></script>

        <style>
            * {{
                box-sizing:border-box;
            }}

            html, body {{
                margin:0;
                padding:0;
                width:100%;
                height:100%;
                overflow:hidden;
                background:transparent;
                font-family:Arial,sans-serif;
            }}

            #wrap {{
                position:relative;
                width:100%;
                height:420px;
                max-height:65vh;
                min-height:300px;
                background:radial-gradient(
                    circle at 50% 42%,
                    #ffffff 0%,
                    #F4F0FF 62%,
                    #E8E2FA 100%
                );
                border:1px solid #E5DFF4;
                border-radius:18px;
                overflow:hidden;
            }}

            #viewer {{
                position:absolute;
                inset:0;
                width:100%;
                height:100%;
                touch-action:pan-y;
            }}

            #status {{
                position:absolute;
                left:12px;
                right:12px;
                bottom:10px;
                text-align:center;
                font-size:12px;
                color:#6D6688;
                background:rgba(255,255,255,.82);
                border-radius:8px;
                padding:6px 8px;
                pointer-events:none;
            }}

            #retry {{
                display:none;
                position:absolute;
                top:45%;
                left:50%;
                transform:translate(-50%,-50%);
                border:0;
                border-radius:9px;
                padding:10px 14px;
                background:#7257E8;
                color:white;
                font-weight:bold;
            }}

            @media(max-width:600px) {{
                #wrap {{
                    height:360px;
                    min-height:300px;
                }}
            }}
        </style>
    </head>

    <body>
        <div id="wrap">
            <div id="viewer"></div>
            <div id="status">
                Loading 3D structure from PubChem…
            </div>
            <button id="retry" onclick="loadModel()">
                Retry loading
            </button>
        </div>

        <script>
            const cid = {mol["cid"]};
            let viewer;

            function fail(msg) {{
                document.getElementById('status').textContent = msg;
                document.getElementById('retry').style.display = 'block';
            }}

            async function loadModel() {{

                document.getElementById('retry').style.display = 'none';

                document.getElementById('status').textContent =
                    'Loading 3D structure from PubChem…';

                try {{

                    if (!window.$3Dmol) {{
                        throw new Error(
                            '3D viewer library did not load. Check your internet connection.'
                        );
                    }}

                    const url =
                        `https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/${{cid}}/SDF?record_type=3d`;

                    const response = await fetch(url);

                    if (!response.ok) {{
                        throw new Error(
                            'PubChem structure is unavailable right now (HTTP '
                            + response.status + ').'
                        );
                    }}

                    const sdf = await response.text();

                    if (
                        !sdf ||
                        sdf.length < 30 ||
                        sdf.includes('PUGREST.NotFound')
                    ) {{
                        throw new Error(
                            'No 3D structure was returned by PubChem.'
                        );
                    }}

                    document.getElementById('viewer').innerHTML = '';

                    viewer = $3Dmol.createViewer(
                        'viewer',
                        {{
                            backgroundColor:'#F8F6FF',
                            antialias:true
                        }}
                    );

                    viewer.addModel(sdf, 'sdf');

                    viewer.setStyle(
                        {{}},
                        {{
                            stick:{{radius:0.13}},
                            sphere:{{scale:0.24}}
                        }}
                    );

                    viewer.zoomTo();
                    viewer.zoom(0.88);
                    viewer.render();
                    viewer.resize();

                    document.getElementById('status').textContent =
                        'Drag to rotate • Pinch or scroll to zoom';

                    window.addEventListener('resize', () => {{
                        if (viewer) {{
                            viewer.resize();
                            viewer.render();
                        }}
                    }});

                }} catch(e) {{
                    fail(e.message || 'Unable to load the molecular model.');
                }}
            }}

            loadModel();
        </script>
    </body>
    </html>
    """

    components.html(
        viewer_html,
        height=440,
        scrolling=False
    )

    st.markdown(
        """
        <div class="viewer-note">
            Tip: on touchscreens, drag with one finger to rotate
            and pinch to zoom. The model is loaded live from PubChem.
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------- Footer ----------
st.markdown("---")

st.markdown("""
<div style="
    display:flex;
    flex-wrap:wrap;
    justify-content:space-between;
    gap:8px;
    color:#77718E;
    font-size:12px;">
    <span>MOLECULE STUDIO · COLLEGE VIRTUAL LAB</span>
    <span>Structure source: PubChem · Viewer: 3Dmol.js</span>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Educational reference only. Molecular models are visual "
    "representations and do not show electron density. "
    "SMILES notation is a textual representation of molecular structure."
)
