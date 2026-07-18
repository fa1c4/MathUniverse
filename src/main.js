import ForceGraph3D from '3d-force-graph';
import { forceCollide } from 'd3-force-3d';
import * as THREE from 'three';
import SpriteText from 'three-spritetext';
import katex from 'katex';
import './styles.css';

const I18N = {
  cn: {
    htmlLang: 'zh-CN',
    brand: '数学宇宙',
    searchPlaceholder: '搜索概念、理论、定理、英文名或书中编号…',
    fullMap: '全图', autoRotate: '自动旋转', labelsMajor: '标签：主要', labelsAll: '标签：全部', labelsNone: '标签：关闭', export: '导出',
    filtersTitle: '地图控制', loading: '载入中…', branches: '数学分支区域', selectAll: '全选', clear: '清空',
    kinds: '节点层级', relations: '关系层级', local: '局部观察', oneHop: '一跳邻域', twoHop: '两跳邻域', restore: '恢复全图', focus: '聚焦所选',
    localHint: '选择节点后，可只显示与它相距一条或两条关系的知识。', mouse: '鼠标操作',
    gestures: ['<b>左键拖动空白</b> 旋转视角', '<b>滚轮</b> 拉近 / 推远', '<b>右键拖动</b> 平移视角', '<b>拖动节点</b> 调整局部布局', '<b>点击点 / 线</b> 查看内容与关系'],
    knowledgeMap: '知识地图', startNode: '从一个节点开始', welcomeTitle: '把数学看成一张可探索的网络',
    welcome1: '点表示概念、分支、理论、定理、开放问题与应用；线表示先修、使用、推广、对偶、原书交叉引用与应用等联系。',
    welcome2: '选择节点后可查看概要、原书位置、章节结构和邻接关系；选择一条线会解释两个对象为什么相连。',
    startFourier: '从“傅里叶变换”开始', startElliptic: '探索“椭圆曲线”',
    helpEyebrow: '使用说明', helpTitle: '如何阅读这张 3D 数学地图', helpStart: '开始探索',
    helpHtml: `
      <section><h3>地图语法</h3><p><b>大球</b>表示数学总根与主要分支；<b>中球</b>表示领域、定理和问题；<b>小球</b>表示概念。原书的 794 个编号章节作为可选来源层，默认关闭，可在左侧筛选器开启。相同颜色的点聚集在同一分支区域。</p></section>
      <section><h3>交互</h3><p>悬停查看名称；点击节点展开内容；点击关系线查看方向与解释；筛选器可以隐藏分支、节点类型或关系类型。</p></section>
      <section><h3>数据来源</h3><p>知识卡由双语 Markdown 生成，以《The Princeton Companion to Mathematics》的文章结构和交叉引用为骨架，并叠加人工整理的数学关系。</p></section>
      <section><h3>继续扩展</h3><p>编辑 <code>content/cn</code> 与 <code>content/en</code> 中的 Markdown，然后执行 <code>python tools/build_graph.py</code> 和 <code>npm run build</code>。</p></section>`,
    visibleStats: '{nodes} 个可见节点 · {links} 条关系', noMatches: '没有找到匹配节点。',
    kindFields: '数学总图与分支', kindConcepts: '核心概念与对象', kindResults: '定理、猜想与问题', kindContext: '总览、历史与方法', kindApplications: '应用领域', kindSourceSections: '原书编号章节', kindIndexTerms: '原书印刷索引',
    relStructure: '结构与归属', relLearning: '先修与构建', relTheory: '数学联系', relSource: '原书交叉引用', relApplications: '应用联系',
    legendTitle: '关系颜色', legendPrereq: '先修', legendStudy: '研究 / 使用', legendBridge: '对偶 / 桥梁', legendResult: '定理涉及', legendSource: '原书引用',
    overview: '概览', intuition: '直觉与阅读方式', keyIdeas: '关键思想', coreQuestions: '核心问题', objects: '研究对象', outline: '原文章节结构', sourceSynopsis: '英文来源概要',
    mapCoordinates: '地图坐标', directRelations: '直接关系', adjacentNodes: '相邻节点', sourceEntry: '原书条目', bookPage: '书中页码', pdfPage: 'PDF 页码',
    allRelations: '全部直接关系', noVisibleRelations: '当前没有可见关系。', openMarkdown: '打开 Markdown', focusNode: '聚焦节点', releasePosition: '释放位置',
    relationship: '数学对象之间的关系', directed: '有向关系', bidirectional: '双向关系', crossBranch: '跨分支桥梁', whyConnected: '为什么相连', direction: '关系方向', endpointsSource: '两端节点的来源坐标',
    directionText: '从“{source}”指向“{target}”。箭头可以表示依赖、使用、推广、定理作用对象、引用或应用方向。', symmetricText: '这是一条对称关系，两个方向具有同等意义。',
    viewSource: '查看起点', viewTarget: '查看终点', selectFirst: '请先选择一个节点。', neighborhoodToast: '正在显示“{name}”的 {depth} 跳邻域。',
    fixedToast: '已固定“{name}”的位置；在节点上单击右键可释放。', releasedToast: '已释放“{name}”，它会重新参与布局。', exportedToast: '知识图谱 JSON 已导出。',
    branchFallback: '数学总图', otherCount: '另有 {count} 个', relationIncoming: '入', relationOutgoing: '出',
    nodesLabel: '个', linksLabel: '条', sourceData: '结构化知识卡', noPrereq: '当前未标注直接先修。', noDownstream: '当前没有以它为直接先修的节点。',
    directPrereq: '直接先修', downstream: '以它为先修的知识', status: '状态', definitionsCount: '定义陈述', theoryCount: '理论陈述', formulaCount: '公式', referenceCount: '展开引用',
    fullEntry: '完整知识卡', evidence: '书内关系证据', evidencePages: '证据所在 PDF 页', switchLanguage: 'EN',
  },
  en: {
    htmlLang: 'en',
    brand: 'Math Universe',
    searchPlaceholder: 'Search concepts, theories, results, Chinese names, or book sections…',
    fullMap: 'Full map', autoRotate: 'Auto rotate', labelsMajor: 'Labels: major', labelsAll: 'Labels: all', labelsNone: 'Labels: off', export: 'Export',
    filtersTitle: 'Map controls', loading: 'Loading…', branches: 'Mathematical regions', selectAll: 'All', clear: 'Clear',
    kinds: 'Node layers', relations: 'Relation layers', local: 'Local view', oneHop: '1-hop', twoHop: '2-hop', restore: 'Full graph', focus: 'Focus selected',
    localHint: 'After selecting a node, show only knowledge one or two relations away.', mouse: 'Mouse controls',
    gestures: ['<b>Drag empty space</b> rotate view', '<b>Mouse wheel</b> zoom in / out', '<b>Right drag</b> pan view', '<b>Drag a node</b> adjust local layout', '<b>Click a point / line</b> inspect content or a relation'],
    knowledgeMap: 'Knowledge map', startNode: 'Start from a node', welcomeTitle: 'Explore mathematics as a connected network',
    welcome1: 'Points represent concepts, branches, theories, theorems, open problems, and applications. Lines represent prerequisites, use, generalization, duality, book cross-references, and applications.',
    welcome2: 'Select a node to inspect its synopsis, source location, article outline, and neighbors. Select a line to see why the two objects are connected.',
    startFourier: 'Start with Fourier Transform', startElliptic: 'Explore Elliptic Curves',
    helpEyebrow: 'Help', helpTitle: 'How to read the 3D mathematics map', helpStart: 'Start exploring',
    helpHtml: `
      <section><h3>Map grammar</h3><p><b>Large spheres</b> are the root and major branches; <b>medium spheres</b> are fields, results, and problems; <b>small spheres</b> are concepts. The book's 794 numbered sections form an optional source layer that is off by default and can be enabled in the left filter panel. Nodes with the same color cluster into a mathematical region.</p></section>
      <section><h3>Interaction</h3><p>Hover for names, click nodes for content, click lines for relation details, and use filters to hide branches, node types, or relation types.</p></section>
      <section><h3>Data source</h3><p>The atlas is generated from bilingual Markdown. It uses the article structure and cross-references of <i>The Princeton Companion to Mathematics</i>, together with curated mathematical links.</p></section>
      <section><h3>Extend it</h3><p>Edit Markdown under <code>content/en</code> and <code>content/cn</code>, then run <code>python tools/build_graph.py</code> and <code>npm run build</code>.</p></section>`,
    visibleStats: '{nodes} visible nodes · {links} relations', noMatches: 'No matching nodes found.',
    kindFields: 'Root map and branches', kindConcepts: 'Core concepts and objects', kindResults: 'Theorems, conjectures, and problems', kindContext: 'Overview, history, and methods', kindApplications: 'Application areas', kindSourceSections: 'Numbered source sections', kindIndexTerms: 'Printed source index',
    relStructure: 'Structure and membership', relLearning: 'Prerequisites and construction', relTheory: 'Mathematical connections', relSource: 'Book cross-references', relApplications: 'Application links',
    legendTitle: 'Relation colors', legendPrereq: 'Prerequisite', legendStudy: 'Study / use', legendBridge: 'Duality / bridge', legendResult: 'Result about', legendSource: 'Book reference',
    overview: 'Overview', intuition: 'Intuition and reading lens', keyIdeas: 'Key ideas', coreQuestions: 'Core questions', objects: 'Objects', outline: 'Source article outline', sourceSynopsis: 'Source synopsis',
    mapCoordinates: 'Map coordinates', directRelations: 'Direct relations', adjacentNodes: 'Adjacent nodes', sourceEntry: 'Book entry', bookPage: 'Printed page', pdfPage: 'PDF page',
    allRelations: 'All direct relations', noVisibleRelations: 'No visible relations.', openMarkdown: 'Open Markdown', focusNode: 'Focus node', releasePosition: 'Release position',
    relationship: 'Relationship between mathematical objects', directed: 'Directed relation', bidirectional: 'Bidirectional relation', crossBranch: 'Cross-branch bridge', whyConnected: 'Why they are connected', direction: 'Direction', endpointsSource: 'Source coordinates of both endpoints',
    directionText: 'The relation points from “{source}” to “{target}”. An arrow may encode dependency, use, generalization, the subject of a theorem, a citation, or an application direction.', symmetricText: 'This relation is symmetric; both directions have equal meaning.',
    viewSource: 'View source', viewTarget: 'View target', selectFirst: 'Select a node first.', neighborhoodToast: 'Showing the {depth}-hop neighborhood of “{name}”.',
    fixedToast: 'Pinned “{name}”. Right-click the node to release it.', releasedToast: 'Released “{name}”; it will rejoin the layout.', exportedToast: 'Knowledge graph JSON exported.',
    branchFallback: 'Mathematics root map', otherCount: '{count} more', relationIncoming: 'in', relationOutgoing: 'out',
    nodesLabel: 'nodes', linksLabel: 'links', sourceData: 'Structured knowledge card', noPrereq: 'No direct prerequisite is currently marked.', noDownstream: 'No node currently uses this as a direct prerequisite.',
    directPrereq: 'Direct prerequisites', downstream: 'Knowledge that builds on it', status: 'Status', definitionsCount: 'Definitions', theoryCount: 'Theory statements', formulaCount: 'Formulae', referenceCount: 'Expanded references',
    fullEntry: 'Full knowledge card', evidence: 'Evidence from the book', evidencePages: 'Evidence PDF pages', switchLanguage: '中文',
  },
};

