from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AI Industrial Sorting System",
    page_icon="🏭",
    layout="wide",
)

st.markdown("""
<style>
.stApp { background:#0b1220; color:#e5e7eb; }
[data-testid="stHeader"] { background:rgba(11,18,32,.92); }
h1,h2,h3,p,label { color:#e5e7eb; }
</style>
""", unsafe_allow_html=True)

st.title("🏭 AI INDUSTRIAL INSPECTION & SMART SORTING SYSTEM")
st.caption("3D Automated Quality Inspection • Robotic Pick-and-Place • Live Production Analytics")

with st.sidebar:
    st.header("System Overview")
    st.success("Normal product → ACCEPT")
    st.error("Defective product → REJECT")
    st.markdown("---")
    st.markdown("**Simulation modules**")
    st.write("• Conveyor and product generation")
    st.write("• Blue-light inspection station")
    st.write("• Robotic pick-and-place sorting")
    st.write("• Live production dashboard")
    st.markdown("---")
    st.info("Use the controls inside the factory window to start, pause, reset and adjust the simulation.")

FACTORY_HTML = '\n<!DOCTYPE html>\n<html>\n<head>\n<meta charset="UTF-8">\n\n<style>\nbody {\n    margin:0;\n    overflow:hidden;\n    background:#08111f;\n    font-family:Arial,sans-serif;\n}\n#settings {\n    position:absolute;\n    top:83px;\n    left:12px;\n    z-index:10;\n    background:#101e32ed;\n    border:1px solid #3b506b;\n    border-radius:9px;\n    padding:10px 13px;\n    color:white;\n    width:220px;\n    font-size:11px;\n}\n\n.setting-row {\n    margin-bottom:10px;\n}\n\n.setting-row:last-child {\n    margin-bottom:0;\n}\n\n.setting-row label {\n    display:flex;\n    justify-content:space-between;\n    margin-bottom:5px;\n    color:#dbeafe;\n}\n\n.setting-row input {\n    width:100%;\n    accent-color:#38bdf8;\n}\n#factory {\n    width:100%;\n    height:720px;\n    position:relative;\n}\n#scene {\n    width:100%;\n    height:100%;\n}\n#dashboard {\n    position:absolute;\n    top:12px;\n    left:12px;\n    display:flex;\n    gap:7px;\n    z-index:5;\n    flex-wrap:wrap;\n}\n.stat {\n    background:#101e32ed;\n    border:1px solid #3b506b;\n    border-radius:8px;\n    padding:9px 12px;\n    min-width:85px;\n    color:white;\n}\n.stat small {\n    display:block;\n    color:#9fb1c9;\n    font-size:10px;\n}\n.stat strong {\n    font-size:20px;\n}\n#controls {\n    position:absolute;\n    top:83px;\n    right:12px;\n    display:flex;\n    gap:5px;\n    flex-wrap:wrap;\n    justify-content:flex-end;\n    max-width:60%;\n    z-index:8;\n}\nbutton {\n    padding:9px 11px;\n    border-radius:7px;\n    border:1px solid #536b89;\n    background:#172b45;\n    color:white;\n    font-weight:bold;\n    font-size:11px;\n    cursor:pointer;\n}\nbutton:hover {\n    background:#285078;\n}\nbutton:disabled {\n    opacity:.4;\n    cursor:default;\n}\n#message {\n    position:absolute;\n    bottom:13px;\n    left:50%;\n    transform:translateX(-50%);\n    background:#101e32ed;\n    border:1px solid #3b506b;\n    border-radius:8px;\n    padding:10px 14px;\n    color:white;\n    font-size:11px;\n    z-index:5;\n    white-space:nowrap;\n}\n#status {\n    position:absolute;\n    bottom:13px;\n    left:12px;\n    color:#b8c9df;\n    background:#101e32ed;\n    padding:9px;\n    border-radius:8px;\n    font-size:10px;\n    z-index:5;\n}\n#debug {\n    position:absolute;\n    bottom:13px;\n    right:12px;\n    color:#38bdf8;\n    background:#101e32ed;\n    padding:9px;\n    border-radius:8px;\n    font-size:10px;\n    z-index:5;\n}\n</style>\n</head>\n\n<body>\n\n<div id="factory">\n\n<div id="dashboard">\n    <div class="stat">\n        <small>PRODUCED</small>\n        <strong id="total">0</strong>\n    </div>\n    <div class="stat">\n        <small>ACCEPTED</small>\n        <strong id="accepted" style="color:#4ade80">0</strong>\n    </div>\n    <div class="stat">\n        <small>REJECTED</small>\n        <strong id="rejected" style="color:#fb7185">0</strong>\n    </div>\n    <div class="stat">\n        <small>DEFECT RATE</small>\n        <strong id="rate">0%</strong>\n    </div>\n    <div class="stat">\n        <small>INSPECTION</small>\n        <strong id="scannerStatus" style="font-size:13px">STANDBY</strong>\n    </div>\n</div>\n<div id="settings">\n\n    <div class="setting-row">\n        <label>\n            Conveyor Speed\n            <span id="speedValue">2</span>\n        </label>\n        <input id="speedControl"\n               type="range" min="1" max="5" value="2">\n    </div>\n\n    <div class="setting-row">\n        <label>\n            Defect Rate\n            <span id="defectValue">30%</span>\n        </label>\n        <input id="defectControl"\n               type="range" min="0" max="100" value="30">\n    </div>\n\n    <div class="setting-row">\n        <label>\n            Production Interval\n            <span id="intervalValue">2 sec</span>\n        </label>\n        <input id="intervalControl"\n               type="range" min="1" max="4"\n               step="0.5" value="2">\n    </div>\n\n    <div class="setting-row">\n        <label>\n            Robotic Arm Speed\n            <span id="armValue">3</span>\n        </label>\n        <input id="armControl"\n               type="range" min="1" max="5" value="3">\n    </div>\n\n</div>\n<div id="controls">\n    <button id="start">▶ START</button>\n    <button id="pause">Ⅱ PAUSE</button>\n    <button id="reset">↻ RESET</button>\n    <button id="iso">ISOMETRIC</button>\n    <button id="front">FRONT</button>\n    <button id="side">SIDE</button>\n    <button id="zoomIn">＋</button>\n    <button id="zoomOut">－</button>\n</div>\n\n<div id="message">Factory ready for production.</div>\n\n<div id="debug">\n    ROBOT: IDLE | ACTIVE PRODUCTS: 0\n</div>\n<div id="status">3D FACTORY | AUTOMATED INSPECTION | ROBOTIC SORTING</div>\n\n<div id="scene"></div>\n\n</div>\n\n<section id="liveAnalytics">\n  <h2>📊 Live Production Dashboard</h2>\n  <div class="analyticsCards">\n    <div class="analyticsCard"><small>PRODUCED</small><b id="aTotal">0</b></div>\n    <div class="analyticsCard"><small>ACCEPTED</small><b id="aAccepted">0</b></div>\n    <div class="analyticsCard"><small>REJECTED</small><b id="aRejected">0</b></div>\n    <div class="analyticsCard"><small>DEFECT RATE</small><b id="aRate">0%</b></div>\n    <div class="analyticsCard"><small>ACCEPTANCE RATE</small><b id="aAcceptRate">0%</b></div>\n  </div>\n  <div class="analyticsGrid">\n    <div class="analyticsPanel"><h3>Product-wise Production</h3><div id="typeBars">Waiting for production…</div></div>\n    <div class="analyticsPanel"><h3>Accepted vs Rejected</h3><div id="resultBars">Waiting for inspection…</div></div>\n  </div>\n  <div class="analyticsPanel"><h3>Recent Inspection History</h3>\n    <div class="tableWrap"><table><thead><tr><th>Time</th><th>Product</th><th>Defect</th><th>Result</th></tr></thead><tbody id="historyRows"><tr><td colspan="4">No inspections completed yet.</td></tr></tbody></table></div>\n  </div>\n  <p class="analyticsFoot">Dashboard values update directly from the running 3D simulation.</p>\n</section>\n<style>\n#liveAnalytics{box-sizing:border-box;width:100%;padding:22px 18px;background:#08111f;color:#e5e7eb;font-family:Arial,sans-serif}\n#liveAnalytics h2{font-size:23px;margin:0 0 16px;color:#f8fafc}\n.analyticsCards{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-bottom:14px}\n.analyticsCard,.analyticsPanel{background:#122238;border:1px solid #30445f;border-radius:11px;padding:14px}\n.analyticsCard small{display:block;color:#9fb1c9;font-size:10px;letter-spacing:1px}\n.analyticsCard b{display:block;font-size:25px;margin-top:7px;color:#f8fafc}\n.analyticsGrid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px}\n.analyticsPanel h3{margin:0 0 13px;font-size:15px;color:#e2e8f0}\n.analyticsBarRow{display:grid;grid-template-columns:115px 1fr 36px;gap:8px;align-items:center;margin:10px 0;font-size:12px;color:#cbd5e1}\n.analyticsTrack{height:11px;background:#26384f;border-radius:10px;overflow:hidden}\n.analyticsFill{height:100%;border-radius:10px;background:#38bdf8}\n.analyticsFill.accept{background:#4ade80}.analyticsFill.reject{background:#fb7185}\n.tableWrap{overflow-x:auto}\n#liveAnalytics table{width:100%;border-collapse:collapse;font-size:12px}\n#liveAnalytics th,#liveAnalytics td{text-align:left;padding:9px 8px;border-bottom:1px solid #2a3b52;color:#dbeafe}\n#liveAnalytics th{color:#93a9c4;font-weight:600}\n.analyticsFoot{font-size:11px;color:#8fa4bd;margin:12px 2px 0}\n@media(max-width:700px){.analyticsCards{grid-template-columns:repeat(2,1fr)}.analyticsGrid{grid-template-columns:1fr}}\n</style>\n\n<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>\n\n<script>\n(() => {\n\nconst C = {\n    speed: 2,\n    defectRate: 30,\n    interval: 2,\n    armSpeed: 3\n}\nconst ARM_SPEED = () => C.armSpeed / 2;\nfunction connectControls() {\n\n    const controls = [\n        ["speedControl", "speedValue", "speed", ""],\n        ["defectControl", "defectValue", "defectRate", "%"],\n        ["intervalControl", "intervalValue", "interval", " sec"],\n        ["armControl", "armValue", "armSpeed", ""]\n    ];\n\n    controls.forEach(([inputId, valueId, key, suffix]) => {\n\n        const input = document.getElementById(inputId);\n        const output = document.getElementById(valueId);\n\n        input.addEventListener("input", () => {\n\n            C[key] = Number(input.value);\n            output.textContent = input.value + suffix;\n\n        });\n\n    });\n}\n\nconnectControls();\n\nconst host = document.getElementById("scene");\n\nif (!window.THREE) {\n    document.getElementById("message").textContent =\n        "Three.js failed to load. Check your internet connection.";\n    return;\n}\n\nconst scene = new THREE.Scene();\nscene.background = new THREE.Color(0x08111f);\nscene.fog = new THREE.Fog(0x08111f, 20, 42);\n\nconst camera = new THREE.PerspectiveCamera(\n    43, host.clientWidth/host.clientHeight, .1, 100\n);\n\nconst renderer = new THREE.WebGLRenderer({antialias:true});\n\nrenderer.setPixelRatio(Math.min(devicePixelRatio,2));\nrenderer.setSize(host.clientWidth,host.clientHeight);\nrenderer.shadowMap.enabled = true;\nrenderer.shadowMap.type = THREE.PCFSoftShadowMap;\nrenderer.outputColorSpace = THREE.SRGBColorSpace;\n\nhost.appendChild(renderer.domElement);\n\nscene.add(new THREE.HemisphereLight(0xbad7ff,0x263244,2));\n\nconst sun = new THREE.DirectionalLight(0xffffff,2.5);\nsun.position.set(5,12,8);\nsun.castShadow = true;\nscene.add(sun);\n\nconst blueLight = new THREE.PointLight(0x0ea5e9,35,20);\nblueLight.position.set(-2,4,0);\nscene.add(blueLight);\n\n// MATERIALS\n\nfunction mat(color,metalness=.2,roughness=.45) {\n    return new THREE.MeshStandardMaterial({\n        color,metalness,roughness\n    });\n}\n\nconst steel = mat(0x718096,.85,.3);\nconst darkSteel = mat(0x263449,.75,.4);\nconst beltMat = mat(0x151d29,.3,.8);\nconst yellow = mat(0xf5b942,.65,.3);\nconst red = mat(0xef4444);\nconst green = mat(0x22c55e);\n\n// OBJECT HELPERS\n\nfunction box(w,h,d,m,x,y,z,parent=scene) {\n    const o = new THREE.Mesh(\n        new THREE.BoxGeometry(w,h,d),m\n    );\n    o.position.set(x,y,z);\n    o.castShadow=true;\n    o.receiveShadow=true;\n    parent.add(o);\n    return o;\n}\n\nfunction cylinder(r1,r2,h,m,x,y,z,parent=scene) {\n    const o = new THREE.Mesh(\n        new THREE.CylinderGeometry(r1,r2,h,32),m\n    );\n    o.position.set(x,y,z);\n    o.castShadow=true;\n    o.receiveShadow=true;\n    parent.add(o);\n    return o;\n}\n\n// FLOOR\n\nconst floor = new THREE.Mesh(\n    new THREE.PlaneGeometry(36,26),\n    mat(0x172337)\n);\nfloor.rotation.x=-Math.PI/2;\nfloor.position.y=-.1;\nfloor.receiveShadow=true;\nscene.add(floor);\n\nconst grid = new THREE.GridHelper(\n    36,36,0x33465f,0x1d2b40\n);\ngrid.position.y=-.08;\nscene.add(grid);\n\n// CONVEYOR\n\nbox(13.5,.35,2.5,darkSteel,0,.75,0);\nbox(13.1,.12,1.95,beltMat,0,.98,0);\n\nbox(13.2,.22,.12,steel,0,1.14,-1.13);\nbox(13.2,.22,.12,steel,0,1.14,1.13);\n\nconst rollers=[];\nconst beltMarkers=[];\n\nfor(let i=0;i<18;i++) {\n    const r=cylinder(.16,.16,2.05,steel,\n        -6.35+i*.75,.77,0);\n    r.rotation.z=Math.PI/2;\n    rollers.push(r);\n}\n\n// Moving belt markings\nfor(let i=0;i<18;i++) {\n    beltMarkers.push(\n        box(.13,.018,1.8,mat(0x536174),\n            -6.2+i*.75,1.055,0)\n    );\n}\n\n// Conveyor supports\nfor(const x of [-5.8,-2.9,0,2.9,5.8]) {\n    for(const z of [-.9,.9]) {\n        box(.18,.72,.18,darkSteel,x,.34,z);\n    }\n}\n\n// SCANNER GANTRY\n\nfor(const z of [-.8,.8]) {\n    box(.22,3.05,.22,steel,-1.65,2.45,z);\n}\n\nbox(.3,.24,1.85,darkSteel,-1.65,3.98,0);\n\nconst scanner = box(\n    .7,.22,.7,mat(0x0284c7),-1.65,3.65,0\n);\n\nscanner.material.emissive=new THREE.Color(0x0369a1);\nscanner.material.emissiveIntensity=.8;\n\n// Vertical scanning light\nconst scanBar = new THREE.Mesh(\n    new THREE.BoxGeometry(2.05,.035,.075),\n    new THREE.MeshBasicMaterial({\n        color:0x38bdf8\n    })\n);\nscanBar.position.set(-1.65,1.3,0);\nscene.add(scanBar);\n\nconst scanGlow = new THREE.PointLight(0x38bdf8,0,5);\nscanGlow.position.set(-1.65,1.5,0);\nscene.add(scanGlow);\n\n// ROBOTIC PICK-AND-PLACE GANTRY\n\n// Overhead horizontal rail\nbox(8,.18,.22,steel,2.1,4.2,0);\nbox(.2,4,.2,darkSteel,-1.8,2.2,0);\nbox(.2,4,.2,darkSteel,5.8,2.2,0);\n\n// Moving trolley\nconst trolley=new THREE.Group();\ntrolley.position.set(2.2,4.0,0);\nscene.add(trolley);\n\nbox(.75,.32,.75,yellow,0,0,0,trolley);\n\nconst verticalRod=cylinder(\n    .09,.09,1.5,steel,0,-.8,0,trolley\n);\n\nconst gripperHead=box(\n    .42,.2,.42,darkSteel,0,-1.55,0,trolley\n);\n\nconst clawLeft=box(\n    .09,.55,.1,yellow,-.19,-1.9,0,trolley\n);\n\nconst clawRight=box(\n    .09,.55,.1,yellow,.19,-1.9,0,trolley\n);\n\n// BINS\n\nfunction makeBin(x,z,m,label) {\n\n    const mainColor = mat(\n        m.color.getHex(),\n        .75,\n        .28\n    );\n\n    const darkInterior = mat(0x101827,.4,.8);\n    const trim = mat(0x94a3b8,.85,.25);\n\n    // Heavy industrial bottom\n    box(2.15,.24,1.95,darkSteel,x,.12,z);\n\n    // Inner floor\n    box(1.82,.08,1.62,darkInterior,x,.28,z);\n\n    // Main walls\n    box(2.1,1.15,.15,mainColor,x,.85,z-.88);\n    box(2.1,1.15,.15,mainColor,x,.85,z+.88);\n\n    box(.15,1.15,1.9,mainColor,x-.98,.85,z);\n    box(.15,1.15,1.9,mainColor,x+.98,.85,z);\n\n    // Reinforced top edges\n    box(2.18,.14,.18,trim,x,.43,z-.9);\n    box(2.18,.14,.18,trim,x,.43,z+.9);\n\n    box(.18,.14,1.95,trim,x-.99,.43,z);\n    box(.18,.14,1.95,trim,x+.99,.43,z);\n\n    // Corner reinforcement pillars\n    for(const dx of [-.85,.85]) {\n        for(const dz of [-.75,.75]) {\n\n            box(\n                .15,1.1,.15,\n                trim,\n                x+dx,.83,z+dz\n            );\n        }\n    }\n\n    // Front identification panel\n    box(\n        1.25,.38,.07,\n        darkSteel,\n        x,.95,z+.98\n    );\n\n    // Bright identification strip\n    box(\n        1.65,.09,.06,\n        m,\n        x,.60,z+.98\n    );\n\n    // Decorative horizontal ribs\n    for(let i=0;i<3;i++) {\n\n        box(\n            1.65,.045,.035,\n            trim,\n            x,.68+i*.16,z+.97\n        );\n    }\n\n    // Industrial feet\n    for(const dx of [-.8,.8]) {\n        for(const dz of [-.7,.7]) {\n\n            box(\n                .22,.25,.22,\n                darkSteel,\n                x+dx,-.10,z+dz\n            );\n        }\n    }\n}\n\nmakeBin(5.4,-2.5,green,"ACCEPT");\nmakeBin(5.4,2.5,red,"REJECT");\n\n// PRODUCT CREATION\n\nconst names=["Gear","Bottle","Box","Metal Component","Cylinder"];\n\nconst products=[];\nconst history=[];\nconst typeStats = names.map(name => ({name, produced:0, accepted:0, rejected:0}));\nconst productionTimeline = [];\n\n\nfunction renderAnalytics(payload) {\n    const put = (id, value) => {\n        const el = document.getElementById(id);\n        if (el) el.textContent = value;\n    };\n    const totalDone = payload.accepted + payload.rejected;\n    put("aTotal", payload.total);\n    put("aAccepted", payload.accepted);\n    put("aRejected", payload.rejected);\n    put("aRate", (payload.total ? Math.round(payload.rejected / payload.total * 100) : 0) + "%");\n    put("aAcceptRate", (totalDone ? Math.round(payload.accepted / totalDone * 100) : 0) + "%");\n\n    const typeHost = document.getElementById("typeBars");\n    if (typeHost) {\n        const max = Math.max(1, ...payload.typeStats.map(x => x.produced));\n        typeHost.innerHTML = payload.typeStats.map(x => {\n            const pct = Math.round(x.produced / max * 100);\n            return `<div class="analyticsBarRow"><span>${x.name}</span><div class="analyticsTrack"><div class="analyticsFill" style="width:${pct}%"></div></div><span>${x.produced}</span></div>`;\n        }).join("");\n    }\n    const resultHost = document.getElementById("resultBars");\n    if (resultHost) {\n        const maxResult = Math.max(1, payload.accepted, payload.rejected);\n        resultHost.innerHTML = [\n            ["Accepted", payload.accepted, "accept"],\n            ["Rejected", payload.rejected, "reject"]\n        ].map(([label, value, cls]) => `<div class="analyticsBarRow"><span>${label}</span><div class="analyticsTrack"><div class="analyticsFill ${cls}" style="width:${Math.round(value/maxResult*100)}%"></div></div><span>${value}</span></div>`).join("");\n    }\n    const rows = document.getElementById("historyRows");\n    if (rows) {\n        const recent = payload.history.slice(-12).reverse();\n        rows.innerHTML = recent.length ? recent.map(x =>\n            `<tr><td>${x.time}</td><td>${x.product}</td><td>${x.defect}</td><td style="color:${x.result === "ACCEPT" ? "#4ade80" : "#fb7185"};font-weight:700">${x.result}</td></tr>`\n        ).join("") : \'<tr><td colspan="4">No inspections completed yet.</td></tr>\';\n    }\n}\n\nfunction sendState() {\n    const payload = {\n        total, accepted, rejected,\n        defectRate: total ? Math.round(rejected / total * 100) : 0,\n        typeStats: typeStats.map(x => ({...x})),\n        history: history.slice(-100),\n        timeline: productionTimeline.slice(-100),\n        running\n    };\n    renderAnalytics(payload);\n    window.parent.postMessage({\n        isStreamlitMessage: true,\n        type: "streamlit:setComponentValue",\n        value: payload,\n        dataType: "json"\n    }, "*");\n}\n\n\n\n\nconst defects=[\n    "Missing gear tooth",\n    "Deformed bottle wall",\n    "Crushed box corner",\n    "Deep surface scratch",\n    "Cylinder dent"\n];\n\nconst colors=[\n    0x60a5fa,0xa78bfa,0xfbbf24,0x94a3b8,0x34d399\n];\n\nfunction createProduct(type,defective) {\n\n    const g=new THREE.Group();\n    const m=mat(colors[type],.45,.35);\n\n    if(type===0) {\n        cylinder(.48,.48,.34,m,0,.32,0,g);\n        cylinder(.19,.19,.38,darkSteel,0,.32,0,g);\n\n        // Missing tooth is a real gap, not a red marking.\n        for(let i=0;i<12;i++) {\n            if(defective && i===3) continue;\n            const a=i*Math.PI/6;\n            const tooth=box(\n                .19,.22,.34,m,\n                Math.cos(a)*.52,.32,\n                Math.sin(a)*.52,g\n            );\n            tooth.rotation.y=-a;\n        }\n    }\n\n    else if(type===1) {\n        // Bottle body\n        const body=cylinder(.34,.34,.72,m,0,.43,0,g);\n\n        if(defective) {\n            // Physical-looking indentation in the bottle wall\n            const dent=new THREE.Mesh(\n                new THREE.SphereGeometry(.22,24,18),\n                mat(0x263b50,.3,.7)\n            );\n            dent.scale.set(.15,.75,.65);\n            dent.position.set(.31,.45,0);\n            g.add(dent);\n        }\n\n        cylinder(.17,.25,.25,m,0,.9,0,g);\n        cylinder(.13,.13,.18,yellow,0,1.1,0,g);\n    }\n\n    else if(type===2) {\n\n    // Normal box\n    box(.85,.72,.72,m,0,.42,0,g);\n\n    if(defective) {\n\n        // Large crushed corner\n        box(.30,.12,.30,darkSteel,.32,.76,.30,g);\n\n        // Visible torn side panel\n        const crushed = new THREE.Mesh(\n            new THREE.ConeGeometry(.22,.42,4),\n            mat(0x8b7355)\n        );\n\n        crushed.position.set(.38,.42,.30);\n        crushed.rotation.z=Math.PI/3;\n        crushed.rotation.x=.5;\n\n        g.add(crushed);\n\n        // Broken cardboard flap\n        const flap=box(\n            .42,.07,.28,\n            mat(0xc08b45),\n            .25,.82,.32,g\n        );\n\n        flap.rotation.z=.3;\n    }\n}\n\n    else if(type===3) {\n        cylinder(.42,.42,.7,m,0,.4,0,g);\n        cylinder(.22,.22,.74,darkSteel,0,.4,0,g);\n\n        if(defective) {\n\n    // Large visible recessed scratch\n    const scratch=box(\n        .10,.62,.10,\n        mat(0x111827,.1,.95),\n        .32,.43,.18,g\n    );\n\n    scratch.rotation.z=.45;\n\n    // Raised damaged edge\n    const edge=box(\n        .15,.12,.13,\n        mat(0x64748b),\n        .28,.78,.18,g\n    );\n\n    edge.rotation.z=.45;\n}\n    }\n\n    else {\n        cylinder(.43,.43,.9,m,0,.5,0,g);\n\n        if(defective) {\n            // Visible inward dent with a dark recessed surface\n            const dent=new THREE.Mesh(\n                new THREE.SphereGeometry(.22,24,18),\n                mat(0x263849,.5,.7)\n            );\n            dent.scale.set(.14,.5,.6);\n            dent.position.set(.39,.5,0);\n            g.add(dent);\n        }\n    }\n\n    g.userData={type,defective};\n    return g;\n}\n\n// PRODUCTION STATE\n\nlet total=0;\nlet accepted=0;\nlet rejected=0;\nlet running=true;\nlet lastSpawn=0;\nlet lastTime=performance.now();\n\nfunction updateDashboard() {\n    document.getElementById("total").textContent=total;\n    document.getElementById("accepted").textContent=accepted;\n    document.getElementById("rejected").textContent=rejected;\n\n    document.getElementById("rate").textContent=\n        (total?Math.round(rejected/total*100):0)+"%";\n    sendState();\n}\n\nfunction message(text) {\n    document.getElementById("message").textContent=text;\n}\n\nfunction spawnProduct() {\n    const type=Math.floor(Math.random()*5);\n    const defective=Math.random()*100<C.defectRate;\n\n    const model=createProduct(type,defective);\n    model.position.set(-6.15,1.12,0);\n    scene.add(model);\n\n    products.push({\n        mesh:model,\n        type,\n        defective,\n        stage:"moving",\n        scanStart:0,\n        scanProgress:0,\n        route:0,\n        pickProgress:0,\n        startPos:null,\n        targetPos:null,\n        result:null\n    });\n\n    total++;\n    typeStats[type].produced++;\n    updateDashboard();\n}\n\n// ROBOT ANIMATION HELPERS\n\nconst ROBOT_HOME = {\n    x: 2.2,\n    y: 4.0,\n    z: 0\n};\n\nconst PICK_HEIGHT = 3.65;\nconst BIN_HEIGHT = 2.75;\n\nlet robotBusy = false;\n\nfunction setClaw(open) {\n    clawLeft.position.x = open ? -0.28 : -0.13;\n    clawRight.position.x = open ? 0.28 : 0.13;\n}\n\nfunction moveTowards(current, target, amount) {\n    return current + (target - current) * Math.min(amount, 1);\n}\n\nfunction attachProductToRobot(product) {\n\n    // Remove from the main scene and attach to the gripper.\n    scene.remove(product.mesh);\n    trolley.add(product.mesh);\n\n    // Product is held directly underneath the gripper.\n    product.mesh.position.set(0, -2.35, 0);\n    product.mesh.rotation.set(0, 0, 0);\n\n    product.attached = true;\n}\n\nfunction releaseProductFromRobot(product) {\n\n    // Calculate its actual world position before detaching.\n    trolley.updateMatrixWorld(true);\n\n    const worldPosition = new THREE.Vector3();\n    product.mesh.getWorldPosition(worldPosition);\n\n    trolley.remove(product.mesh);\n    scene.add(product.mesh);\n\n    product.mesh.position.copy(worldPosition);\n    product.mesh.rotation.set(0, 0, 0);\n\n    product.attached = false;\n}\n\n// CAMERA VIEWS\n\nlet cameraTarget=new THREE.Vector3(0,1,0);\nlet cameraDistance=16;\n\nconst views={\n    iso:new THREE.Vector3(9,8,14),\n    front:new THREE.Vector3(0,5,20),\n    side:new THREE.Vector3(19,6,0)\n};\n\nfunction setView(name) {\n    camera.position.copy(views[name]);\n    cameraTarget.set(0,1,0);\n    camera.lookAt(cameraTarget);\n    cameraDistance=camera.position.length();\n}\n\ndocument.getElementById("iso").onclick=()=>setView("iso");\ndocument.getElementById("front").onclick=()=>setView("front");\ndocument.getElementById("side").onclick=()=>setView("side");\n\ndocument.getElementById("zoomIn").onclick=()=>{\n    camera.position.multiplyScalar(.88);\n    camera.lookAt(cameraTarget);\n};\n\ndocument.getElementById("zoomOut").onclick=()=>{\n    camera.position.multiplyScalar(1.12);\n    camera.lookAt(cameraTarget);\n};\n\n// Mouse wheel zoom\nrenderer.domElement.addEventListener("wheel",e=>{\n    e.preventDefault();\n    camera.position.multiplyScalar(e.deltaY>0?1.08:.92);\n    camera.lookAt(cameraTarget);\n},{passive:false});\n\n// Mouse drag camera orbit\nlet dragging=false;\nlet previousX=0;\nlet previousY=0;\n\nrenderer.domElement.addEventListener("pointerdown",e=>{\n    dragging=true;\n    previousX=e.clientX;\n    previousY=e.clientY;\n});\n\nwindow.addEventListener("pointerup",()=>dragging=false);\n\nwindow.addEventListener("pointermove",e=>{\n    if(!dragging)return;\n\n    const dx=e.clientX-previousX;\n    const dy=e.clientY-previousY;\n\n    previousX=e.clientX;\n    previousY=e.clientY;\n\n    const offset=camera.position.clone().sub(cameraTarget);\n\n    const spherical=new THREE.Spherical().setFromVector3(offset);\n\n    spherical.theta-=dx*.004;\n    spherical.phi=Math.max(.2,Math.min(1.45,spherical.phi+dy*.004));\n\n    offset.setFromSpherical(spherical);\n    camera.position.copy(cameraTarget).add(offset);\n    camera.lookAt(cameraTarget);\n});\n\n// START / PAUSE / RESET\n\nfunction setRunning(v) {\n    running=v;\n    document.getElementById("start").disabled=v;\n    document.getElementById("pause").disabled=!v;\n    message(v?"Production running.":"Production paused.");\n}\n\ndocument.getElementById("start").onclick=()=>setRunning(true);\ndocument.getElementById("pause").onclick=()=>setRunning(false);\n\ndocument.getElementById("reset").onclick=()=>{\n    products.forEach(p => {\n    if(p.mesh.parent) {\n        p.mesh.parent.remove(p.mesh);\n    }\n});\nrobotBusy = false;\n\n    total=accepted=rejected=0;\n    history.length=0;\n    productionTimeline.length=0;\n    typeStats.forEach(x => { x.produced=0; x.accepted=0; x.rejected=0; });\n    lastSpawn=performance.now();\n\n    trolley.position.set(2.2,4,0);\n    setClaw(true);\n    scanBar.position.y=1.3;\n\n    document.getElementById("scannerStatus").textContent="STANDBY";\n\n    updateDashboard();\n    setRunning(true);\n    message("Production counters reset. New inspection cycle ready.");\n};\n\n// INITIAL STATE\n\nsetClaw(true);\nsetView("iso");\nsetRunning(true);\n\n// ANIMATION LOOP\n\nfunction animate(now) {\n\n    requestAnimationFrame(animate);\n\n    const dt=Math.min((now-lastTime)/1000,.04);\n    lastTime=now;\n\n    const t=now*.001;\n\n    // Animated conveyor rollers and belt markings\n    if(running) {\n        rollers.forEach(r=>{\n            r.rotation.x+=dt*C.speed*2;\n        });\n\n        beltMarkers.forEach(b=>{\n            b.position.x-=dt*C.speed*1.3;\n\n            if(b.position.x < -6.6) {\n                b.position.x=6.6;\n            }\n        });\n    }\n\n    // Scanner light pulse\n    scanner.material.emissiveIntensity=\n        .6+.5*Math.sin(t*5);\n\n    let scanningProduct=null;\n\n    // SPAWN CONTROL\n\nif(running && now - lastSpawn > C.interval * 1000) {\n\n    const activeCount = products.filter(\n        p => p.stage !== "finished"\n    ).length;\n\n    const movingProducts = products.filter(\n        p => p.stage === "moving"\n    );\n\n    const entryClear = movingProducts.every(\n        p => p.mesh.position.x > -4.5\n    );\n\n    // Maximum three active products at a time.\n    if(activeCount < 3 && entryClear) {\n\n        spawnProduct();\n        lastSpawn = now;\n    }\n}\n\n    // PRODUCT STATES\n// Maintain a spaced queue at the robotic pickup station.\nconst queueProducts = products\n    .filter(p => p.stage === "transfer" || p.stage === "waiting")\n    .sort((a, b) => b.mesh.position.x - a.mesh.position.x);\n    const queueSlots = [1.5, 0.3, -0.9];\n\nfor(let i=products.length-1;i>=0;i--) {\n\n        const p=products[i];\n        const m=p.mesh;\n\n        if(!running)continue;\n\n        // 1. MOVE TO SCANNER\n        if(p.stage==="moving") {\n\n            m.position.x+=dt*C.speed*1.05;\n\n            if(m.position.x>=-1.65) {\n                m.position.x=-1.65;\n                p.stage="scanning";\n                p.scanStart=now;\n                p.scanProgress=0;\n                message("Scanner activated: "+names[p.type]+" undergoing quality inspection.");\n            }\n        }\n\n        // 2. VISIBLE BLUE SCANNING ACTION\n        else if(p.stage==="scanning") {\n\n            scanningProduct=p;\n\n            const elapsed=now-p.scanStart;\n            p.scanProgress=Math.min(elapsed/1600,1);\n\n            // Blue scanning bar travels vertically\n            scanBar.position.y=1.25+p.scanProgress*1.45;\n            scanGlow.position.y=scanBar.position.y;\n            scanGlow.intensity=8;\n\nif(p.scanProgress>=1) {\n\n    scanBar.position.y=1.3;\n\n    // Inspection completed. Let the conveyor carry\n    // the product towards the robotic pickup station.\n    p.stage="transfer";\n    p.result=p.defective?"REJECT":"ACCEPT";\n\n    document.getElementById("scannerStatus").textContent=\n        p.result;\n\n    message(\n        p.defective\n        ?"DEFECT DETECTED — product moving towards robotic sorting."\n        :"QUALITY PASSED — product moving towards robotic sorting."\n    );\n}\n        }\n\n       // 3. MOVE INTO A SPACED ROBOT PICKUP QUEUE\n\nelse if(p.stage === "transfer" || p.stage === "waiting") {\n\n    const queueIndex = queueProducts.indexOf(p);\n\n    const targetX = queueSlots[\n        Math.min(queueIndex, queueSlots.length - 1)\n    ];\n\n    if(p.stage === "transfer") {\n\n        m.position.x = moveTowards(\n            m.position.x,\n            targetX,\n            dt * C.speed * 2.2\n        );\n\n        if(m.position.x >= targetX - 0.05) {\n\n            m.position.x = targetX;\n\n            if(queueIndex === 0) {\n                p.stage = "waiting";\n            }\n        }\n    }\n\n    else if(queueIndex !== 0) {\n        p.stage = "transfer";\n    }\n}\n\n        // 4. ROBOTIC PICK AND PLACE\nelse if(p.stage==="robot") {\n\n    // PHASE 1: Move to pickup position\n    if(p.robotPhase==="approach") {\n\n        trolley.position.x = moveTowards(\n            trolley.position.x, 1.5, dt*6*ARM_SPEED()\n        );\n\n        trolley.position.z = moveTowards(\n            trolley.position.z, 0, dt*6*ARM_SPEED()\n        );\n\n        trolley.position.y = moveTowards(\n            trolley.position.y, ROBOT_HOME.y, dt*6*ARM_SPEED()\n        );\n\n        if(\n            Math.abs(trolley.position.x-1.5)<0.04 &&\n            Math.abs(trolley.position.z)<0.04\n        ) {\n            p.robotPhase="lower";\n        }\n    }\n\n    // PHASE 2: Lower gripper to the product\n    else if(p.robotPhase==="lower") {\n\n        trolley.position.y = moveTowards(\n            trolley.position.y, PICK_HEIGHT, dt*5*ARM_SPEED()\n        );\n\n        if(trolley.position.y <= PICK_HEIGHT+0.035) {\n            p.robotPhase="grip";\n        }\n    }\n\n    // PHASE 3: Grip product\n    else if(p.robotPhase==="grip") {\n\n        setClaw(false);\n\n        p.gripTimer = (p.gripTimer || 0) + dt;\n\n        if(p.gripTimer >= 0.15) {\n\n            attachProductToRobot(p);\n\n            p.robotPhase="lift";\n\n            message("Gripper secured product. Lifting.");\n        }\n    }\n\n    // PHASE 4: Lift product safely\n    else if(p.robotPhase==="lift") {\n\n        trolley.position.y = moveTowards(\n            trolley.position.y, ROBOT_HOME.y, dt*5*ARM_SPEED()\n        );\n\n        if(trolley.position.y >= ROBOT_HOME.y-0.035) {\n            p.robotPhase="travel";\n        }\n    }\n\n    // PHASE 5: Travel to the correct bin\n    else if(p.robotPhase==="travel") {\n\n        const targetX = 5.4;\n        const targetZ = p.defective ? 2.5 : -2.5;\n\n        trolley.position.x = moveTowards(\n            trolley.position.x, targetX, dt*4*ARM_SPEED()\n        );\n\n        trolley.position.z = moveTowards(\n            trolley.position.z, targetZ,  dt*4*ARM_SPEED()\n        );\n\n        if(\n            Math.abs(trolley.position.x-targetX)<0.045 &&\n            Math.abs(trolley.position.z-targetZ)<0.045\n        ) {\n            p.robotPhase="lowerBin";\n        }\n    }\n\n    // PHASE 6: Lower product into bin\n    else if(p.robotPhase==="lowerBin") {\n\n        trolley.position.y = moveTowards(\n            trolley.position.y, BIN_HEIGHT, dt*4*ARM_SPEED()\n        );\n\n        if(trolley.position.y <= BIN_HEIGHT+0.035) {\n            p.robotPhase="release";\n        }\n    }\n\n    // PHASE 7: Release product\n    else if(p.robotPhase==="release") {\n\n        setClaw(true);\n\n        p.releaseTimer = (p.releaseTimer || 0) + dt;\n\n        if(p.releaseTimer >= 0.15) {\n\n            releaseProductFromRobot(p);\n\n            if(p.defective) {\n                rejected++;\n                typeStats[p.type].rejected++;\n            } else {\n                accepted++;\n                typeStats[p.type].accepted++;\n            }\n\n            history.push({\n                time: new Date().toLocaleTimeString(),\n                product:names[p.type],\n                defect:p.defective?defects[p.type]:"None",\n                result:p.result\n            });\n\n            if(history.length>100) history.shift();\n\n            productionTimeline.push({\n                time: new Date().toLocaleTimeString(),\n                total, accepted, rejected\n            });\n            if(productionTimeline.length>100) productionTimeline.shift();\n\n            updateDashboard();\n\n            p.robotPhase="raiseAfterDrop";\n\n            message(\n                names[p.type]+" placed into "+\n                (p.defective?"REJECT":"ACCEPT")+" bin."\n            );\n        }\n    }\n\n    // PHASE 8: Raise empty gripper\n    else if(p.robotPhase==="raiseAfterDrop") {\n\n        trolley.position.y = moveTowards(\n            trolley.position.y, ROBOT_HOME.y, dt*5\n        );\n\n        if(trolley.position.y >= ROBOT_HOME.y-0.035) {\n            p.robotPhase="returnHome";\n        }\n    }\n\n    // PHASE 9: Return to home position\n    else if(p.robotPhase==="returnHome") {\n\n        trolley.position.x = moveTowards(\n            trolley.position.x, ROBOT_HOME.x, dt*4\n        );\n\n        trolley.position.z = moveTowards(\n            trolley.position.z, ROBOT_HOME.z, dt*4\n        );\n\n        if(\n            Math.abs(trolley.position.x-ROBOT_HOME.x)<0.04 &&\n            Math.abs(trolley.position.z-ROBOT_HOME.z)<0.04\n        ) {\n\n            trolley.position.set(\n                ROBOT_HOME.x,\n                ROBOT_HOME.y,\n                ROBOT_HOME.z\n            );\n\n            p.stage="finished";\n            robotBusy=false;\n\ntrolley.position.set(\n    ROBOT_HOME.x,\n    ROBOT_HOME.y,\n    ROBOT_HOME.z\n);\n\nsetClaw(true);\n\n            message("Robot returned home. Ready for next product.");\n        }\n    }\n}\n}\n    // Activate robot only when it has completely returned home.\n\nconst waiting = products.find(\n    p => p.stage === "waiting"\n);\n\nif(\n    running &&\n    waiting &&\n    !robotBusy\n) {\n\n    robotBusy=true;\n\n    waiting.stage="robot";\n    waiting.robotPhase="approach";\n\n    waiting.gripTimer=0;\n    waiting.releaseTimer=0;\n\n    message("Robot starting a new pick-and-place cycle.");\n}\n\n    if(!scanningProduct) {\n        scanGlow.intensity=0;\n    }\n    // Remove completed products from the active simulation list.\n// Products already placed in the bins remain visible.\nfor(let i = products.length - 1; i >= 0; i--) {\n    if(products[i].stage === "finished") {\n        products.splice(i, 1);\n    }\n}\nconst activeRobot = products.find(\n    p => p.stage === "robot"\n);\n\nconst waitingCount = products.filter(\n    p => p.stage === "waiting"\n).length;\n\nconst transferCount = products.filter(\n    p => p.stage === "transfer"\n).length;\n\ndocument.getElementById("debug").textContent =\n    "ROBOT: " +\n    (activeRobot ? activeRobot.robotPhase : "IDLE") +\n    " | BUSY: " + robotBusy +\n    " | WAITING: " + waitingCount +\n    " | TRANSFER: " + transferCount;\n\n    renderer.render(scene,camera);\n}\n\nrequestAnimationFrame(animate);\n\n// RESIZE\nwindow.addEventListener("resize",()=>{\n    const w=host.clientWidth;\n    const h=host.clientHeight;\n\n    camera.aspect=w/h;\n    camera.updateProjectionMatrix();\n    renderer.setSize(w,h);\n});\n\n})();\n</script>\n</body>\n</html>\n'


