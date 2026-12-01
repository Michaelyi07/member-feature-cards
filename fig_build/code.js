// S4-BRAND-011 Member Feature Card Builder — Figma plugin v3.
// v3: build-start removes stale report-page text nodes from earlier runs
//     (v1/v2 logs overlapped into garbled text in the delivered .fig).
// Builds 1 FeatureCard Master component + 6 instances + a build report.
// Every step logs to the Build Report PAGE so failure is visible after close.
// Knowledge-card guards applied: Q9 (setValueForMode), Q16 (manifest id),
// Q17 (component properties API), Q18 (no collection deletes), Q19 (font-first).
const SPEC = {
  colors: {
    "color/brand/primary":   "#1F2A44",
    "color/brand/accent":    "#E4572E",
    "color/brand/secondary": "#E8DCC8",
    "color/neutral/white":   "#FFFFFF"
  },
  features: [
    { key: "profile",   idx: "01", icon: "M4 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16 M16 9h3a1 1 0 0 1 1 1v11 M4 21h17 M8 7h2M8 11h2M8 15h2", name: "企业档案", benefit: "填一次，全平台资源方都能看见你", points: "一键建档\n信息一次填全\n资源方可见" },
    { key: "matching",  idx: "02", icon: "M2 10l4-4 4 1 4-1 4 4 M2 10v4l3 3 M22 10v4l-3.5 3.5c-.8.8-2 .8-2.8 0L14 15.7 M7 12l3.5 3.5c.8.8 2 .8 2.8 0L16 13", name: "资源对接", benefit: "提需求，专员帮你找到合适的会员企业", points: "提交需求\n专员对接\n精准匹配" },
    { key: "events",    idx: "03", icon: "M3 5h18v16H3z M8 3v4M16 3v4M3 10h18 M8 14h2M14 14h2M8 17h2", name: "活动报名", benefit: "公开活动、会员专场、闭门会一键报名", points: "活动日历\n一键报名\n满员候补" },
    { key: "concierge", idx: "04", icon: "M4 14v-2a8 8 0 0 1 16 0v2 M2 14h4v6H2z M18 14h4v6h-4z M20 20a3 3 0 0 1-3 3h-3", name: "会员管家", benefit: "空间服务与会员权益随时问，疑难转人工", points: "全天在线\n权益咨询\n疑难转人工" },
    { key: "benefits",  idx: "05", icon: "M3 9h18v4H3z M5 13v7a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-7 M12 9v12 M12 9c-2 0-4.5-.6-4.5-3A2.5 2.5 0 0 1 10 3.5c1.6 0 2 2.4 2 5.5z M12 9c2 0 4.5-.6 4.5-3A2.5 2.5 0 0 0 14 3.5c-1.6 0-2 2.4-2 5.5z", name: "会员权益", benefit: "权益余量随时查，每一项都用得明白", points: "余量查询\n使用记录\n到期提醒" },
    { key: "updates",   idx: "06", icon: "M3 11v3l4 1 2 5h2l-1.6-5.2 M3 11l14-6v13L3 14z M20 9a3 3 0 0 1 0 6", name: "会员动态", benefit: "会员企业最新进展，一手掌握", points: "动态流\n关注企业\n更新推送" }
  ],
  fontCandidates: ["Noto Sans SC", "Microsoft YaHei", "SimHei", "PingFang SC"],
  safeMargin: 96,
  W: 1080, H: 1920
};

const errors = [];
let FAM = null;
let reportText = null;
let reportPage = null;

function hexToRgb(hex) {
  const h = hex.replace("#", "");
  return { r: parseInt(h.slice(0, 2), 16) / 255, g: parseInt(h.slice(2, 4), 16) / 255, b: parseInt(h.slice(4, 6), 16) / 255 };
}
function ensureReportPage() {
  if (reportPage) return;
  reportPage = figma.root.children.find(p => p.name === "Build Report") || figma.createPage();
  reportPage.name = "Build Report";
}
function step(msg) {
  try {
    ensureReportPage();
    if (!reportText) {
      reportText = figma.createText();
      try { reportText.fontName = { family: FAM || "Inter", style: "Regular" }; } catch (e) {}
      reportText.fontSize = 28;
      reportText.x = 40; reportText.y = 40;
      reportPage.appendChild(reportText);
    }
    reportText.characters = (reportText.characters || "") + "\n" + msg;
    try { figma.currentPage = reportPage; } catch (e) {}
  } catch (e) { errors.push("report-step " + msg + ": " + e); }
}
function yieldMain() { return new Promise(r => setTimeout(r, 30)); }
function err(msg) { errors.push(msg); step("ERR " + msg); }

