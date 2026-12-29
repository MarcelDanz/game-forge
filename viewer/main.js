import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

// The folder with index.json and the run folders. "?data=test/data" selects the test data.
const dataUrl = new URL((new URLSearchParams(location.search).get('data') ?? '../benchmark/runs') + '/', location.href);

// Keys of run.json and their labels. See README.md.
const RUN_FIELDS = {
  suite_commit: 'Suite commit', inputs: 'Inputs', template: 'Template', models: 'Models',
  effort: 'Effort', time: 'Time', tokens: 'Tokens', tool_versions: 'Tool versions',
  fix_loops: 'Fix loops', attempts: 'Attempts', manual_help: 'Manual help',
};
const NONE = 'not available';

const $ = (id) => document.getElementById(id);
const loader = new GLTFLoader();
let props = {};
let selected = 'idle-loop';
let shownProp = ''; // The empty value shows the character.

// One camera for the two sides: this links the views.
const camera = new THREE.PerspectiveCamera(30, 1, 0.05, 100);
camera.position.set(0, 1, 4.5);
const controls = new OrbitControls(camera, $('views'));
controls.target.set(0, 0.85, 0);
controls.update();
$('turntable').onchange = (e) => { controls.autoRotate = e.target.checked; };

function element(tag, parent, text = '') {
  const node = parent.appendChild(document.createElement(tag));
  node.textContent = text;
  return node;
}

// Returns null if the file does not exist.
async function getJson(url) {
  const response = await fetch(url, { cache: 'no-cache' });
  if (response.status === 404) return null;
  if (!response.ok) throw new Error(`${response.status} for ${url}`);
  return response.json();
}

// White ambient light has no direction, thus it must give no reflection.
// Without this change, three.js adds a gray veil to dark colors and shows metal as bright.
function removeAmbientReflection(shader) {
  shader.fragmentShader = shader.fragmentShader.replace('#include <lights_fragment_end>', `
    #if defined( RE_IndirectSpecular )
      radiance = vec3( 0.0 );
    #endif
    #include <lights_fragment_end>`);
}

async function loadGlb(url) {
  const gltf = await loader.loadAsync(url.href);
  gltf.scene.traverse((node) => {
    if (!node.isMesh) return;
    node.frustumCulled = false; // The bounds of a skinned mesh do not follow the clip.
    for (const material of [node.material].flat()) material.onBeforeCompile = removeAmbientReflection;
  });
  return gltf;
}

function createSide(name) {
  const select = element('select', $('heads'));
  select.ariaLabel = name;
  const view = element('div', $('views'));
  const message = element('div', view);
  message.className = 'message';
  message.role = 'status';

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(devicePixelRatio);
  renderer.toneMapping = THREE.NoToneMapping; // Base colors stay as painted.
  view.appendChild(renderer.domElement);
  new ResizeObserver(() => {
    const { clientWidth: width, clientHeight: height } = view;
    if (!width || !height) return; // The page is hidden until the run index is loaded.
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
  }).observe(view);

  const scene = new THREE.Scene();
  // Intensity PI shows a base color with its own value.
  scene.add(new THREE.AmbientLight(0xffffff, Math.PI));

  return { select, message, renderer, scene, model: null, alone: {}, data: null, errors: [] };
}

const isGroup = (value) => value !== null && typeof value === 'object' && !Array.isArray(value);

// Shows the data of the two runs in one table and marks the values that are different.
function showData() {
  $('run-names').replaceChildren();
  $('rows').replaceChildren();
  for (const text of ['', ...sides.map((side) => side.select.value)]) {
    element(text ? 'th' : 'td', $('run-names'), text);
  }

  const [scores, runs] = ['scores', 'run'].map((key) => sides.map((side) => side.data?.[key]));
  addTitle('Scores');
  const names = new Set(scores.flatMap((item) => Object.keys(item ?? {})));
  for (const name of names) addRow(name, scores.map((item) => item?.[name]));
  if (!names.size) addRow('All scores', [null, null]);
  addTitle('Run');
  for (const [key, label] of Object.entries(RUN_FIELDS)) addRow(label, runs.map((item) => item?.[key]));
}