# The complete 3D factory and its live dashboard are embedded in this one file.
components.html(FACTORY_HTML, height=1120, scrolling=True)

# ==========================================
# LIVE YOLO WEBCAM OBJECT DETECTION
# ==========================================

import av
import cv2
from ultralytics import YOLO
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase

st.markdown("---")

st.header("🧠 LIVE AI OBJECT DETECTION")
st.caption(
    "Real-time object detection using laptop webcam "
    "and Ultralytics YOLO."
)

@st.cache_resource
def load_yolo_model():
    return YOLO("yolo11n.pt")


try:
    model = load_yolo_model()

    st.success("YOLO model loaded successfully.")

    class YOLOProcessor(VideoProcessorBase):

        def recv(self, frame):

            image = frame.to_ndarray(format="bgr24")

            results = model.predict(
                source=image,
                conf=0.35,
                imgsz=640,
                verbose=False
            )

            annotated_image = results[0].plot()

            return av.VideoFrame.from_ndarray(
                annotated_image,
                format="bgr24"
            )

    st.markdown("### 📷 Webcam Detection Feed")

    webrtc_streamer(
        key="live-yolo-detection",
        video_processor_factory=YOLOProcessor,
        media_stream_constraints={
            "video": True,
            "audio": False
        },
        async_processing=True,
    )

    st.info(
        "YOLO identifies general objects and displays "
        "their detection labels and confidence scores."
    )

