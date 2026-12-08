// Felix Experiences — the 3D mate cup.
// Turns slowly, leans toward the mouse, and can be spun with a finger.
// three.js is loaded from jsDelivr only when the cup is about to be seen.
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

function leatherTexture() {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512;
  const g = c.getContext('2d');
  // canvas top = rim of the cup, bottom = base
  const base = g.createLinearGradient(0, 0, 0, 512);
  base.addColorStop(0, '#4a2c1a'); base.addColorStop(0.5, '#6a4227'); base.addColorStop(1, '#3d2414');
  g.fillStyle = base; g.fillRect(0, 0, 1024, 512);
  for (let i = 0; i < 9000; i++) {            // leather grain
    g.fillStyle = Math.random() < 0.5 ? 'rgba(0,0,0,0.08)' : 'rgba(255,220,180,0.05)';
    g.fillRect(Math.random() * 1024, Math.random() * 512, 1.5, 1.5);
  }
  // the hand-painted band
  const top = 200, h = 92;
  g.fillStyle = '#A8511F'; g.fillRect(0, top, 1024, h);
  g.strokeStyle = '#F1E7DA'; g.lineWidth = 7; g.lineJoin = 'round';
  g.beginPath();
  for (let x = 0; x <= 1024; x += 32) g.lineTo(x, top + (x / 32 % 2 ? 22 : h - 22));
  g.stroke();
  g.fillStyle = '#F1E7DA';
  for (let x = 16; x < 1024; x += 64) { g.beginPath(); g.arc(x, top + 14, 4, 0, Math.PI * 2); g.fill(); g.beginPath(); g.arc(x + 32, top + h - 14, 4, 0, Math.PI * 2); g.fill(); }
  g.fillStyle = '#E6D8C6'; g.fillRect(0, top - 6, 1024, 4); g.fillRect(0, top + h + 2, 1024, 4);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 4;
  return t;
}

function yerbaTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d');
  g.fillStyle = '#6f7d36'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 4000; i++) {
    const k = Math.random();
    g.fillStyle = k < 0.4 ? '#8c9a48' : k < 0.75 ? '#556228' : '#a8a56a';
    g.fillRect(Math.random() * 256, Math.random() * 256, 2, 2);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function shadowTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d');
  const r = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  r.addColorStop(0, 'rgba(0,0,0,0.45)'); r.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = r; g.fillRect(0, 0, 128, 128);
  return new THREE.CanvasTexture(c);
}

function softEnvironment(renderer) {
  // a small warm "studio" so the silver rim has something to reflect
  const env = new THREE.Scene();
  env.background = new THREE.Color('#2a241f');
  const light = (color, w, h, x, y, z) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m);
  };
  light('#fff1dd', 6, 3, 0, 6, 4);
  light('#ffd2a6', 3, 6, -6, 1, 2);
  light('#c9d8c2', 3, 6, 6, 1, -2);
  light('#ffffff', 10, 1, 0, -4, 0);
  const pm = new THREE.PMREMGenerator(renderer);
  const tex = pm.fromScene(env, 0.04).texture;
  pm.dispose();
  return tex;
}

function buildMate() {
  const cup = new THREE.Group();
  const profile = [
    [0.0, 0.0], [0.32, 0.015], [0.6, 0.09], [0.82, 0.24], [0.96, 0.45], [1.0, 0.66], [0.97, 0.88],
    [0.88, 1.08], [0.76, 1.25], [0.67, 1.4], [0.62, 1.53], [0.61, 1.63]
  ].map(([r, y]) => new THREE.Vector2(r, y));
  const curve = new THREE.SplineCurve(profile).getPoints(90);
  curve.push(new THREE.Vector2(0.56, 1.64), new THREE.Vector2(0.55, 1.5));   // lip and inside wall
  const body = new THREE.Mesh(
    new THREE.LatheGeometry(curve, 128),
    new THREE.MeshStandardMaterial({ map: leatherTexture(), roughness: 0.62, metalness: 0.0, envMapIntensity: 0.6, side: THREE.DoubleSide })
  );
  cup.add(body);

  const silver = new THREE.MeshStandardMaterial({ color: '#dcdcdc', metalness: 1, roughness: 0.25 });
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.6, 0.05, 24, 128), silver);
  rim.rotation.x = Math.PI / 2; rim.position.y = 1.635; cup.add(rim);

  const yerbaMat = new THREE.MeshStandardMaterial({ map: yerbaTexture(), roughness: 1 });
  const yerba = new THREE.Mesh(new THREE.CircleGeometry(0.56, 64), yerbaMat);
  yerba.rotation.x = -Math.PI / 2; yerba.position.y = 1.56; cup.add(yerba);
  const mound = new THREE.Mesh(new THREE.SphereGeometry(0.42, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), yerbaMat);
  mound.scale.set(1, 0.32, 1); mound.position.set(-0.12, 1.55, -0.05); cup.add(mound);

  const alpaca = new THREE.MeshStandardMaterial({ color: '#d8cfb8', metalness: 1, roughness: 0.3 });
  const straw = new THREE.Group();
  const tube = new THREE.Mesh(new THREE.CylinderGeometry(0.034, 0.034, 2.2, 24), alpaca);
  tube.position.y = 1.1; straw.add(tube);
  const tip = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.04, 0.2, 24), new THREE.MeshStandardMaterial({ color: '#C9A86A', metalness: 1, roughness: 0.25 }));
  tip.scale.z = 0.6; tip.position.y = 2.22; straw.add(tip);
  straw.position.set(0.2, 0.75, 0.1); straw.rotation.z = -0.32; straw.rotation.x = 0.08;
  cup.add(straw);

  cup.scale.set(1, 1.14, 1);          // a little taller, like a real gourd
  cup.position.y = -0.9;
  return cup;
}