function addTitle(title) {
  element('th', element('tr', $('rows')), title).colSpan = 3;
}

function addRow(label, values) {
  // An object gets one row for each key, so that each difference is visible.
  const keys = new Set(values.filter(isGroup).flatMap(Object.keys));
  if (keys.size) {
    for (const key of keys) addRow(`${label}: ${key}`, values.map((value) => (isGroup(value) ? value[key] : value)));
    return;
  }
  const texts = values.map(format);
  const row = element('tr', $('rows'));
  element('th', row, label);
  // A value that is not available is not a difference.
  row.classList.toggle('different', texts[0] !== texts[1] && !texts.includes(NONE));
  texts.forEach((text, i) => {
    const loaded = Boolean(sides[i].data);
    element('td', row, loaded ? text : '...').classList.toggle('none', !loaded || text === NONE);
  });
}

function format(value) {
  if (value === undefined || value === null || value === '') return NONE;
  if (typeof value !== 'object') return String(value);
  const lines = Object.entries(value).map(([key, item]) => {
    const text = typeof item === 'object' ? JSON.stringify(item) : String(item);
    return Array.isArray(value) ? text : `${key}: ${text}`;
  });
  return lines.join('\n') || NONE;
}

async function loadRun(side, id) {
  const token = (side.token = Symbol()); // A newer selection cancels this one.
  const url = new URL(encodeURIComponent(id) + '/', dataUrl);
  if (side.model) side.scene.remove(side.model.root);
  side.model = null;
  for (const prop of Object.values(side.alone)) side.scene.remove(prop);
  side.alone = {};
  side.errors = [];
  side.data = null;
  showData();
  side.message.textContent = 'Loading...';

  const fail = (error) => { side.errors.push(error); return null; };
  const json = (name) => getJson(new URL(name, url)).catch(() => fail(`Cannot read ${name}.`));
  const [run, scores, offsets, character, propFiles] = await Promise.all([
    json('run.json'), json('scores.json'), json('props.json'),
    loadGlb(new URL('character.glb', url)).catch(() => fail('Cannot load character.glb.')),
    Promise.all(Object.keys(props).map(async (name) => {
      const gltf = await loadGlb(new URL(name + '.glb', url)).catch(() => null);
      return [name, gltf?.scene];
    })),
  ]);
  // Each prop, as it is in its file, for the view without the character.
  const alone = Object.fromEntries(propFiles.filter(([, scene]) => scene));

  let model = null;
  if (character) {
    const root = character.scene;
    model = { root, clips: character.animations, mixer: new THREE.AnimationMixer(root), props: {} };
    for (const clip of model.clips) clip.duration ||= 1; // A pose can have a duration of 0.
    for (const [name, { hand }] of Object.entries(props)) {
      const bone = root.getObjectByName(hand);
      if (!bone) { fail(`No bone ${hand}.`); continue; }
      if (!alone[name]) continue;
      const prop = alone[name].clone(); // The copy in the hand. It gets the offset.
      prop.position.fromArray(offsets?.[name] ?? [0, 0, 0]);
      bone.add(prop);
      model.props[name] = prop;
    }
  }
  if (side.token !== token) return;

  side.data = { run, scores };
  showData();
  side.model = model;
  if (model) side.scene.add(model.root);
  side.alone = alone;
  for (const prop of Object.values(alone)) side.scene.add(prop);
  fillLists();
  play(side);
  if (shownProp) frameProp();
}

// The camera of the character view, while the views show a prop.
let characterView = null;

// Points the camera at the prop of the two sides. It keeps the view direction.
function frameProp() {
  const box = new THREE.Box3();
  for (const side of sides) {
    const prop = side.alone[shownProp];
    if (prop) box.expandByObject(prop);
  }
  if (box.isEmpty()) return;
  const sphere = box.getBoundingSphere(new THREE.Sphere());
  const halfAngle = THREE.MathUtils.degToRad(camera.fov / 2);
  const distance = 1.2 * sphere.radius / Math.sin(Math.atan(Math.tan(halfAngle) * Math.min(1, camera.aspect)));
  const direction = camera.position.clone().sub(controls.target).normalize();
  controls.target.copy(sphere.center);
  camera.position.copy(sphere.center).addScaledVector(direction, distance);
  controls.update();
}