except Exception as e:
    st.error(f"YOLO initialization error: {e}")


st.caption(
    "AI Industrial Inspection & Smart Sorting System | "
    "Live YOLO Object Detection"
)
st.markdown("---")

st.markdown("""
<style>
.workflow-title {
    font-size: 26px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 5px;
}
.workflow-subtitle {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 25px;
}
.workflow-card {
    background: linear-gradient(145deg, #172940, #101d30);
    border: 1px solid #29415e;
    border-radius: 14px;
    padding: 22px 16px;
    min-height: 175px;
    text-align: center;
}
.workflow-icon {
    font-size: 34px;
    margin-bottom: 12px;
}
.workflow-name {
    color: #e2e8f0;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 9px;
}
.workflow-desc {
    color: #9fb2c9;
    font-size: 13px;
    line-height: 1.5;
}
.tech-card {
    background: #14243a;
    border: 1px solid #29415e;
    border-radius: 12px;
    padding: 17px;
    min-height: 115px;
}
.tech-name {
    color: #38bdf8;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 7px;
}
.tech-desc {
    color: #a9bbcf;
    font-size: 13px;
    line-height: 1.5;
}
</style>

<div class="workflow-title">⚙️ How Our AI Sorting System Works</div>
<div class="workflow-subtitle">
A smart industrial inspection workflow combining 3D simulation,
automated decision-making and production analytics.
</div>
""", unsafe_allow_html=True)