async function loadRuntimeLanguage() {
  const query = new URLSearchParams(window.location.search).get('lang');
  if (query === 'en' || query === 'cn') return query;
  try {
    const response = await fetch('/runtime-config.json', { cache: 'no-store' });
    if (response.ok) {
      const config = await response.json();
      if (config.language === 'en' || config.language === 'cn') return config.language;
    }
  } catch {
    // Vite's development server has no runtime endpoint; use local preference or Chinese.
  }
  const saved = localStorage.getItem('math-universe-language');
  return saved === 'en' || saved === 'cn' ? saved : 'cn';
}

const language = await loadRuntimeLanguage();
localStorage.setItem('math-universe-language', language);
const text = I18N[language];
const graphResponse = await fetch(`/data/mathGraph.${language}.json`, { cache: 'no-store' });
if (!graphResponse.ok) throw new Error(`Could not load graph data: ${graphResponse.status}`);
const graphSource = await graphResponse.json();

document.documentElement.lang = text.htmlLang;
document.title = graphSource.meta.title;

function t(key, values = {}) {
  let value = text[key] ?? key;
  for (const [name, replacement] of Object.entries(values)) {
    value = value.replaceAll(`{${name}}`, String(replacement));
  }
  return value;
}

const graphEl = document.getElementById('graph');
const filtersPanel = document.getElementById('filters-panel');
const detailPanel = document.getElementById('detail-panel');
const detailEyebrow = document.getElementById('detail-eyebrow');
const detailTitle = document.getElementById('detail-title');
const detailContent = document.getElementById('detail-content');
const branchFiltersEl = document.getElementById('branch-filters');
const kindFiltersEl = document.getElementById('kind-filters');
const relationFiltersEl = document.getElementById('relation-filters');
const visibleStatsEl = document.getElementById('visible-stats');
const searchInput = document.getElementById('search-input');
const searchResultsEl = document.getElementById('search-results');
const toastEl = document.getElementById('toast');
const legendEl = document.getElementById('legend');
const helpDialog = document.getElementById('help-dialog');

applyStaticText();
showWelcome();

const rawData = structuredClone(graphSource);
const branchMeta = rawData.meta.branches;
const branchKeys = Object.keys(branchMeta);
const branchCenters = createBranchCenters(branchKeys, 285);

const KIND_GROUPS = {
  fields: { label: t('kindFields'), kinds: new Set(['root', 'branch', 'subfield']) },
  concepts: { label: t('kindConcepts'), kinds: new Set(['core', 'concept']) },
  results: { label: t('kindResults'), kinds: new Set(['theorem', 'conjecture', 'problem', 'paradox']) },
  context: { label: t('kindContext'), kinds: new Set(['overview', 'history', 'method']) },
  applications: { label: t('kindApplications'), kinds: new Set(['application']) },
  sourceSections: { label: t('kindSourceSections'), kinds: new Set(['section']) },
  indexTerms: { label: t('kindIndexTerms'), kinds: new Set(['index_term']) },
};

const RELATION_GROUPS = {
  structure: { label: t('relStructure') },
  learning: { label: t('relLearning') },
  theory: { label: t('relTheory') },
  source: { label: t('relSource') },
  applications: { label: t('relApplications') },
};

const RELATION_COLORS = {
  contains: '#94a3b8', subfield_of: '#67e8f9', belongs_to: '#475569', studies: '#38bdf8', prerequisite: '#22d3ee',
  supports: '#a5b4fc', generalizes: '#c084fc', generalized_by: '#c084fc', completed_by: '#c084fc', models: '#f59e0b',
  represented_by: '#818cf8', property_of: '#a3e635', forms: '#f472b6', used_by: '#60a5fa', used_in_proof: '#fb923c',
  theorem_about: '#fb923c', duality: '#facc15', related: '#94a3b8', contrast: '#f87171', implemented_by: '#8b5cf6',
  solves: '#34d399', explains: '#fbbf24', connected_to: '#facc15', central_to: '#f97316', computes: '#2dd4bf',
  constructed_by: '#34d399', ambient_space: '#6366f1', defined_on: '#38bdf8', drives: '#fb7185', classifies: '#2dd4bf',
  uniformizes: '#22d3ee', deck_group: '#60a5fa', tool_of: '#a78bfa', solved_by: '#34d399', extends: '#c084fc',
  foundation_of: '#67e8f9', eigenfunctions: '#f472b6', refines: '#60a5fa', includes: '#94a3b8', constructs: '#34d399',
  studied_by: '#38bdf8', generates_flow: '#fb7185', generated_by: '#fb923c', moonshine: '#facc15', dual_view: '#facc15',
  example_of: '#a3e635', develops: '#67e8f9', uses: '#60a5fa', complements: '#facc15', builds_on: '#a78bfa',
  application_of: '#84cc16', cross_reference: '#64748b', indexed_at: '#475569',
};

const state = {
  activeBranches: new Set(branchKeys),
  activeKindGroups: new Set(Object.keys(KIND_GROUPS).filter((key) => !['sourceSections', 'indexTerms'].includes(key))),
  activeRelationGroups: new Set(Object.keys(RELATION_GROUPS).filter((key) => key !== 'source')),
  selectedNode: null,
  selectedLink: null,
  hoveredNode: null,
  hoveredLink: null,
  neighborhood: null,
  neighborhoodDepth: 0,
  labelsMode: 'major',
  autoRotate: false,
  searchMatches: [],
  searchCursor: -1,
  initialFitDone: false,
};