// v2: solid() receives the resolved Variable object (Q1/Q2: helper takes
// a Variable node, never an id/key string; alias type must be VARIABLE_ALIAS).
function solid(hex, colorVar) {
  const paint = { type: "SOLID", color: hexToRgb(hex) };
  return colorVar ? figma.variables.setBoundVariableForPaint(paint, "color", colorVar) : paint;
}

(async function build() {
  try {
    // Q19: guaranteed font FIRST, then live report page
    try { await figma.loadFontAsync({ family: "Inter", style: "Regular" }); FAM = "Inter"; }
    catch (e) { errors.push("Inter fallback: " + e); }
    ensureReportPage();
    // v3: report page may hold stale text nodes from earlier runs (overlapping
    // garbled view in delivered .fig) — remove text nodes only (Q18: nodes only).
    for (const c of [...reportPage.children]) c.remove();
    reportText = null;
    step("START v3 S4-BRAND-011 feature cards");

    const page = figma.root.children[0];
    for (const child of [...page.children]) child.remove();
    page.name = "Feature Card Components";
    // Q18: nodes only — never delete variable collections / text styles / pages
    step("cleanup done (nodes only)");

    for (const family of SPEC.fontCandidates) {
      try {
        await figma.loadFontAsync({ family, style: "Regular" });
        await figma.loadFontAsync({ family, style: "Bold" });
        FAM = family;
        break;
      } catch (e) { /* keep fallback */ }
    }
    step("font resolved: " + FAM);

    // --- variables (Q9: setValueForMode, never valuesForMode direct) ---
    const varMap = {};
    try {
      const col = figma.variables.createVariableCollection("Brand Tokens");
      const mode = col.modes[0].modeId;
      for (const path in SPEC.colors) {
        const v = figma.variables.createVariable(path, col, "COLOR");
        v.setValueForMode(mode, hexToRgb(SPEC.colors[path]));
        varMap[path] = v;
      }
      step("variables done: " + Object.keys(varMap).length);
    } catch (e) { err("variables: " + e); }

    function textNode(chars, size, weight, varKey) {
      const t = figma.createText();
      t.fontName = { family: FAM, style: weight >= 700 ? "Bold" : "Regular" };
      t.fontSize = size;
      t.characters = chars;
      t.fills = [solid(SPEC.colors[varKey], varMap[varKey])];
      return t;
    }

    // --- master component ---
    let master = null;
    try {
      master = figma.createComponent();
      master.name = "Feature Card Master";
      master.description = "S4-BRAND-011 member feature card master. Edit fills/text styles here: all 6 instances inherit (variable-layer text overridden per instance via component properties).";
      master.resizeWithoutConstraints(SPEC.W, SPEC.H);
      master.clipsContent = true;
      master.fills = [solid(SPEC.colors["color/brand/primary"], varMap["color/brand/primary"])];
      const layers = [
        ["01", 56, 900, "color/brand/accent",    SPEC.safeMargin, 80,  "layer:idx"],
        ["企业档案", 92, 900, "color/neutral/white", SPEC.safeMargin, 190, "layer:feature-name"],
        ["填一次，全平台资源方都能看见你", 54, 700, "color/brand/secondary", SPEC.safeMargin, 340, "layer:benefit"],
        ["一键建档\n信息一次填全\n资源方可见", 44, 500, "color/neutral/white", SPEC.safeMargin, 480, "layer:points"],
        ["会员空间平台", 30, 500, "color/brand/secondary", SPEC.W - 300, 84, "layer:brand"],
        ["扫码进入小程序 · 每日上新", 30, 500, "color/brand/secondary", SPEC.safeMargin, SPEC.H - 190, "layer:cta"],
        ["二维码占位 example.invalid", 22, 500, "color/brand/secondary", SPEC.W - 320, SPEC.H - 130, "layer:qr-label"]
      ];
      const propNames = {};
      for (const [chars, size, weight, colorVar, x, y, name] of layers) {
        const t = textNode(chars, size, weight, colorVar);
        t.x = x; t.y = y; t.name = name;
        master.appendChild(t);
      }
      // icon placeholder frame
      const icon = figma.createFrame();
      icon.name = "layer:icon";
      icon.x = SPEC.safeMargin + 90; icon.y = 68;
      icon.resize(84, 84);
      icon.fills = [];
      icon.strokes = [solid(SPEC.colors["color/brand/secondary"], varMap["color/brand/secondary"])];
      icon.strokeWeight = 3;
      icon.cornerRadius = 20;
      master.appendChild(icon);
      // QR placeholder
      const qr = figma.createRectangle();
      qr.name = "layer:qr";
      qr.x = SPEC.W - SPEC.safeMargin - 168; qr.y = SPEC.H - SPEC.safeMargin - 168;
      qr.resize(168, 168);
      qr.fills = [solid(SPEC.colors["color/neutral/white"], varMap["color/neutral/white"])];
      qr.strokes = [solid(SPEC.colors["color/brand/secondary"], varMap["color/brand/secondary"])];
      qr.strokeWeight = 3;
      qr.cornerRadius = 16;
      master.appendChild(qr);
      // UI mockup frame (wireframe)
      const mock = figma.createFrame();
      mock.name = "layer:mockup";
      mock.x = SPEC.safeMargin; mock.y = 660;
      mock.resize(SPEC.W - SPEC.safeMargin * 2, 900);
      mock.fills = [solid(SPEC.colors["color/neutral/white"], varMap["color/neutral/white"])];
      mock.cornerRadius = 28;
      mock.clipsContent = true;
      master.appendChild(mock);
      const mockBar = figma.createRectangle();
      mockBar.name = "mock:bar";
      mockBar.x = 0; mockBar.y = 0;
      mockBar.resize(mock.width, 72);
      mockBar.fills = [solid(SPEC.colors["color/brand/primary"], varMap["color/brand/primary"])];
      mock.appendChild(mockBar);

      // component properties for per-instance text (Q17: use returned names)
      const layerProps = [
        ["layer:idx", "Index", "01"],
        ["layer:feature-name", "Feature name", "企业档案"],
        ["layer:benefit", "Benefit", "填一次，全平台资源方都能看见你"],
        ["layer:points", "Points", "一键建档\n信息一次填全\n资源方可见"]
      ];
      for (const [layerName, propLabel, def] of layerProps) {
        try {
          const child = master.children.find(c => c.name === layerName);
          const pname = master.addComponentProperty(propLabel, "TEXT", def);
          child.componentPropertyReferences = { characters: pname };
          propNames[layerName] = pname;
        } catch (e) { err("component property " + layerName + ": " + e); }
      }
      try { master.setPluginData("prop_names", JSON.stringify(propNames)); } catch (e) {}
      page.appendChild(master);
      step("master done");
    } catch (e) { err("master: " + e); }

    // --- 6 instances ---
    let instCount = 0;
    if (master) {
      for (const f of SPEC.features) {
        try {
          const inst = master.createInstance();
          inst.name = "Feature Card — " + f.idx + " " + f.name;
          inst.x = 200 + instCount * 1250;
          inst.y = 200;
          try {
            const pn = JSON.parse(master.getPluginData("prop_names") || "{}");
            const patch = {};
            if (pn["layer:idx"]) patch[pn["layer:idx"]] = f.idx;
            if (pn["layer:feature-name"]) patch[pn["layer:feature-name"]] = f.name;
            if (pn["layer:benefit"]) patch[pn["layer:benefit"]] = f.benefit;
            if (pn["layer:points"]) patch[pn["layer:points"]] = f.points;
            if (Object.keys(patch).length) inst.setProperties(patch);
          } catch (e) { err("instance props " + f.key + ": " + e); }
          page.appendChild(inst);
          instCount++;
          step("instance " + f.idx + " " + f.name + " done");
          await yieldMain();
        } catch (e) { err("instance " + f.key + ": " + e); }
      }
    }

    figma.currentPage = page;
    step("FINAL done, errors=" + errors.length + " master=" + (master ? 1 : 0) + " instances=" + instCount);
  } catch (e) {
    err("FATAL " + (e && e.stack || e));
    step("FINAL WITH ERRORS, errors=" + errors.length);
  }
  figma.closePlugin();
})();