// Shows one prop in place of the character. The empty name shows the character again.
function showProp(name) {
  shownProp = name;
  if (name) {
    characterView ??= { position: camera.position.clone(), target: controls.target.clone() };
    frameProp();
  } else if (characterView) {
    camera.position.copy(characterView.position);
    controls.target.copy(characterView.target);
    controls.update();
    characterView = null;
  }
}

// The two lists hold the clips of the two sides.
function fillLists() {
  const names = [...new Set(sides.flatMap((side) => side.model?.clips.map((clip) => clip.name) ?? []))].sort();
  if (names.length && !names.includes(selected)) selected = names[0];
  for (const [list, isPose] of [[$('clips'), false], [$('poses'), true]]) {
    // The empty entry shows that the selection is in the other list.
    const empty = new Option('-', '');
    empty.disabled = true;
    list.replaceChildren(empty, ...names.filter((name) => name.startsWith('pose_') === isPose)
      .map((name) => new Option(name.replace(/^pose_/, ''), name)));
  }
  showSelected();
}

function showSelected() {
  for (const list of [$('clips'), $('poses')]) {
    const shown = !shownProp && [...list.options].some((option) => option.value === selected);
    list.value = shown ? selected : '';
  }
  $('props').value = shownProp;
}

function play(side) {
  const messages = [...side.errors];
  const { model } = side;
  if (model) model.root.visible = !shownProp;
  for (const [name, prop] of Object.entries(side.alone)) prop.visible = name === shownProp;
  if (shownProp) {
    if (side.data && !side.alone[shownProp]) messages.push(`This run has no ${shownProp}.glb.`);
  } else if (model) {
    model.mixer.stopAllAction(); // Goes back to the rest pose.
    const clip = model.clips.find((item) => item.name === selected);
    if (clip) model.mixer.clipAction(clip).play(); // The default is a loop.
    else if (selected) messages.push(`This run has no clip "${selected}".`);
    for (const [name, { clips }] of Object.entries(props)) {
      const inClip = clips.includes(selected);
      if (model.props[name]) model.props[name].visible = inClip && Boolean(clip);
      else if (inClip) messages.push(`This run has no ${name}.glb.`);
    }
  }
  side.message.textContent = messages.join(' ');
}

for (const list of [$('clips'), $('poses')]) {
  list.onchange = () => {
    selected = list.value;
    showProp('');
    showSelected();
    sides.forEach(play);
  };
}

$('props').onchange = () => {
  showProp($('props').value);
  showSelected();
  sides.forEach(play);
};

const sides = [createSide('Left run'), createSide('Right run')];

const timer = new THREE.Timer();
sides[0].renderer.setAnimationLoop((time) => {
  timer.update(time);
  const delta = timer.getDelta();
  controls.update(delta);
  for (const side of sides) {
    side.model?.mixer.update(delta);
    side.renderer.render(side.scene, camera);
  }
});

async function start() {
  props = await getJson(new URL('props.config.json', location.href));
  const runs = (await getJson(new URL('index.json', dataUrl)))?.runs ?? [];
  if (!runs.length) {
    $('status').textContent = `No runs yet.\nThe file ${dataUrl.pathname}index.json does not exist or has no runs.\n`
      + 'To try the viewer, make the test data. See viewer/README.md.';
    return;
  }
  $('status').hidden = true;
  $('app').hidden = false;
  $('props').replaceChildren(new Option('Character', ''), ...Object.keys(props).map((name) => new Option(name.replace(/^prop_/, ''), name)));
  sides.forEach((side, i) => {
    side.select.replaceChildren(...runs.map((id) => new Option(id)));
    side.select.value = runs[Math.min(i, runs.length - 1)]; // One run: the same run on both sides.
    side.select.onchange = () => loadRun(side, side.select.value);
  });
  for (const side of sides) loadRun(side, side.select.value);
}

start().catch((error) => {
  $('status').textContent = `Error: ${error.message}`;
  console.error(error);
});