const data = prepareData(rawData);
const nodeById = new Map(data.nodes.map((node) => [node.id, node]));
const linkById = new Map(data.links.map((link) => [link.id, link]));
const adjacency = buildAdjacency(data);
const searchableNodes = buildSearchIndex(data.nodes);

renderBranchFilters();
renderKindFilters();
renderRelationFilters();
renderLegend();

const Graph = new ForceGraph3D(graphEl, { controlType: 'orbit' })
  .graphData(data)
  .backgroundColor('#050816')
  .showNavInfo(false)
  .nodeId('id')
  .nodeVal((node) => node.val || 3)
  .nodeColor(nodeColor)
  .nodeOpacity(0.9)
  .nodeResolution(18)
  .nodeLabel(nodeTooltip)
  .nodeVisibility(isNodeVisible)
  .nodeThreeObject(makeNodeLabel)
  .nodeThreeObjectExtend(true)
  .linkLabel(linkTooltip)
  .linkVisibility(isLinkVisible)
  .linkColor(linkColor)
  .linkWidth(linkWidth)
  .linkOpacity(0.38)
  .linkResolution(4)
  .linkHoverPrecision(7)
  .linkDirectionalArrowLength(linkArrowLength)
  .linkDirectionalArrowRelPos(0.72)
  .linkDirectionalArrowColor((link) => relationColor(link.relation))
  .linkDirectionalParticles(linkParticles)
  .linkDirectionalParticleWidth((link) => (state.selectedLink?.id === link.id ? 2.1 : 0.8))
  .linkDirectionalParticleColor((link) => relationColor(link.relation))
  .linkDirectionalParticleSpeed(0.006)
  .enableNodeDrag(true)
  .onNodeClick((node) => selectNode(node, { focus: true }))
  .onNodeHover((node) => {
    state.hoveredNode = node;
    graphEl.style.cursor = node ? 'pointer' : 'default';
    refreshGraphStyle(false);
  })
  .onNodeDragEnd((node) => {
    node.fx = node.x; node.fy = node.y; node.fz = node.z;
    showToast(t('fixedToast', { name: node.name }));
  })
  .onNodeRightClick((node, event) => {
    event?.preventDefault?.();
    releaseNode(node);
  })
  .onLinkClick((link) => selectLink(link))
  .onLinkHover((link) => {
    state.hoveredLink = link;
    graphEl.style.cursor = link ? 'pointer' : 'default';
    refreshGraphStyle(false);
  })
  .onBackgroundClick(() => {
    state.hoveredNode = null; state.hoveredLink = null;
    refreshGraphStyle(false);
  })
  .warmupTicks(55)
  .cooldownTime(9000)
  .onEngineStop(() => {
    if (!state.initialFitDone) {
      state.initialFitDone = true;
      setTimeout(() => fitVisibleGraph(1200), 80);
    }
  });

configureForces();
configureCamera();
addSceneDecorations();
refreshGraphStyle(true);
updateSelectionControls();
updateVisibleStats();

function applyStaticText() {
  document.getElementById('brand-title').textContent = t('brand');
  searchInput.placeholder = t('searchPlaceholder');
  document.getElementById('reset-view').textContent = t('fullMap');
  document.getElementById('toggle-rotate').textContent = t('autoRotate');
  document.getElementById('cycle-labels').textContent = t('labelsMajor');
  document.getElementById('export-json').textContent = t('export');
  document.getElementById('switch-language').textContent = t('switchLanguage');
  document.getElementById('filters-title').textContent = t('filtersTitle');
  document.getElementById('branches-title').textContent = t('branches');
  document.getElementById('branches-all').textContent = t('selectAll');
  document.getElementById('branches-none').textContent = t('clear');
  document.getElementById('kinds-title').textContent = t('kinds');
  document.getElementById('relations-title').textContent = t('relations');
  document.getElementById('local-title').textContent = t('local');
  document.getElementById('neighborhood-one').textContent = t('oneHop');
  document.getElementById('neighborhood-two').textContent = t('twoHop');
  document.getElementById('clear-neighborhood').textContent = t('restore');
  document.getElementById('focus-selection').textContent = t('focus');
  document.getElementById('local-hint').textContent = t('localHint');
  document.getElementById('mouse-title').textContent = t('mouse');
  document.getElementById('gesture-list').innerHTML = text.gestures.map((item) => `<span>${item}</span>`).join('');
  visibleStatsEl.textContent = t('loading');
  detailEyebrow.textContent = t('knowledgeMap');
  detailTitle.textContent = t('startNode');
  document.getElementById('help-eyebrow').textContent = t('helpEyebrow');
  document.getElementById('help-title').textContent = t('helpTitle');
  document.getElementById('help-body').innerHTML = t('helpHtml');
  document.getElementById('help-start').textContent = t('helpStart');
}

function showWelcome() {
  detailContent.innerHTML = `
    <div class="welcome-card">
      <div class="welcome-symbol">∞</div>
      <h3>${escapeHtml(t('welcomeTitle'))}</h3>
      <p>${escapeHtml(t('welcome1'))}</p>
      <p>${escapeHtml(t('welcome2'))}</p>
      <div class="welcome-actions">
        <button class="primary-btn" data-focus-node="concept-fourier-transform">${escapeHtml(t('startFourier'))}</button>
        <button class="secondary-btn" data-focus-node="concept-elliptic-curves">${escapeHtml(t('startElliptic'))}</button>
      </div>
    </div>`;
}

function prepareData(source) {
  const cloned = structuredClone(source);
  for (const node of cloned.nodes) {
    node.nameOther = node.nameOther || node.nameAlt || (language === 'cn' ? node.nameEn : node.nameCn) || '';
    node.nameAlt = node.nameAlt || node.nameOther;
    node.kindLabel = node.kindLabel || node.kind;
    node.branchName = node.branchName || branchMeta[node.branch]?.name || '';
    if (node.kind === 'root') {
      node.fx = node.fy = node.fz = 0;
      node.x = node.y = node.z = 0;
      node._clusterTarget = { x: 0, y: 0, z: 0 };
      continue;
    }
    const center = branchCenters[node.branch] || { x: 0, y: 0, z: 0 };
    if (node.kind === 'branch') {
      node.fx = center.x; node.fy = center.y; node.fz = center.z;
      node.x = center.x; node.y = center.y; node.z = center.z;
      node._clusterTarget = center;
      continue;
    }
    const radius = node.kind === 'subfield' ? 52 : ['theorem', 'conjecture', 'problem', 'paradox'].includes(node.kind) ? 44 : node.kind === 'application' ? 58 : node.kind === 'section' ? 27 : 35;
    node._clusterTarget = addVec(center, deterministicVector(node.id, radius));
    const jitter = deterministicVector(`${node.id}-jitter`, 12);
    node.x = node._clusterTarget.x + jitter.x;
    node.y = node._clusterTarget.y + jitter.y;
    node.z = node._clusterTarget.z + jitter.z;
  }
  return cloned;
}

function configureForces() {
  Graph.d3Force('center', null);
  Graph.d3Force('charge')
    .strength((node) => node.kind === 'root' ? -1200 : node.kind === 'branch' ? -650 : node.kind === 'subfield' ? -120 : node.kind === 'section' ? -18 : -46)
    .distanceMax(470);
  Graph.d3Force('link')
    .distance((link) => link.relation === 'contains' ? 270 : link.relation === 'subfield_of' ? 58 : link.relation === 'belongs_to' && endpointKind(link.source) === 'section' ? 38 : link.relation === 'cross_reference' ? 105 : 70)
    .strength((link) => link.hidden ? 0.005 : link.relation === 'subfield_of' ? 0.35 : link.relation === 'belongs_to' && endpointKind(link.source) === 'section' ? 0.12 : link.relation === 'cross_reference' ? 0.0035 : link.relation === 'contains' ? 0.06 : 0.035);
  Graph.d3Force('cluster', targetForce(0.12));
  Graph.d3Force('collision', forceCollide((node) => Math.max(5, Math.cbrt(node.val || 3) * 3.7)).strength(0.55).iterations(2));
  Graph.d3VelocityDecay(0.47);
  Graph.d3AlphaDecay(0.026);
}

function configureCamera() {
  const controls = Graph.controls();
  controls.enableDamping = true;
  controls.dampingFactor = 0.075;
  controls.rotateSpeed = 0.55;
  controls.zoomSpeed = 0.82;
  controls.panSpeed = 0.7;
  controls.minDistance = 42;
  controls.maxDistance = 1550;
  controls.autoRotate = false;
  controls.autoRotateSpeed = 0.32;
  controls.update();
}