# WORKFLOW
steps = [
    ("📦", "01. Product Entry",
     "Products are generated and moved along the simulated conveyor."),
    ("🔍", "02. Visual Inspection",
     "The scanner station represents the inspection point on the production line."),
    ("🧠", "03. AI Analysis",
     "The prototype uses simulated defect labels. Optional YOLO can detect general objects in uploaded images."),
    ("🦾", "04. Smart Sorting",
     "The robotic mechanism directs products into the ACCEPT or REJECT bins."),
    ("📊", "05. Live Analytics",
     "Production counts, inspection results and sorting history are displayed on the dashboard.")
]

cols = st.columns(5)

for col, step in zip(cols, steps):
    icon, title, description = step
    with col:
        st.markdown(f"""
        <div class="workflow-card">
            <div class="workflow-icon">{icon}</div>
            <div class="workflow-name">{title}</div>
            <div class="workflow-desc">{description}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# TECHNOLOGY STACK
st.markdown("""
<div class="workflow-title">💻 Technology Behind the System</div>
<div class="workflow-subtitle">
The software components used to build the industrial sorting prototype.
</div>
""", unsafe_allow_html=True)

tech = [
    ("Python", "Core programming language for application logic."),
    ("Streamlit", "Interactive dashboard and user interface."),
    ("Three.js", "Real-time 3D factory and conveyor simulation."),
    ("YOLO", "Optional general-object detection using a pretrained model."),
    ("OpenCV", "Image and webcam processing in the standalone detection module.")
]

tech_cols = st.columns(5)

for col, (name, description) in zip(tech_cols, tech):
    with col:
        st.markdown(f"""
        <div class="tech-card">
            <div class="tech-name">{name}</div>
            <div class="tech-desc">{description}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div style="
    background:linear-gradient(90deg,#102b43,#14243a);
    border:1px solid #285071;
    border-radius:12px;
    padding:20px;
    text-align:center;
">
    <div style="color:#38bdf8;font-size:17px;font-weight:700;">
        🏭 AI-BASED INDUSTRIAL INSPECTION & SMART SORTING
    </div>
    <div style="color:#a9bbcf;font-size:13px;margin-top:8px;">
        Course Based Project Prototype | Intelligent Quality Control |
        Automated Sorting | Production Monitoring
    </div>
</div>
""", unsafe_allow_html=True)