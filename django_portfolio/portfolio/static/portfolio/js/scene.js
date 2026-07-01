/* ============ THREE.JS: converging node network ============ */
(function(){
  const canvas = document.getElementById('hero-canvas');
  const heroEl = document.querySelector('.hero');
  const narrativeEl = document.getElementById('narrative');

  const renderer = new THREE.WebGLRenderer({ canvas, antialias:true, alpha:true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(55, 1, 0.1, 100);
  camera.position.set(0, 0, 16);

  function resize(){
    const w = heroEl.clientWidth, h = heroEl.clientHeight;
    renderer.setSize(w, h);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  }

  // ---- cluster definitions: mobile / web / ai ----
  const clusterDefs = [
    { center: new THREE.Vector3(-6.5, 2.5, 0), color: 0x3FE0C5, count: 26 },  // mobile
    { center: new THREE.Vector3(6.5, 3.2, -1), color: 0x7C5CFC, count: 26 },  // web
    { center: new THREE.Vector3(5.5, -3.6, 1), color: 0xFF6B4A, count: 26 }   // ai
  ];

  const startPositions = [];
  const mergedPositions = [];
  const colors = [];
  const clusterIndexOf = [];

  clusterDefs.forEach((def, ci) => {
    for(let i=0;i<def.count;i++){
      const p = def.center.clone().add(
        new THREE.Vector3(
          (Math.random()-0.5)*3.2,
          (Math.random()-0.5)*3.2,
          (Math.random()-0.5)*3.2
        )
      );
      startPositions.push(p);
      clusterIndexOf.push(ci);
      const c = new THREE.Color(def.color);
      colors.push(c.r, c.g, c.b);
    }
  });

  const totalNodes = startPositions.length;

  // merged target: single spherical cloud near center
  for(let i=0;i<totalNodes;i++){
    const r = 5.2 * Math.cbrt(Math.random());
    const theta = Math.random()*Math.PI*2;
    const phi = Math.acos((Math.random()*2)-1);
    mergedPositions.push(new THREE.Vector3(
      r*Math.sin(phi)*Math.cos(theta)*1.3,
      r*Math.sin(phi)*Math.sin(theta)*0.85,
      r*Math.cos(phi)
    ));
  }

  const posArray = new Float32Array(totalNodes*3);
  const colorArray = new Float32Array(colors);

  const pointsGeom = new THREE.BufferGeometry();
  pointsGeom.setAttribute('position', new THREE.BufferAttribute(posArray, 3));
  pointsGeom.setAttribute('color', new THREE.BufferAttribute(colorArray, 3));

  const pointsMat = new THREE.PointsMaterial({
    size: 0.14,
    vertexColors: true,
    transparent: true,
    opacity: 0.95,
    sizeAttenuation: true
  });
  const pointCloud = new THREE.Points(pointsGeom, pointsMat);
  scene.add(pointCloud);

  // ---- edges: intra-cluster (start) and full mesh (merged) ----
  function buildEdges(positionsArr, sameClusterOnly){
    const verts = [];
    const maxDist = sameClusterOnly ? 3.4 : 3.0;
    for(let i=0;i<totalNodes;i++){
      for(let j=i+1;j<totalNodes;j++){
        if(sameClusterOnly && clusterIndexOf[i] !== clusterIndexOf[j]) continue;
        const d = positionsArr[i].distanceTo(positionsArr[j]);
        if(d < maxDist){
          verts.push(positionsArr[i].x, positionsArr[i].y, positionsArr[i].z);
          verts.push(positionsArr[j].x, positionsArr[j].y, positionsArr[j].z);
        }
      }
    }
    return new Float32Array(verts);
  }

  const edgeStartVerts = buildEdges(startPositions, true);
  const edgeEndVerts = buildEdges(mergedPositions, false);

  const edgeStartGeom = new THREE.BufferGeometry();
  edgeStartGeom.setAttribute('position', new THREE.BufferAttribute(edgeStartVerts, 3));
  const edgeStartMat = new THREE.LineBasicMaterial({ color: 0xEDEBFA, transparent:true, opacity:0.18 });
  const edgeStartLines = new THREE.LineSegments(edgeStartGeom, edgeStartMat);
  scene.add(edgeStartLines);

  const edgeEndGeom = new THREE.BufferGeometry();
  edgeEndGeom.setAttribute('position', new THREE.BufferAttribute(edgeEndVerts, 3));
  const edgeEndMat = new THREE.LineBasicMaterial({ color: 0x7C5CFC, transparent:true, opacity:0.0 });
  const edgeEndLines = new THREE.LineSegments(edgeEndGeom, edgeEndMat);
  scene.add(edgeEndLines);

  let targetProgress = 0;
  let currentProgress = 0;
  let mouseX = 0, mouseY = 0;

  window.addEventListener('mousemove', (e) => {
    mouseX = (e.clientX / window.innerWidth) - 0.5;
    mouseY = (e.clientY / window.innerHeight) - 0.5;
  });

  function updateScrollProgress(){
    const start = 0;
    const end = narrativeEl.offsetTop + narrativeEl.offsetHeight * 0.7;
    const y = window.scrollY;
    let t = (y - start) / (end - start);
    t = Math.max(0, Math.min(1, t));
    targetProgress = t;

    // cluster tags fade with progress (visible near top, fade as merge happens)
    const tagOpacityT = Math.max(0, 1 - t*2.2);
    ['tag-mobile','tag-web','tag-ai'].forEach(id=>{
      const el = document.getElementById(id);
      if(tagOpacityT > 0.15 && y < window.innerHeight*0.8){
        el.classList.add('show');
      } else {
        el.classList.remove('show');
      }
    });
  }

  window.addEventListener('scroll', updateScrollProgress, { passive:true });
  window.addEventListener('resize', resize);

  const posAttr = pointsGeom.attributes.position;

  function animate(){
    requestAnimationFrame(animate);

    currentProgress += (targetProgress - currentProgress) * 0.06;

    for(let i=0;i<totalNodes;i++){
      const s = startPositions[i], m = mergedPositions[i];
      posAttr.array[i*3]   = s.x + (m.x - s.x) * currentProgress;
      posAttr.array[i*3+1] = s.y + (m.y - s.y) * currentProgress;
      posAttr.array[i*3+2] = s.z + (m.z - s.z) * currentProgress;
    }
    posAttr.needsUpdate = true;

    edgeStartMat.opacity = 0.18 * (1 - currentProgress);
    edgeEndMat.opacity = 0.28 * currentProgress;

    // gentle ambient rotation + mouse parallax
    const t = Date.now() * 0.00008;
    scene.rotation.y = t + mouseX * 0.3;
    scene.rotation.x = mouseY * 0.15;

    renderer.render(scene, camera);
  }

  resize();
  updateScrollProgress();
  animate();
})();
