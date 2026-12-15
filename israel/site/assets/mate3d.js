// Felix Experiences — the 3D mate cup.
// Turns slowly, leans toward the mouse, and can be spun with a finger.
// three.js is loaded from jsDelivr only when the cup is about to be seen.
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

function woodTexture() {
  // light wood like the real workshop cups, with one hand-painted motif on the front
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512;
  const g = c.getContext('2d');
  g.fillStyle = '#a8784f'; g.fillRect(0, 0, 1024, 512);
  for (let i = 0; i < 260; i++) {             // vertical grain lines
    const x = Math.random() * 1024, w = 0.6 + Math.random() * 2.6;
    g.strokeStyle = Math.random() < 0.55 ? `rgba(92,58,32,${0.08 + Math.random() * 0.18})` : `rgba(230,190,150,${0.06 + Math.random() * 0.12})`;
    g.lineWidth = w; g.beginPath(); g.moveTo(x, 0);
    for (let y = 0; y <= 512; y += 32) g.lineTo(x + Math.sin(y / 70 + i) * 3, y);
    g.stroke();
  }
  for (let i = 0; i < 7000; i++) { g.fillStyle = 'rgba(70,40,20,0.06)'; g.fillRect(Math.random() * 1024, Math.random() * 512, 1.2, 2.5); }
  // the painted part: a terracotta zigzag band with cream dots, on one side only
  g.save(); g.beginPath(); g.rect(380, 0, 360, 512); g.clip();
  const top = 220, h = 70;
  g.fillStyle = '#A8511F'; g.fillRect(380, top, 360, h);
  g.strokeStyle = '#F1E7DA'; g.lineWidth = 6; g.lineJoin = 'round'; g.beginPath();
  for (let x = 380; x <= 740; x += 28) g.lineTo(x, top + ((x - 380) / 28 % 2 ? 16 : h - 16));
  g.stroke();
  g.fillStyle = '#4A5D46';
  for (let x = 394; x < 740; x += 56) { g.beginPath(); g.arc(x, top - 18, 6, 0, Math.PI * 2); g.fill(); g.beginPath(); g.arc(x + 28, top + h + 18, 6, 0, Math.PI * 2); g.fill(); }
  g.restore();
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
  // a barrel-shaped wooden cup, like the ones on the workshop table
  const cup = new THREE.Group();
  const outside = [
    [0.0, 0.0], [0.5, 0.0], [0.6, 0.03], [0.66, 0.12], [0.73, 0.4], [0.76, 0.75],
    [0.75, 1.05], [0.71, 1.32], [0.66, 1.52], [0.63, 1.6]
  ].map(([r, y]) => new THREE.Vector2(r, y));
  const profile = new THREE.SplineCurve(outside).getPoints(80);
  profile.push(new THREE.Vector2(0.6, 1.63), new THREE.Vector2(0.56, 1.6), new THREE.Vector2(0.58, 1.3), new THREE.Vector2(0.6, 0.6), new THREE.Vector2(0.45, 0.14), new THREE.Vector2(0, 0.12));
  const wood = new THREE.MeshStandardMaterial({ map: woodTexture(), roughness: 0.78, metalness: 0, envMapIntensity: 0.45, side: THREE.DoubleSide });
  cup.add(new THREE.Mesh(new THREE.LatheGeometry(profile, 128), wood));

  const yerbaMat = new THREE.MeshStandardMaterial({ map: yerbaTexture(), roughness: 1 });
  const yerba = new THREE.Mesh(new THREE.CircleGeometry(0.585, 64), yerbaMat);
  yerba.rotation.x = -Math.PI / 2; yerba.position.y = 1.46; cup.add(yerba);
  const mound = new THREE.Mesh(new THREE.SphereGeometry(0.42, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), yerbaMat);
  mound.scale.set(1, 0.34, 1); mound.position.set(-0.14, 1.45, -0.06); cup.add(mound);

  // steel bombilla: a long shaft with the typical bend near the mouthpiece
  const steel = new THREE.MeshStandardMaterial({ color: '#cfd3d6', metalness: 1, roughness: 0.22 });
  const straw = new THREE.Group();
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 1.9, 24), steel);
  shaft.position.y = 0.95; straw.add(shaft);
  const bend = new THREE.Group(); bend.position.y = 1.9; bend.rotation.z = 0.35; straw.add(bend);
  const top = new THREE.Mesh(new THREE.CylinderGeometry(0.033, 0.035, 0.42, 24), steel);
  top.position.y = 0.21; bend.add(top);
  const lip = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.04, 0.08, 24), steel);
  lip.scale.z = 0.55; lip.position.y = 0.45; bend.add(lip);
  straw.position.set(0.2, 0.6, 0.12); straw.rotation.z = -0.3; straw.rotation.x = 0.1;
  cup.add(straw);

  cup.position.y = -0.82;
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