export function start(el, opts = {}) {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' });
  } catch (e) { return; }                         // no WebGL: the still picture stays
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.1;
  el.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.environment = softEnvironment(renderer);
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 50);
  camera.position.set(0, 1.1, 6.6); camera.lookAt(0, 0.15, 0);

  scene.add(new THREE.HemisphereLight('#fff4e6', '#3a2a1a', 0.8));
  const key = new THREE.DirectionalLight('#ffe2c4', 2.4); key.position.set(3, 4, 4); scene.add(key);
  const rimLight = new THREE.DirectionalLight('#ffcf9e', 1.4); rimLight.position.set(-4, 2, -3); scene.add(rimLight);

  const pivot = new THREE.Group(); scene.add(pivot);
  const mate = buildMate(); pivot.add(mate);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(2.8, 2.8), new THREE.MeshBasicMaterial({ map: shadowTexture(), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = -0.84; scene.add(shadow);

  function size() {
    const w = el.clientWidth, h = el.clientHeight || w;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  new ResizeObserver(size).observe(el); size();

  // motion state
  let spin = 0.6, vel = 0, tiltX = 0, tiltY = 0, aimX = 0, aimY = 0, dragging = false, lastX = 0, visible = true;
  const auto = opts.reduce ? 0 : 0.0035;

  if (opts.fine) {
    window.addEventListener('pointermove', (ev) => {
      const r = el.getBoundingClientRect();
      aimX = Math.max(-1, Math.min(1, (ev.clientX - (r.left + r.width / 2)) / (r.width / 1.2)));
      aimY = Math.max(-1, Math.min(1, (ev.clientY - (r.top + r.height / 2)) / (r.height / 1.2)));
    }, { passive: true });
  }
  el.addEventListener('pointerdown', (ev) => { dragging = true; lastX = ev.clientX; el.classList.add('touched'); el.setPointerCapture(ev.pointerId); });
  el.addEventListener('pointermove', (ev) => {
    if (!dragging) return;
    const dx = ev.clientX - lastX; lastX = ev.clientX;
    vel = dx * 0.012; spin += vel;
  });
  const stop = () => { dragging = false; };
  el.addEventListener('pointerup', stop); el.addEventListener('pointercancel', stop);
  el.addEventListener('pointerenter', () => el.classList.add('touched'));

  new IntersectionObserver((en) => { visible = en[0].isIntersecting; if (visible) requestAnimationFrame(loop); }).observe(el);

  const clock = new THREE.Clock();
  let first = true;
  function loop() {
    if (!visible) return;
    const t = clock.getElapsedTime();
    if (!dragging) { vel *= 0.94; spin += vel + auto; }
    tiltX += ((opts.fine ? aimY * 0.22 : 0) - tiltX) * 0.06;
    tiltY += ((opts.fine ? aimX * 0.6 : 0) - tiltY) * 0.06;
    pivot.rotation.set(0.08 + tiltX, spin + tiltY, -tiltY * 0.08);
    pivot.position.y = opts.reduce ? 0 : Math.sin(t * 1.2) * 0.05;
    shadow.scale.setScalar(1 - pivot.position.y * 0.8);
    renderer.render(scene, camera);
    if (first) { first = false; el.classList.add('ready'); }
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
}
