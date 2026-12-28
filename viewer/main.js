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

function createSide() {
  const head = element('div', $('heads'));
  const select = element('select', head);
  const message = element('div', head);
  message.className = 'message';
  const view = element('div', $('views'));
  const panel = element('div', $('panels'));

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(devicePixelRatio);
  renderer.toneMapping = THREE.NoToneMapping; // Base colors stay as painted.
  view.appendChild(renderer.domElement);
  new ResizeObserver(() => {
    const { clientWidth: width, clientHeight: height } = view;
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
  }).observe(view);

  const scene = new THREE.Scene();
  // Intensity PI shows a base color with its own value.
  scene.add(new THREE.AmbientLight(0xffffff, Math.PI));

  return { select, message, panel, renderer, scene, model: null, errors: [] };
}

function table(parent, title, rows) {
  element('h3', parent, title);
  const body = element('table', parent);
  for (const [name, value] of rows) {
    const row = element('tr', body);
    element('th', row, name);
    element('td', row, format(value));
  }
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
  side.errors = [];
  side.panel.replaceChildren();
  side.message.textContent = 'Loading...';

  const fail = (error) => { side.errors.push(error); return null; };
  const json = (name) => getJson(new URL(name, url)).catch(() => fail(`Cannot read ${name}.`));
  const [run, scores, offsets, character] = await Promise.all([
    json('run.json'), json('scores.json'), json('props.json'),
    loadGlb(new URL('character.glb', url)).catch(() => fail('Cannot load character.glb.')),
  ]);

  let model = null;
  if (character) {
    const root = character.scene;
    model = { root, clips: character.animations, mixer: new THREE.AnimationMixer(root), props: {} };
    for (const clip of model.clips) clip.duration ||= 1; // A pose can have a duration of 0.
    await Promise.all(Object.entries(props).map(async ([name, { hand }]) => {
      const bone = root.getObjectByName(hand);
      if (!bone) return fail(`No bone ${hand}.`);
      const gltf = await loadGlb(new URL(name + '.glb', url)).catch(() => null);
      if (!gltf) return;
      gltf.scene.position.fromArray(offsets?.[name] ?? [0, 0, 0]);
      bone.add(gltf.scene);
      model.props[name] = gltf.scene;
    }));
  }
  if (side.token !== token) return;

  table(side.panel, 'Scores', Object.keys(scores ?? {}).length ? Object.entries(scores) : [['Scores', null]]);
  table(side.panel, 'Run', Object.entries(RUN_FIELDS).map(([key, label]) => [label, run?.[key]]));
  side.model = model;
  if (model) side.scene.add(model.root);
  fillLists();
  play(side);
}

// The two lists hold the clips of the two sides.
function fillLists() {
  const names = [...new Set(sides.flatMap((side) => side.model?.clips.map((clip) => clip.name) ?? []))].sort();
  if (names.length && !names.includes(selected)) selected = names[0];
  for (const [list, isPose] of [[$('clips'), false], [$('poses'), true]]) {
    list.replaceChildren(...names.filter((name) => name.startsWith('pose_') === isPose).map((name) => new Option(name)));
    list.value = selected;
  }
}

function play(side) {
  const messages = [...side.errors];
  const { model } = side;
  if (model) {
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
    for (const other of [$('clips'), $('poses')]) other.value = selected;
    sides.forEach(play);
  };
}

const sides = [createSide(), createSide()];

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
    $('status').textContent = `No runs yet. The file index.json in ${dataUrl.pathname} has no run.`;
    return;
  }
  $('status').textContent = '';
  sides.forEach((side, i) => {
    side.select.replaceChildren(...runs.map((id) => new Option(id)));
    side.select.value = runs[Math.min(i, runs.length - 1)]; // One run: the same run on both sides.
    side.select.onchange = () => loadRun(side, side.select.value);
    loadRun(side, side.select.value);
  });
}

start().catch((error) => {
  $('status').textContent = `Error: ${error.message}`;
  console.error(error);
});