function addSceneDecorations() {
  const scene = Graph.scene();
  const stars = 1300;
  const positions = new Float32Array(stars * 3);
  const random = mulberry32(20260718);
  for (let i = 0; i < stars; i += 1) {
    const radius = 600 + random() * 900;
    const theta = random() * Math.PI * 2;
    const u = random() * 2 - 1;
    const planar = Math.sqrt(1 - u * u);
    positions[i * 3] = radius * planar * Math.cos(theta);
    positions[i * 3 + 1] = radius * u;
    positions[i * 3 + 2] = radius * planar * Math.sin(theta);
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  const material = new THREE.PointsMaterial({ color: 0x94a3b8, size: 1.45, transparent: true, opacity: 0.34, depthWrite: false, sizeAttenuation: true });
  scene.add(new THREE.Points(geometry, material));

  for (const branch of branchKeys) {
    const center = branchCenters[branch];
    const sphere = new THREE.Mesh(
      new THREE.SphereGeometry(96, 24, 18),
      new THREE.MeshBasicMaterial({ color: branchMeta[branch].color, transparent: true, opacity: 0.045, wireframe: true, depthWrite: false, blending: THREE.AdditiveBlending }),
    );
    sphere.position.set(center.x, center.y, center.z);
    scene.add(sphere);
  }
}

function targetForce(strength = 0.1) {
  let nodes = [];
  function force(alpha) {
    for (const node of nodes) {
      if (node.fx != null || !node._clusterTarget) continue;
      node.vx += (node._clusterTarget.x - node.x) * strength * alpha;
      node.vy += (node._clusterTarget.y - node.y) * strength * alpha;
      node.vz += (node._clusterTarget.z - node.z) * strength * alpha;
    }
  }
  force.initialize = (newNodes) => { nodes = newNodes || []; };
  return force;
}

function relationGroup(relation) {
  if (['contains', 'belongs_to', 'subfield_of'].includes(relation)) return 'structure';
  if (['prerequisite', 'foundation_of', 'builds_on', 'develops', 'supports'].includes(relation)) return 'learning';
  if (['cross_reference', 'indexed_at'].includes(relation)) return 'source';
  if (relation === 'application_of') return 'applications';
  return 'theory';
}

function kindGroup(kind) {
  for (const [key, group] of Object.entries(KIND_GROUPS)) if (group.kinds.has(kind)) return key;
  return null;
}

function nodeColor(node) {
  if (state.selectedNode?.id === node.id) return '#ffffff';
  if (state.hoveredNode?.id === node.id) return '#e0f2fe';
  const base = node.color || '#94a3b8';
  if (state.selectedNode) {
    const neighbors = adjacency.neighborIds.get(state.selectedNode.id) || new Set();
    if (neighbors.has(node.id) || node.kind === 'branch') return blendColor(base, '#ffffff', 0.18);
    return blendColor(base, '#07101f', 0.72);
  }
  if (state.selectedLink) {
    const source = objectId(state.selectedLink.source);
    const target = objectId(state.selectedLink.target);
    if (node.id === source || node.id === target) return '#ffffff';
    return blendColor(base, '#07101f', 0.68);
  }
  return base;
}

function linkColor(link) {
  if (state.selectedLink?.id === link.id || state.hoveredLink?.id === link.id) return '#ffffff';
  const base = relationColor(link.relation);
  if (state.selectedNode) return isIncident(link, state.selectedNode.id) ? base : 'rgba(51,65,85,0.06)';
  if (state.selectedLink) return 'rgba(51,65,85,0.06)';
  if (['cross_reference', 'indexed_at'].includes(link.relation)) return 'rgba(100,116,139,0.18)';
  if (link.relation === 'contains') return 'rgba(148,163,184,0.30)';
  return base;
}

function linkWidth(link) {
  if (state.selectedLink?.id === link.id) return 3.8;
  if (state.hoveredLink?.id === link.id) return 2.6;
  if (state.selectedNode && isIncident(link, state.selectedNode.id)) return 1.55;
  if (['cross_reference', 'indexed_at'].includes(link.relation)) return 0.22;
  if (link.relation === 'contains') return 0.55;
  return Math.max(0.25, (link.weight || 1) * 0.38);
}

function linkArrowLength(link) {
  if (!link.directed) return 0;
  if (state.selectedLink?.id === link.id || state.hoveredLink?.id === link.id) return 6.2;
  if (state.selectedNode && isIncident(link, state.selectedNode.id)) return 3.0;
  return 0;
}

function linkParticles(link) {
  if (state.selectedLink?.id === link.id) return 4;
  if (state.hoveredLink?.id === link.id) return 2;
  return 0;
}

function isNodeVisible(node) {
  if (node.branch && !state.activeBranches.has(node.branch)) return false;
  const group = kindGroup(node.kind);
  if (group && !state.activeKindGroups.has(group)) return false;
  if (state.neighborhood && !state.neighborhood.has(node.id)) return false;
  return true;
}

function isLinkVisible(link) {
  if (link.hidden) return false;
  if (!state.activeRelationGroups.has(relationGroup(link.relation))) return false;
  const source = nodeById.get(objectId(link.source));
  const target = nodeById.get(objectId(link.target));
  return Boolean(source && target && isNodeVisible(source) && isNodeVisible(target));
}

function makeNodeLabel(node) {
  const selected = state.selectedNode?.id === node.id;
  const shouldShow = state.labelsMode === 'all' || selected || (state.labelsMode === 'major' && ['root', 'branch', 'subfield'].includes(node.kind));
  if (!shouldShow) return null;
  const sprite = new SpriteText(node.name);
  sprite.color = selected ? '#ffffff' : node.kind === 'root' ? '#ffffff' : node.color || '#e2e8f0';
  sprite.textHeight = node.kind === 'root' ? 10 : node.kind === 'branch' ? 7.2 : node.kind === 'subfield' ? 4.4 : 3.6;
  sprite.backgroundColor = 'rgba(5,8,22,0.76)';
  sprite.padding = node.kind === 'root' ? 4 : 2.5;
  sprite.borderRadius = 4;
  sprite.position.y = node.kind === 'root' ? 19 : node.kind === 'branch' ? 13 : node.kind === 'subfield' ? 8 : 6;
  sprite.material.depthWrite = false;
  sprite.renderOrder = 10;
  return sprite;
}

function nodeTooltip(node) {
  return `<b>${escapeHtml(node.name)}</b><br><span class="tooltip-en">${escapeHtml(node.nameOther || node.nameAlt || '')}</span><span class="tooltip-meta">${escapeHtml(node.kindLabel || node.kind)} · ${escapeHtml(node.branchName || t('branchFallback'))}${node.section ? ` · ${escapeHtml(node.section)}` : ''}</span>`;
}

function linkTooltip(link) {
  return `<b>${escapeHtml(link.sourceName)}</b>${link.directed ? ' → ' : ' ↔ '}<b>${escapeHtml(link.targetName)}</b><span class="tooltip-meta">${escapeHtml(link.label || link.relation)}</span>`;
}

function selectNode(node, { focus = false } = {}) {
  if (!node) return;
  state.selectedNode = node;
  state.selectedLink = null;
  detailPanel.classList.remove('closed');
  renderNodeDetail(node);
  updateSelectionControls();
  refreshGraphStyle(true);
  if (focus) focusNode(node);
}

function selectLink(link) {
  if (!link) return;
  state.selectedLink = link;
  state.selectedNode = null;
  detailPanel.classList.remove('closed');
  renderLinkDetail(link);
  updateSelectionControls();
  refreshGraphStyle(true);
  focusLink(link);
}

function renderNodeDetail(node) {
  const incident = (adjacency.linksByNode.get(node.id) || []).filter((link) => isLinkVisible(link));
  const uniqueNeighbors = new Set(incident.map((link) => objectId(link.source) === node.id ? objectId(link.target) : objectId(link.source)));
  const prerequisiteNodes = incident.filter((link) => link.relation === 'prerequisite' && objectId(link.target) === node.id).map((link) => nodeById.get(objectId(link.source))).filter(Boolean);
  const downstreamNodes = incident.filter((link) => link.relation === 'prerequisite' && objectId(link.source) === node.id).map((link) => nodeById.get(objectId(link.target))).filter(Boolean);

  detailEyebrow.textContent = node.kindLabel || node.kind;
  detailTitle.textContent = node.name;
  const groups = groupIncidentRelations(node, incident);
  const relationHtml = [...groups.entries()].sort((a, b) => b[1].length - a[1].length).map(([label, entries]) => {
    const color = relationColor(entries[0].link.relation);
    const chips = entries.slice(0, 14).map(({ neighbor, link }) => `<button class="neighbor-chip" style="--chip-color:${neighbor.color || '#67e8f9'}" data-focus-node="${escapeAttr(neighbor.id)}" title="${escapeAttr(link.note || link.label)}">${escapeHtml(neighbor.name)}</button>`).join('');
    const extra = entries.length > 14 ? `<span class="badge">${escapeHtml(t('otherCount', { count: entries.length - 14 }))}</span>` : '';
    return `<div class="relation-group"><div class="relation-group-title"><span class="relation-line" style="--relation-color:${color}"></span>${escapeHtml(label)} · ${entries.length}</div><div class="neighbor-list">${chips}${extra}</div></div>`;
  }).join('');

  const keyIdeas = (node.keyIdeas || []).map((item) => `<li>${escapeHtml(item)}</li>`).join('');
  const questions = (node.questions || []).map((q) => `<li>${escapeHtml(q)}</li>`).join('');
  const objects = (node.objects || []).map((item) => `<span class="badge">${escapeHtml(item)}</span>`).join('');
  const outline = (node.outline || []).map((item) => {
    const title = language === 'cn' ? (item.title_cn || item.title_en) : (item.title_en || item.title_cn);
    return `<li>${escapeHtml(`${item.number || ''} ${title || ''}`.trim())}${item.pdf_page ? `<span class="outline-page">PDF p.${item.pdf_page}</span>` : ''}</li>`;
  }).join('');
  const prereqHtml = prerequisiteNodes.length ? prerequisiteNodes.map((item) => nodeChip(item)).join('') : `<span class="hint">${escapeHtml(t('noPrereq'))}</span>`;
  const downstreamHtml = downstreamNodes.length ? downstreamNodes.slice(0, 14).map((item) => nodeChip(item)).join('') : `<span class="hint">${escapeHtml(t('noDownstream'))}</span>`;
  const entryHtml = stripEntryHeading(node.contentHtml || '');

  detailContent.innerHTML = `
    <div class="node-title-block" style="--node-color:${node.color || '#67e8f9'}">
      <div class="badge-row">
        <span class="badge">${escapeHtml(node.kindLabel || node.kind)}</span>
        ${node.branchName ? `<span class="badge branch-badge">${escapeHtml(node.branchName)}</span>` : ''}
        ${node.status ? `<span class="badge">${escapeHtml(node.status)}</span>` : ''}
      </div>
      <h1 class="node-name">${escapeHtml(node.name)}</h1>
      <div class="node-name-en">${escapeHtml(node.nameOther || node.nameAlt || '')}</div>
      <p class="node-summary">${escapeHtml(node.summary || '')}</p>
      <div class="detail-actions">
        <button class="primary-btn" data-action="focus-selected">${escapeHtml(t('focusNode'))}</button>
        <button class="secondary-btn" data-action="neighborhood-1">${escapeHtml(t('oneHop'))}</button>
        <button class="secondary-btn" data-action="neighborhood-2">${escapeHtml(t('twoHop'))}</button>
        ${node.fx != null && !['root', 'branch'].includes(node.kind) ? `<button class="secondary-btn" data-action="release-selected">${escapeHtml(t('releasePosition'))}</button>` : ''}
        ${node.contentPath ? `<a class="secondary-btn" href="${escapeAttr(node.contentPath)}" target="_blank" rel="noreferrer">${escapeHtml(t('openMarkdown'))}</a>` : ''}
      </div>
    </div>
    ${node.intuition ? `<section class="detail-section"><h3>${escapeHtml(t('intuition'))}</h3><p>${escapeHtml(node.intuition)}</p></section>` : ''}
    ${objects ? `<section class="detail-section"><h3>${escapeHtml(t('objects'))}</h3><div class="badge-row">${objects}</div></section>` : ''}
    ${keyIdeas ? `<section class="detail-section"><h3>${escapeHtml(t('keyIdeas'))}</h3><ul>${keyIdeas}</ul></section>` : ''}
    ${questions ? `<section class="detail-section"><h3>${escapeHtml(t('coreQuestions'))}</h3><ul>${questions}</ul></section>` : ''}
    ${outline ? `<section class="detail-section"><h3>${escapeHtml(t('outline'))}</h3><ul class="outline-list">${outline}</ul></section>` : ''}
    ${(node.sourceSynopsisEn || node.sourceExcerptEn) && language === 'cn' ? `<section class="detail-section"><h3>${escapeHtml(t('sourceSynopsis'))}</h3><p>${escapeHtml(node.sourceSynopsisEn || node.sourceExcerptEn)}</p></section>` : ''}
    <section class="detail-section"><h3>${escapeHtml(t('mapCoordinates'))}</h3><div class="info-grid">
      <div class="info-cell"><span class="info-label">${escapeHtml(t('directRelations'))}</span><span class="info-value">${incident.length}</span></div>
      <div class="info-cell"><span class="info-label">${escapeHtml(t('adjacentNodes'))}</span><span class="info-value">${uniqueNeighbors.size}</span></div>
      <div class="info-cell"><span class="info-label">${escapeHtml(t('sourceEntry'))}</span><span class="info-value">${escapeHtml(node.section || t('sourceData'))}</span></div>
      <div class="info-cell"><span class="info-label">${escapeHtml(t('bookPage'))}</span><span class="info-value">${node.bookPage ?? '—'}</span></div>
      ${node.pdfPage ? `<div class="info-cell"><span class="info-label">${escapeHtml(t('pdfPage'))}</span><span class="info-value">${node.pdfPage}</span></div>` : ''}
      ${node.mathContentVersion ? `<div class="info-cell"><span class="info-label">${escapeHtml(t('definitionsCount'))}</span><span class="info-value">${node.definitionCount || 0}</span></div><div class="info-cell"><span class="info-label">${escapeHtml(t('theoryCount'))}</span><span class="info-value">${node.theoryStatementCount || 0}</span></div><div class="info-cell"><span class="info-label">${escapeHtml(t('formulaCount'))}</span><span class="info-value">${node.formulaCount || 0}</span></div><div class="info-cell"><span class="info-label">${escapeHtml(t('referenceCount'))}</span><span class="info-value">${node.expandedReferenceCount || 0}</span></div>` : ''}
    </div></section>
    ${entryHtml ? `<section class="detail-section knowledge-card-section"><h3>${escapeHtml(t('fullEntry'))}</h3><div class="entry-content">${entryHtml}</div></section>` : ''}
    <section class="detail-section"><h3>${escapeHtml(t('directPrereq'))}</h3><div class="neighbor-list">${prereqHtml}</div></section>
    <section class="detail-section"><h3>${escapeHtml(t('downstream'))}</h3><div class="neighbor-list">${downstreamHtml}</div></section>
    <section class="detail-section"><h3>${escapeHtml(t('allRelations'))}</h3>${relationHtml || `<p>${escapeHtml(t('noVisibleRelations'))}</p>`}</section>`;
  renderMath(detailContent);
}

function renderLinkDetail(link) {
  const source = nodeById.get(objectId(link.source));
  const target = nodeById.get(objectId(link.target));
  if (!source || !target) return;
  const color = relationColor(link.relation);
  const crossBranch = source.branch && target.branch && source.branch !== target.branch;
  detailEyebrow.textContent = t('relationship');
  detailTitle.textContent = link.label || link.relation;
  const evidenceHtml = (link.evidenceEn || []).slice(0, 8).map((item) => `<li>${escapeHtml(item)}</li>`).join('');
  const evidencePages = (link.pdfPages || []).join(', ');
  detailContent.innerHTML = `
    <div class="node-title-block" style="--relation-color:${color}">
      <div class="badge-row"><span class="badge">${escapeHtml(link.label || link.relation)}</span><span class="badge">${escapeHtml(link.directed ? t('directed') : t('bidirectional'))}</span>${crossBranch ? `<span class="badge">${escapeHtml(t('crossBranch'))}</span>` : ''}</div>
      <h1 class="node-name">${escapeHtml(source.name)} ${link.directed ? '→' : '↔'} ${escapeHtml(target.name)}</h1>
      <div class="node-name-en">${escapeHtml(source.nameOther || source.nameAlt || '')} · ${escapeHtml(target.nameOther || target.nameAlt || '')}</div>
    </div>
    <div class="link-card" style="--relation-color:${color}">
      ${endpointCard(source)}<div class="link-arrow">${link.directed ? '→' : '↔'}</div>${endpointCard(target)}
    </div>
    <section class="detail-section"><h3>${escapeHtml(t('whyConnected'))}</h3><div class="relation-explanation" style="--relation-color:${color}">${escapeHtml(link.note || `${source.name} — ${target.name}`)}</div></section>
    ${(evidenceHtml || evidencePages) ? `<section class="detail-section"><h3>${escapeHtml(t('evidence'))}</h3>${evidenceHtml ? `<ul class="evidence-list">${evidenceHtml}</ul>` : ''}${evidencePages ? `<p class="evidence-pages"><strong>${escapeHtml(t('evidencePages'))}:</strong> ${escapeHtml(evidencePages)}</p>` : ''}</section>` : ''}
    <section class="detail-section"><h3>${escapeHtml(t('direction'))}</h3><p>${link.directed ? escapeHtml(t('directionText', { source: source.name, target: target.name })) : escapeHtml(t('symmetricText'))}</p></section>
    <section class="detail-section"><h3>${escapeHtml(t('endpointsSource'))}</h3><div class="info-grid">
      <div class="info-cell"><span class="info-label">${escapeHtml(source.name)}</span><span class="info-value">${escapeHtml(source.section || t('sourceData'))}${source.bookPage ? ` · p.${source.bookPage}` : ''}</span></div>
      <div class="info-cell"><span class="info-label">${escapeHtml(target.name)}</span><span class="info-value">${escapeHtml(target.section || t('sourceData'))}${target.bookPage ? ` · p.${target.bookPage}` : ''}</span></div>
    </div></section>
    <div class="detail-actions"><button class="primary-btn" data-focus-node="${escapeAttr(source.id)}">${escapeHtml(t('viewSource'))}</button><button class="secondary-btn" data-focus-node="${escapeAttr(target.id)}">${escapeHtml(t('viewTarget'))}</button></div>`;
  renderMath(detailContent);
}


function renderMath(root) {
  if (!root) return;
  root.querySelectorAll('.math-inline, .math-display').forEach((element) => {
    const expression = element.dataset.math || element.textContent || '';
    try {
      katex.render(expression, element, {
        displayMode: element.classList.contains('math-display'),
        // Native MathML keeps the production bundle self-contained without
        // redistributing KaTeX's optional font assets. Current Edge/Chrome on
        // Windows 11 render this output directly with system math fonts.
        output: 'mathml',
        throwOnError: false,
        strict: 'ignore',
        trust: false,
      });
    } catch {
      element.classList.add('math-error');
    }
  });
}

function endpointCard(node) {
  return `<button class="endpoint-card" style="--endpoint-color:${node.color || '#67e8f9'}" data-focus-node="${escapeAttr(node.id)}"><span class="endpoint-name">${escapeHtml(node.name)}</span><span class="endpoint-branch">${escapeHtml(node.branchName || node.kindLabel || node.kind)}</span></button>`;
}

function nodeChip(node) {
  return `<button class="neighbor-chip" style="--chip-color:${node.color || '#67e8f9'}" data-focus-node="${escapeAttr(node.id)}">${escapeHtml(node.name)}</button>`;
}

function groupIncidentRelations(node, incident) {
  const groups = new Map();
  for (const link of incident) {
    const neighborId = objectId(link.source) === node.id ? objectId(link.target) : objectId(link.source);
    const neighbor = nodeById.get(neighborId);
    if (!neighbor) continue;
    const direction = objectId(link.source) === node.id ? t('relationOutgoing') : t('relationIncoming');
    const label = link.directed ? `${link.label} · ${direction}` : link.label;
    if (!groups.has(label)) groups.set(label, []);
    groups.get(label).push({ neighbor, link });
  }
  return groups;
}

function focusNode(node, duration = 850) {
  if (!node || !Number.isFinite(node.x)) return;
  const distance = node.kind === 'root' ? 145 : node.kind === 'branch' ? 125 : node.kind === 'subfield' ? 100 : 82;
  const len = Math.hypot(node.x, node.y, node.z);
  const newPos = len < 1 ? { x: distance, y: distance * 0.35, z: distance } : { x: node.x * (1 + distance / len), y: node.y * (1 + distance / len), z: node.z * (1 + distance / len) };
  Graph.cameraPosition(newPos, { x: node.x, y: node.y, z: node.z }, duration);
}

function focusLink(link) {
  const source = nodeById.get(objectId(link.source));
  const target = nodeById.get(objectId(link.target));
  if (!source || !target || !Number.isFinite(source.x) || !Number.isFinite(target.x)) return;
  const midpoint = { x: (source.x + target.x) / 2, y: (source.y + target.y) / 2, z: (source.z + target.z) / 2 };
  const current = Graph.cameraPosition();
  const direction = normalizeVec({ x: current.x - midpoint.x, y: current.y - midpoint.y, z: current.z - midpoint.z });
  const span = Math.hypot(source.x - target.x, source.y - target.y, source.z - target.z);
  const distance = Math.max(72, span * 1.25);
  Graph.cameraPosition({ x: midpoint.x + direction.x * distance, y: midpoint.y + direction.y * distance, z: midpoint.z + direction.z * distance }, midpoint, 850);
}

function showNeighborhood(depth) {
  const node = state.selectedNode;
  if (!node) { showToast(t('selectFirst')); return; }
  const selected = bfsNeighborhood(node.id, depth);
  for (const id of [...selected]) {
    const item = nodeById.get(id);
    if (item?.branch) selected.add(`branch-${item.branch}`);
  }
  selected.add('root-mathematics');
  state.neighborhood = selected;
  state.neighborhoodDepth = depth;
  refreshGraphStyle(true);
  updateSelectionControls();
  setTimeout(() => fitVisibleGraph(850), 100);
  showToast(t('neighborhoodToast', { name: node.name, depth }));
}

function clearNeighborhood() {
  state.neighborhood = null;
  state.neighborhoodDepth = 0;
  refreshGraphStyle(true);
  updateSelectionControls();
  setTimeout(() => fitVisibleGraph(900), 80);
}

function bfsNeighborhood(startId, depth) {
  const visited = new Set([startId]);
  let frontier = new Set([startId]);
  for (let level = 0; level < depth; level += 1) {
    const next = new Set();
    for (const id of frontier) {
      for (const link of adjacency.linksByNode.get(id) || []) {
        if (!isLinkVisibleIgnoringNeighborhood(link) || link.relation === 'contains') continue;
        const other = objectId(link.source) === id ? objectId(link.target) : objectId(link.source);
        if (!visited.has(other)) { visited.add(other); next.add(other); }
      }
    }
    frontier = next;
  }
  return visited;
}

function isLinkVisibleIgnoringNeighborhood(link) {
  if (link.hidden || !state.activeRelationGroups.has(relationGroup(link.relation))) return false;
  const source = nodeById.get(objectId(link.source));
  const target = nodeById.get(objectId(link.target));
  if (!source || !target) return false;
  if (source.branch && !state.activeBranches.has(source.branch)) return false;
  if (target.branch && !state.activeBranches.has(target.branch)) return false;
  const sg = kindGroup(source.kind); const tg = kindGroup(target.kind);
  if (sg && !state.activeKindGroups.has(sg)) return false;
  if (tg && !state.activeKindGroups.has(tg)) return false;
  return true;
}

function releaseNode(node) {
  if (!node || ['root', 'branch'].includes(node.kind)) return;
  node.fx = null; node.fy = null; node.fz = null;
  Graph.d3ReheatSimulation();
  showToast(t('releasedToast', { name: node.name }));
  if (state.selectedNode?.id === node.id) renderNodeDetail(node);
}

function fitVisibleGraph(duration = 900) {
  Graph.zoomToFit(duration, 84, (node) => isNodeVisible(node));
}

function refreshGraphStyle(rebuildLabels = false) {
  Graph.nodeColor(nodeColor).linkColor(linkColor).linkWidth(linkWidth).linkDirectionalArrowLength(linkArrowLength).linkDirectionalParticles(linkParticles).nodeVisibility(isNodeVisible).linkVisibility(isLinkVisible);
  if (rebuildLabels) Graph.nodeThreeObject(makeNodeLabel);
  Graph.refresh();
  updateVisibleStats();
}

function updateVisibleStats() {
  const visibleNodes = data.nodes.filter(isNodeVisible).length;
  const visibleLinks = data.links.filter(isLinkVisible).length;
  visibleStatsEl.textContent = t('visibleStats', { nodes: visibleNodes, links: visibleLinks });
}

function updateSelectionControls() {
  const hasNode = Boolean(state.selectedNode);
  for (const id of ['neighborhood-one', 'neighborhood-two', 'focus-selection']) document.getElementById(id).disabled = !hasNode;
  document.getElementById('clear-neighborhood').disabled = !state.neighborhood;
}

function renderBranchFilters() {
  const counts = new Map(branchKeys.map((key) => [key, rawData.nodes.filter((node) => node.branch === key).length]));
  branchFiltersEl.innerHTML = branchKeys.map((key) => {
    const branch = branchMeta[key];
    return `<label class="branch-filter" style="--branch-color:${branch.color}"><input type="checkbox" data-branch="${escapeAttr(key)}" checked><span class="branch-color"></span><span class="branch-name">${escapeHtml(branch.name)}</span><span class="branch-count">${counts.get(key)}</span></label>`;
  }).join('');
}

function renderKindFilters() {
  kindFiltersEl.innerHTML = Object.entries(KIND_GROUPS).map(([key, group]) => {
    const count = data.nodes.filter((node) => group.kinds.has(node.kind)).length;
    return `<label class="kind-filter"><input type="checkbox" data-kind-group="${escapeAttr(key)}" ${state.activeKindGroups.has(key) ? 'checked' : ''}><span>${escapeHtml(group.label)} <small>${count}</small></span></label>`;
  }).join('');
}

function renderRelationFilters() {
  relationFiltersEl.innerHTML = Object.entries(RELATION_GROUPS).map(([key, group]) => `<label class="kind-filter"><input type="checkbox" data-relation-group="${escapeAttr(key)}" ${state.activeRelationGroups.has(key) ? 'checked' : ''}><span>${escapeHtml(group.label)}</span></label>`).join('');
}

function renderLegend() {
  const items = [['prerequisite', t('legendPrereq')], ['studies', t('legendStudy')], ['duality', t('legendBridge')], ['theorem_about', t('legendResult')], ['cross_reference', t('legendSource')]];
  legendEl.innerHTML = `<span class="legend-title">${escapeHtml(t('legendTitle'))}</span>${items.map(([type, label]) => `<span class="legend-item"><span class="legend-swatch" style="--legend-color:${relationColor(type)}"></span>${escapeHtml(label)}</span>`).join('')}`;
}

function handleSearch(query) {
  const q = normalizeSearch(query);
  state.searchCursor = -1;
  if (!q) { state.searchMatches = []; searchResultsEl.hidden = true; searchResultsEl.innerHTML = ''; return; }
  const terms = q.split(/\s+/).filter(Boolean);
  const matches = searchableNodes.map(({ node, searchText }) => ({ node, score: searchScore(node, searchText, terms, q) })).filter((item) => item.score > 0).sort((a, b) => b.score - a.score || a.node.name.localeCompare(b.node.name, language === 'cn' ? 'zh-CN' : 'en')).slice(0, 14).map((item) => item.node);
  state.searchMatches = matches;
  searchResultsEl.innerHTML = matches.length ? matches.map((node, index) => `<button class="search-result" data-search-index="${index}" data-focus-node="${escapeAttr(node.id)}"><span class="result-dot" style="color:${node.color || '#67e8f9'};background:${node.color || '#67e8f9'}"></span><span class="result-main"><span class="result-name">${highlightText(node.name, query)}</span><span class="result-en">${highlightText(node.nameOther || node.nameAlt || '', query)}</span></span><span class="result-section">${escapeHtml(node.section || node.kindLabel || '')}</span></button>`).join('') : `<div class="hint" style="padding:12px">${escapeHtml(t('noMatches'))}</div>`;
  searchResultsEl.hidden = false;
}

function focusSearchNode(node) {
  if (!node) return;
  if (node.branch) state.activeBranches.add(node.branch);
  const group = kindGroup(node.kind);
  if (group) state.activeKindGroups.add(group);
  syncFilterCheckboxes();
  state.neighborhood = null;
  state.neighborhoodDepth = 0;
  selectNode(node, { focus: true });
  searchInput.value = '';
  searchResultsEl.hidden = true;
  refreshGraphStyle(true);
}

function searchScore(node, searchText, terms, fullQuery) {
  let score = 0;
  const name = normalizeSearch(node.name);
  const alt = normalizeSearch(node.nameOther || node.nameAlt || '');
  const section = normalizeSearch(node.section || '');
  if (name === fullQuery || alt === fullQuery || section === fullQuery) score += 100;
  if (name.startsWith(fullQuery)) score += 60;
  if (alt.startsWith(fullQuery)) score += 45;
  if (name.includes(fullQuery)) score += 35;
  if (alt.includes(fullQuery)) score += 25;
  if (section.includes(fullQuery)) score += 35;
  for (const term of terms) {
    if (!searchText.includes(term)) return 0;
    score += name.includes(term) ? 14 : alt.includes(term) ? 10 : 4;
  }
  if (node.kind === 'subfield' || node.kind === 'core') score += 2;
  return score;
}

function exportGraphJson() {
  const exportData = {
    meta: data.meta,
    nodes: data.nodes.map((node) => {
      const clean = { ...node };
      for (const key of ['x', 'y', 'z', 'vx', 'vy', 'vz', 'fx', 'fy', 'fz', '_clusterTarget', '__threeObj', 'index']) delete clean[key];
      return clean;
    }),
    links: data.links.map((link) => ({ ...link, source: objectId(link.source), target: objectId(link.target), __lineObj: undefined, index: undefined })),
  };
  const blob = new Blob([JSON.stringify(exportData, null, 2)], { type: 'application/json;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement('a');
  anchor.href = url;
  anchor.download = `math-universe-${language}-${data.meta.version || 'data'}.json`;
  anchor.click();
  URL.revokeObjectURL(url);
  showToast(t('exportedToast'));
}

function syncFilterCheckboxes() {
  branchFiltersEl.querySelectorAll('[data-branch]').forEach((input) => { input.checked = state.activeBranches.has(input.dataset.branch); });
  kindFiltersEl.querySelectorAll('[data-kind-group]').forEach((input) => { input.checked = state.activeKindGroups.has(input.dataset.kindGroup); });
  relationFiltersEl.querySelectorAll('[data-relation-group]').forEach((input) => { input.checked = state.activeRelationGroups.has(input.dataset.relationGroup); });
}

function showToast(message) {
  toastEl.textContent = message;
  toastEl.classList.add('show');
  clearTimeout(showToast.timer);
  showToast.timer = setTimeout(() => toastEl.classList.remove('show'), 2300);
}

function cycleLabels() {
  const order = ['major', 'all', 'none'];
  const labels = { major: t('labelsMajor'), all: t('labelsAll'), none: t('labelsNone') };
  state.labelsMode = order[(order.indexOf(state.labelsMode) + 1) % order.length];
  document.getElementById('cycle-labels').textContent = labels[state.labelsMode];
  refreshGraphStyle(true);
}

function toggleAutoRotate() {
  state.autoRotate = !state.autoRotate;
  Graph.controls().autoRotate = state.autoRotate;
  Graph.controls().update();
  document.getElementById('toggle-rotate').classList.toggle('active', state.autoRotate);
}

function buildAdjacency(graphData) {
  const linksByNode = new Map(graphData.nodes.map((node) => [node.id, []]));
  const neighborIds = new Map(graphData.nodes.map((node) => [node.id, new Set()]));
  for (const link of graphData.links) {
    const source = objectId(link.source); const target = objectId(link.target);
    linksByNode.get(source)?.push(link); linksByNode.get(target)?.push(link);
    if (!link.hidden) { neighborIds.get(source)?.add(target); neighborIds.get(target)?.add(source); }
  }
  return { linksByNode, neighborIds };
}

function buildSearchIndex(nodes) {
  return nodes.map((node) => ({ node, searchText: normalizeSearch([node.name, node.nameOther, node.nameAlt, node.section, node.summary, node.branchName, ...(node.keywords || [])].filter(Boolean).join(' ')) }));
}

function isIncident(link, nodeId) { return objectId(link.source) === nodeId || objectId(link.target) === nodeId; }
function endpointKind(value) { return typeof value === 'object' && value !== null ? value.kind : nodeById.get(value)?.kind; }
function objectId(value) { return typeof value === 'object' && value !== null ? value.id : value; }
function relationColor(relation) { return RELATION_COLORS[relation] || '#94a3b8'; }

function createBranchCenters(keys, radius) {
  const centers = {};
  const goldenAngle = Math.PI * (3 - Math.sqrt(5));
  keys.forEach((key, index) => {
    const y = keys.length === 1 ? 0 : 1 - (index / (keys.length - 1)) * 2;
    const planar = Math.sqrt(Math.max(0, 1 - y * y));
    const theta = goldenAngle * index;
    centers[key] = { x: Math.cos(theta) * planar * radius, y: y * radius, z: Math.sin(theta) * planar * radius };
  });
  return centers;
}

function deterministicVector(key, radius) {
  const random = mulberry32(hashString(key));
  const theta = random() * Math.PI * 2;
  const u = random() * 2 - 1;
  const planar = Math.sqrt(Math.max(0, 1 - u * u));
  const scale = radius * (0.55 + random() * 0.45);
  return { x: Math.cos(theta) * planar * scale, y: u * scale, z: Math.sin(theta) * planar * scale };
}

function addVec(a, b) { return { x: a.x + b.x, y: a.y + b.y, z: a.z + b.z }; }
function normalizeVec(v) { const length = Math.hypot(v.x, v.y, v.z) || 1; return { x: v.x / length, y: v.y / length, z: v.z / length }; }
function hashString(value) { let hash = 2166136261; for (let i = 0; i < value.length; i += 1) { hash ^= value.charCodeAt(i); hash = Math.imul(hash, 16777619); } return hash >>> 0; }
function mulberry32(seed) { return function random() { let t0 = (seed += 0x6d2b79f5); t0 = Math.imul(t0 ^ (t0 >>> 15), t0 | 1); t0 ^= t0 + Math.imul(t0 ^ (t0 >>> 7), t0 | 61); return ((t0 ^ (t0 >>> 14)) >>> 0) / 4294967296; }; }
function blendColor(base, target, amount) { try { const a = new THREE.Color(base); a.lerp(new THREE.Color(target), amount); return `#${a.getHexString()}`; } catch { return base; } }
function normalizeSearch(value) { return String(value || '').normalize('NFKC').toLowerCase().replace(/[–—−]/g, '-').replace(/\s+/g, ' ').trim(); }
function highlightText(value, query) { const input = String(value || ''); const q = String(query || '').trim(); if (!q) return escapeHtml(input); const index = input.toLowerCase().indexOf(q.toLowerCase()); if (index < 0) return escapeHtml(input); return `${escapeHtml(input.slice(0, index))}<mark>${escapeHtml(input.slice(index, index + q.length))}</mark>${escapeHtml(input.slice(index + q.length))}`; }
function stripEntryHeading(value) {
  return String(value || '').replace(/^<h1>[\s\S]*?<\/h1>\s*(?:<blockquote>[\s\S]*?<\/blockquote>\s*)?/, '');
}
function escapeHtml(value) { return String(value ?? '').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;').replaceAll("'", '&#039;'); }
function escapeAttr(value) { return escapeHtml(value); }

branchFiltersEl.addEventListener('change', (event) => {
  const input = event.target.closest('[data-branch]'); if (!input) return;
  if (input.checked) state.activeBranches.add(input.dataset.branch); else state.activeBranches.delete(input.dataset.branch);
  state.neighborhood = null; refreshGraphStyle(true); updateSelectionControls();
});
kindFiltersEl.addEventListener('change', (event) => {
  const input = event.target.closest('[data-kind-group]'); if (!input) return;
  if (input.checked) state.activeKindGroups.add(input.dataset.kindGroup); else state.activeKindGroups.delete(input.dataset.kindGroup);
  state.neighborhood = null; refreshGraphStyle(true); updateSelectionControls();
});
relationFiltersEl.addEventListener('change', (event) => {
  const input = event.target.closest('[data-relation-group]'); if (!input) return;
  if (input.checked) state.activeRelationGroups.add(input.dataset.relationGroup); else state.activeRelationGroups.delete(input.dataset.relationGroup);
  state.neighborhood = null; refreshGraphStyle(false); updateSelectionControls();
});

document.getElementById('branches-all').addEventListener('click', () => { state.activeBranches = new Set(branchKeys); syncFilterCheckboxes(); refreshGraphStyle(true); });
document.getElementById('branches-none').addEventListener('click', () => { state.activeBranches.clear(); syncFilterCheckboxes(); refreshGraphStyle(true); });
document.getElementById('toggle-filters').addEventListener('click', () => filtersPanel.classList.toggle('closed'));
document.getElementById('close-filters').addEventListener('click', () => filtersPanel.classList.add('closed'));
document.getElementById('close-detail').addEventListener('click', () => detailPanel.classList.add('closed'));
document.getElementById('reset-view').addEventListener('click', () => fitVisibleGraph(950));
document.getElementById('toggle-rotate').addEventListener('click', toggleAutoRotate);
document.getElementById('cycle-labels').addEventListener('click', cycleLabels);
document.getElementById('export-json').addEventListener('click', exportGraphJson);
document.getElementById('switch-language').addEventListener('click', () => {
  const nextLanguage = language === 'cn' ? 'en' : 'cn';
  const url = new URL(window.location.href);
  url.searchParams.set('lang', nextLanguage);
  window.location.assign(url.toString());
});
document.getElementById('open-help').addEventListener('click', () => helpDialog.showModal());
document.getElementById('neighborhood-one').addEventListener('click', () => showNeighborhood(1));
document.getElementById('neighborhood-two').addEventListener('click', () => showNeighborhood(2));
document.getElementById('clear-neighborhood').addEventListener('click', clearNeighborhood);
document.getElementById('focus-selection').addEventListener('click', () => state.selectedNode && focusNode(state.selectedNode));

searchInput.addEventListener('input', (event) => handleSearch(event.target.value));
searchInput.addEventListener('focus', () => { if (searchInput.value.trim()) handleSearch(searchInput.value); });
searchInput.addEventListener('keydown', (event) => {
  if (event.key === 'ArrowDown') { event.preventDefault(); if (!state.searchMatches.length) return; state.searchCursor = (state.searchCursor + 1) % state.searchMatches.length; updateSearchCursor(); }
  else if (event.key === 'ArrowUp') { event.preventDefault(); if (!state.searchMatches.length) return; state.searchCursor = (state.searchCursor - 1 + state.searchMatches.length) % state.searchMatches.length; updateSearchCursor(); }
  else if (event.key === 'Enter') { event.preventDefault(); const node = state.searchMatches[state.searchCursor >= 0 ? state.searchCursor : 0]; if (node) focusSearchNode(node); }
  else if (event.key === 'Escape') { searchResultsEl.hidden = true; searchInput.blur(); }
});

function updateSearchCursor() {
  searchResultsEl.querySelectorAll('.search-result').forEach((element, index) => { element.classList.toggle('active', index === state.searchCursor); if (index === state.searchCursor) element.scrollIntoView({ block: 'nearest' }); });
}

document.addEventListener('click', (event) => {
  const focusButton = event.target.closest('[data-focus-node]');
  if (focusButton) { const node = nodeById.get(focusButton.dataset.focusNode); if (node) focusSearchNode(node); return; }
  const actionButton = event.target.closest('[data-action]');
  if (actionButton) {
    if (actionButton.dataset.action === 'focus-selected' && state.selectedNode) focusNode(state.selectedNode);
    else if (actionButton.dataset.action === 'neighborhood-1') showNeighborhood(1);
    else if (actionButton.dataset.action === 'neighborhood-2') showNeighborhood(2);
    else if (actionButton.dataset.action === 'release-selected' && state.selectedNode) releaseNode(state.selectedNode);
    return;
  }
  if (!event.target.closest('.search-wrap')) searchResultsEl.hidden = true;
});

window.addEventListener('keydown', (event) => {
  if (event.key === '/' && document.activeElement !== searchInput) { event.preventDefault(); searchInput.focus(); }
  if (event.key === 'Escape' && helpDialog.open) helpDialog.close();
});
window.addEventListener('resize', () => { Graph.width(window.innerWidth); Graph.height(window.innerHeight); });

window.__MATH_UNIVERSE__ = {
  Graph, data, state, language,
  focusNodeById(id) { const node = nodeById.get(id); if (node) focusSearchNode(node); },
  selectLinkById(id) { const link = linkById.get(id); if (link) selectLink(link); },
  stats() { return { nodes: data.nodes.length, links: data.links.length, visibleNodes: data.nodes.filter(isNodeVisible).length, visibleLinks: data.links.filter(isLinkVisible).length }; },
};
