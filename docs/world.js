import * as T from "./vendor/three.module.min.js";
const vec = (v) => ({ value: v }),
  a = (x, n, norm = false) => new T.BufferAttribute(x, n, norm);
async function binary(name) {
  const r = await fetch("./assets/" + name + ".gzbin?v=6");
  if (!r.ok) throw Error(name + " failed to download (" + r.status + ")");
  return new Response(
    r.body.pipeThrough(new DecompressionStream("gzip")),
  ).arrayBuffer();
}
function image(path) {
  return new T.ImageLoader().loadAsync("./assets/" + path + ".webp");
}
async function surfaces() {
  const layers = await Promise.all(
    Array.from({ length: 16 }, (_, i) => image("surface" + i)),
  );
  const c = document.createElement("canvas");
  c.width = c.height = 512;
  const ctx = c.getContext("2d", { willReadFrequently: true });
  const bytes = new Uint8Array(16 * 512 * 512 * 4);
  layers.forEach((im, i) => {
    ctx.drawImage(im, 0, 0);
    bytes.set(ctx.getImageData(0, 0, 512, 512).data, i * 512 * 512 * 4);
  });
  const tx = new T.DataArrayTexture(bytes, 512, 512, 16);
  tx.wrapS = tx.wrapT = T.RepeatWrapping;
  tx.generateMipmaps = true;
  tx.minFilter = T.LinearMipmapLinearFilter;
  tx.magFilter = T.LinearFilter;
  tx.anisotropy = 4;
  tx.needsUpdate = true;
  return tx;
}
function palette(mats) {
  const data = new Float32Array(256 * 8);
  const skins = {
    masonry: [0, 2.4],
    cobbles: [1, 3.6],
    tiles: [2, 3.2],
    cement: [3, 4],
    rafters: [4, 2.6],
    pine: [5, 1.6],
    zinc: [7, 3],
    oxblood: [6, 2],
    granite: [3, 2.8],
    clinker: [1, 2.9],
    maple: [5, 1.2],
    oak: [5, 2],
    lead: [6, 1.5],
    plaster: [3, 3.8],
    limewash: [3, 3.6],
    vault: [6, 1.2],
    vitreous: [5, 1.7],
    iron: [6, 1.3],
    fir: [5, 1.76],
    sage: [6, 2.12],
    paint: [5, 1.6],
    bronze: [6, 1.1],
    canvas: [3, 1.7],
    tar: [3, 2],
    quarry: [3, 2.85],
    coffee: [5, 1.1],
  };
  mats.forEach(([name, r, g, b, rough, metal, glow], i) => {
    // Negative layers have no tile. Keep aerial haze light on the neon and dial.
    const [layer, scale] = skins[name] || [
      name.startsWith("Clock sign ") ? -2 : -1,
      1,
    ];
    const weight = [
      "fir",
      "sage",
      "maple",
      "oak",
      "lead",
      "bronze",
      "paint",
      "iron",
      "plaster",
      "limewash",
      "vault",
      "vitreous",
      "quarry",
      "coffee",
      "canvas",
    ].includes(name)
      ? 0.34
      : 1;
    data.set([r, g, b, glow], i * 4);
    data.set([layer, scale, weight, metal], 1024 + i * 4);
  });
  const tex = new T.DataTexture(data, 256, 2, T.RGBAFormat, T.FloatType);
  tex.needsUpdate = true;
  return tex;
}
function cityShader(mats, tiles, shadows, harbour) {
  return new T.ShaderMaterial({
    side: T.DoubleSide,
    uniforms: {
      swatch: vec(palette(mats)),
      tiles: vec(tiles),
      shadows: vec(shadows),
      env: vec(harbour),
    },
    vertexShader: `
 attribute vec3 light;attribute float kind;
 varying vec3 vN,vP,indirect;
 flat varying float vKind;
 void main(){
  vN=normal;vP=position;vKind=kind;indirect=light*light*4.;
  gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
 }`,
    fragmentShader: `
 precision highp sampler2DArray;
 uniform sampler2D swatch;
 uniform sampler2D shadows;
 uniform sampler2D env;
 vec3 sampleSky(vec3 d){
  vec2 co=vec2(.5-(atan(d.y,d.x)+.665)*.15915494,.5+asin(clamp(d.z,-1.,1.))*.3183099);
  return texture(env,co).rgb;
 }
 uniform sampler2DArray tiles;
 varying vec3 vN,vP,indirect;
 flat varying float vKind;
 vec3 tonemap(vec3 x){return clamp((x*(2.22*x+.05))/(x*(2.08*x+.67)+.20),0.,1.);}
 void main(){
  int id=int(vKind+.5);
  vec4 mat=texelFetch(swatch,ivec2(id,0),0);
  vec4 props=texelFetch(swatch,ivec2(id,1),0);
  vec3 view=normalize(vec3(cameraPosition.x,-cameraPosition.z,cameraPosition.y)-vP);
  vec3 n=normalize(vN);
  if(dot(n,view)<0.) n=-n;
  vec3 ab=abs(n);
  vec2 uv=ab.z>max(ab.x,ab.y)?vP.xy:(ab.y>ab.x?vP.xz:vP.yz);
  uv=uv/props.y*vec2(1.,-1.);
  vec3 base=mat.rgb;
  float wet=0.;
  if(props.x>=0.){
    vec3 albedo=texture(tiles,vec3(uv,props.x*2.)).rgb;
    vec3 detail=texture(tiles,vec3(uv,props.x*2.+1.)).rgb*2.-1.;
    bool ground=ab.z>.78 && (props.x==1.||props.x==2.||props.x==3.);
    float tint=props.x==2.?1.59:props.x==1.?1.33:props.x==5.?1.42:1.1;
    base*=mix(vec3(1.),pow(albedo,vec3(2.15))*tint,props.z);
    vec3 perturb=ab.z>max(ab.x,ab.y)?vec3(detail.xy,0.):(ab.y>ab.x?vec3(detail.x,0.,detail.y):vec3(0.,detail.xy));
    n=normalize(n+perturb*props.z*.52);
    if(ground)wet=clamp(.72+.18*sin(vP.x*2.+vP.y*2.)-abs(detail.x)*1.65,.09,.91);
  }
  vec3 color=base*indirect;
  if(wet>.0 && vP.z<.18){
    vec2 shade=texture(shadows,(vP.xy+vec2(16.0417,48.0417))/vec2(64.,96.)).rg;
    float ao=vP.z<-.157?shade.g:shade.r;
    color*=clamp(ao*1.69-.52,.17,1.31);
    wet*=ao;
    if(id==1||id==2||vP.z<-.16){
     float cloud=texture(tiles,vec3(vP.xy*.126,6.)).g;
     wet*=clamp((cloud-.36)*4.5,.16,1.);
     color*=.64+cloud*.48;
    }
  }
  float facing=clamp(dot(n,view),0.,1.);
  float fres=pow(1.-facing,4.);
  vec3 refl=reflect(-view,n);
  vec3 spec=vec3(.65,.81,.97)*max(0.,refl.z*.65+.35);
  // Approximate elongated reflections of the two rows of lamps in the wet arcade.
  if(wet>.0&&refl.z>.05&&abs(vP.x)<5.55&&vP.y>0.){
    vec2 hit=vP.xy+refl.xy*(3.12-vP.z)/refl.z;
    float dx=abs(hit.x)-1.97;
    float dy=mod(hit.y+1.15,2.3)-1.15;
    spec=vec3(.19,.16,.12)+vec3(1.,.72,.38)*3.3/(1.+dx*dx*12.+dy*dy*3.);
  }
  if(id==12||id==13){
    vec3 environment=sampleSky(refl);
    color+=environment*environment*(.11+.31*fres)*smoothstep(-1.,6.,vP.z);
  }
  if(wet>0. && vP.x>6.0 && vP.z>-.145)spec*=sampleSky(refl)*1.6;
  color+=spec*(wet*(.086+.57*fres)+props.w*(.081+.29*fres))*(.38+.62*min(indirect.y,1.));
  color+=pow(max(dot(n,normalize(vec3(.62,.27,.72)+view)),0.),36.)*indirect*(.018+props.w*.36+wet*.14);
  if(mat.a>0.) color=base*(.95+mat.a*.94);
  if(id==35||id==36)color=vec3(2.6,.074,.021);
  if(id==38)color=vec3(.107,1.12,3.);
  float dist=length(cameraPosition-vec3(vP.x,vP.z,-vP.y));
  color=mix(color,vec3(.46,.55,.61),smoothstep(13.,94.,dist)*(props.x == -2. ? .055 : .66));
  gl_FragColor=vec4(sqrt(tonemap(color*1.24)),1.);
 }`,
  });
}
function city(root, info, raw, tiles, shadows, env, withPeople) {
  const cells = [],
    mat = cityShader(info.materials, tiles, shadows, env),
    buf = new DataView(raw);
  let ptr = 0;
  for (const [low, scale, count, ranges, center] of info.cells) {
    const geo = new T.BufferGeometry(),
      xyz = new Float32Array(count * 3),
      norm = new Int8Array(count * 3),
      mats = new Uint8Array(count),
      lux = new Uint8Array(count * 3);
    for (let j = 0; j < count; j++, ptr += 13) {
      for (let i = 0; i < 3; i++) {
        xyz[j * 3 + i] = low[i] + buf.getUint16(ptr + i * 2, true) * scale[i];
        norm[j * 3 + i] = buf.getInt8(ptr + 6 + i);
        lux[j * 3 + i] = buf.getUint8(ptr + 10 + i);
      }
      mats[j] = buf.getUint8(ptr + 9);
    }
    const indices =
      count > 65535 ? new Uint32Array(ranges[3]) : new Uint16Array(ranges[3]);
    new Uint8Array(indices.buffer).set(
      new Uint8Array(raw, ptr, indices.byteLength),
    );
    ptr += indices.byteLength;
    geo.setIndex(a(indices, 1));
    geo.setAttribute("position", a(xyz, 3));
    geo.setAttribute("normal", a(norm, 3, true));
    geo.setAttribute("kind", a(mats, 1));
    geo.setAttribute("light", a(lux, 3, true));
    const ob = new T.Mesh(geo, mat);
    root.add(ob);
    geo.computeBoundingSphere();
    cells.push({
      ob,
      sign: cells.length === info.signCell,
      ranges,
      center: center || [
        geo.boundingSphere.center.x,
        geo.boundingSphere.center.y,
      ],
      r: geo.boundingSphere.radius,
      // The bake quantizes each section to [0, 65533] along each axis.
      minX: low[0],
      maxX: low[0] + scale[0] * 65533,
      minY: low[1],
      maxY: low[1] + scale[1] * 65533,
      level: 0,
    });
  }
  if (ptr !== raw.byteLength) throw Error("Geometry file is incomplete");
  return (x, y, vr) => {
    for (const cell of cells) {
      const { ob, ranges, center, r } = cell;
      const d = Math.hypot(x - center[0], y - center[1]);
      ob.visible = d - r < (vr && !cell.sign ? 35 : 52);
      if (vr) {
        if (Math.abs(x) < 4.8 && y > 5 && Math.abs(center[0]) > 8 && r < 10)
          ob.visible = false;
        if (y < 0 && center[1] > 15 && r < 12) ob.visible = false;
        if (y > 10 && center[1] < -10 && r < 12) ob.visible = false;
        if (center[0] < -10 && center[1] < -22 && y > -10) ob.visible = false;
      }
      if (!ob.visible) {
        cell.level = 0;
        continue;
      }
      // A shopper can be near the edge of a stall several meters before they
      // reach its center. Give nearby edges earlier detail, with a fixed cap
      // so long walls do not pull a whole block into full resolution.
      const edge = Math.hypot(
        Math.max(0, cell.minX - x, x - cell.maxX),
        Math.max(0, cell.minY - y, y - cell.maxY),
      );
      const reach = withPeople ? 0 : Math.min(1, Math.max(0, d - edge) / 2.5);
      // Keep a small overlap when backing away to avoid flicker from head sway.
      const level =
        d < (vr ? 5.2 : 7) + reach * 0.8 + (cell.level === 3 ? 0.25 : 0)
          ? 3
          : d < (vr ? 8 : 12) + reach * 2 + (cell.level >= 2 ? 0.25 : 0)
            ? 2
            : d < (vr ? 14 : 21) + reach * 3.5 + (cell.level >= 1 ? 0.25 : 0)
              ? 1
              : 0;
      cell.level = level;
      ob.geometry.setDrawRange(0, ranges[level]);
    }
  };
}
// A single cutout atlas replaces more than 800 extruded text objects.
function lettering(root, info) {
  const c = document.createElement("canvas");
  c.width = c.height = 4096;
  const ctx = c.getContext("2d"),
    verts = [],
    uv = [],
    idx = [],
    seen = new Map();
  const colors = Object.fromEntries(
    info.materials.map(([name, r, g, b]) => [
      name,
      [r, g, b].map((f) => Math.round(255 * Math.sqrt(f))),
    ]),
  );
  let x = 4,
    y = 4,
    line = 0;
  for (const [str, org, u, v, key, font] of info.labels) {
    const w = Math.hypot(...u),
      h = Math.hypot(...v);
    const hash = [str, key, font, w > 1.2].join("|");
    let cell = seen.get(hash);
    if (!cell) {
      const ww = Math.ceil(
        Math.min(
          1080,
          Math.max(w > 1 ? 310 : 86, Math.min(w * 287, str.length * 52)),
        ),
      );
      const hh = Math.min(171, Math.max(26, Math.round((ww * h) / w)));
      const pad =
        key === "neon" || key === "blue neon" || key === "strip" ? 11 : 3;
      if (x + ww + pad * 2 >= 4096) {
        x = 4;
        y += line;
        line = 0;
      }
      if (y + hh + pad * 2 >= 4096) throw Error("Sign atlas exceeded");
      const serif = ["roman", "classic", "script", "italic"].includes(font);
      ctx.font =
        (["italic", "script", "slant"].includes(font) ? "italic " : "") +
        (font === "thin" ? "500 " : "bold ") +
        "100px " +
        (serif ? "Georgia,serif" : "Arial,sans-serif");
      const tm = ctx.measureText(str),
        asc = tm.actualBoundingBoxAscent || 70,
        des = tm.actualBoundingBoxDescent || 0;
      ctx.save();
      ctx.translate(x + pad, y + pad);
      ctx.scale(ww / (tm.width || 1), hh / (asc + des));
      ctx.fillStyle = "rgb(" + colors[key].join(",") + ")";
      if (pad > 3) {
        ctx.shadowBlur = 7;
        ctx.shadowColor = ctx.fillStyle;
        ctx.fillStyle =
          key === "neon"
            ? "#ff5140"
            : key === "blue neon"
              ? "#98edff"
              : "#ffefc5";
      }
      ctx.fillText(str, 0, asc);
      ctx.restore();
      cell = [x, y, ww, hh, pad];
      seen.set(hash, cell);
      x += ww + pad * 2 + 3;
      line = Math.max(line, hh + pad * 2 + 4);
    }
    const [l, t, W, H, p] = cell,
      base = verts.length / 3;
    for (const [i, j] of [
      [0, 0],
      [1, 0],
      [1, 1],
      [0, 1],
    ]) {
      for (let k = 0; k < 3; k++)
        verts.push(
          org[k] +
            (i - 0.5) * u[k] * (1 + (2 * p) / W) +
            (j - 0.5) * v[k] * (1 + (2 * p) / H),
        );
      uv.push(
        (l + i * (W + 2 * p)) / 4096,
        1 - (t + (1 - j) * (H + 2 * p)) / 4096,
      );
    }
    idx.push(base, base + 1, base + 2, base, base + 2, base + 3);
  }
  const geo = new T.BufferGeometry(),
    tex = new T.CanvasTexture(c);
  tex.colorSpace = T.SRGBColorSpace;
  tex.anisotropy = 4;
  geo.setAttribute("position", a(new Float32Array(verts), 3));
  geo.setAttribute("uv", a(new Float32Array(uv), 2));
  geo.setIndex(idx);
  root.add(
    new T.Mesh(
      geo,
      new T.MeshBasicMaterial({
        map: tex,
        alphaTest: 0.23,
        polygonOffset: true,
        polygonOffsetFactor: -1,
        polygonOffsetUnits: -2,
      }),
    ),
  );
}
function crowd(root, info, data, atlas) {
  const models = [];
  let k = 0;
  const tx = new T.Texture(atlas);
  tx.needsUpdate = true;
  for (const [n, m] of info.bodies) {
    const geo = new T.BufferGeometry();
    const d = new Float32Array(data.slice(k, k + n * 48));
    k += n * 48;
    // Bake the hue shifts into a small per-vertex parameter set.
    const tune = new Float32Array(n * 3);
    for (let j = 0; j < n; j++) {
      const o = 12 * j,
        [tex, h, s, v] = info.variants[d[o + 8]];
      tune.set([h - 0.5, s, v], j * 3);
      d[o + 6] = ((tex % 6) + Math.min(0.998, Math.max(0.002, d[o + 6]))) / 6;
      d[o + 7] =
        (5 - Math.floor(tex / 6) + Math.min(0.998, Math.max(0.002, d[o + 7]))) /
        6;
    }
    const raw = new T.InterleavedBuffer(d, 12);
    for (const [attr, offset, len] of [
      ["position", 0, 3],
      ["normal", 3, 3],
      ["uv", 6, 2],
      ["rig", 9, 3],
    ])
      geo.setAttribute(
        attr,
        new T.InterleavedBufferAttribute(raw, len, offset),
      );
    geo.setAttribute("adjust", a(tune, 3));
    geo.setIndex(a(new Uint16Array(data.slice(k, k + m * 2)), 1));
    k += m * 2;
    geo.boundingSphere = new T.Sphere(new T.Vector3(0, 0, 1), 1.43);
    models.push(geo);
  }
  const vertexShader = `
  uniform mat4 joints[15];
  attribute vec3 rig,adjust;
  varying vec3 tuning,n;
  varying vec2 coord;
  void main(){
    mat4 m=joints[int(rig.x)]*rig.z+joints[int(rig.y)]*(1.-rig.z);
    n=normalize(mat3(modelMatrix)*mat3(m)*normal);
    coord=uv;tuning=adjust;
    gl_Position=projectionMatrix*modelViewMatrix*m*vec4(position,1.);
  }`;
  const fragmentShader = `
  varying vec3 tuning,n;
  varying vec2 coord;
  uniform sampler2D cloth;
  void main(){
    vec4 col=texture2D(cloth,coord);
    if(col.a<.28)discard;
    vec3 axis=vec3(.57735);
    float h=6.283*tuning.x;
    vec3 g=col.rgb*cos(h)+cross(axis,col.rgb)*sin(h)+axis*dot(axis,col.rgb)*(1.-cos(h));
    g=mix(vec3(dot(g,vec3(.3,.57,.13))),g,tuning.y)*sqrt(tuning.z);
    vec3 e=normalize(n);
    vec3 light=vec3(.64,.59,.55)+vec3(.43,.41,.38)*max(0.,dot(e,vec3(.55,.79,-.27)))+vec3(.14,.18,.22)*max(0.,-e.x);
    gl_FragColor=vec4(g*light,1.);
  }`;
  const shadow = new T.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    vertexShader: `varying vec2 q;void main(){q=uv;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec2 q;void main(){gl_FragColor=vec4(.043,.024,.022,.64*pow(max(0.,1.-2.*length(q-.5)),1.72));}`,
  });
  const shadows = new T.InstancedMesh(
    new T.PlaneGeometry(1.27, 1.01),
    shadow,
    info.people.length,
  );
  shadows.frustumCulled = false;
  root.add(shadows);
  const actors = info.people.map((person) => {
    const bones = person.joints.map(() => new T.Matrix4());
    const mat = new T.ShaderMaterial({
      vertexShader,
      fragmentShader,
      side: T.DoubleSide,
      uniforms: { cloth: vec(tx), joints: vec(bones) },
    });
    const obj = new T.Mesh(models[person.model], mat);
    obj.scale.setScalar(person.size);
    root.add(obj);
    return { ...person, obj, bones };
  });
  const euler = new T.Euler(),
    pin = new T.Vector3(),
    q = new T.Vector3(),
    drop = new T.Matrix4();
  return (x, y, vr, time) => {
    let sc = 0;
    for (const a of actors) {
      const { obj, route, base, bones, steps, period, rot, shift } = a;
      let [X, Y, Z] = base,
        yaw = a.yaw;
      if (route) {
        const f = (time * 6) % 240,
          j = Math.floor(f),
          u = f - j,
          r = route[j],
          s = route[j + 1];
        X += T.MathUtils.lerp(r[0], s[0], u);
        Y += T.MathUtils.lerp(r[1], s[1], u);
        yaw += T.MathUtils.lerp(r[2], s[2], u);
      }
      const d = Math.hypot(x - X, y - Y);
      obj.visible = d < (vr ? 11.5 : 18) && d > 0.35;
      if (!obj.visible) continue;
      obj.position.set(X, Y, Z);
      obj.rotation.z = yaw;
      if (Z > -0.18 || Z < -3.74)
        shadows.setMatrixAt(sc++, drop.makeTranslation(X, Y, Z + 0.044));
      const phase = (((time * 24) / period) % 1) * steps,
        j = Math.floor(phase),
        l = (j + 1) % steps,
        t = phase - j;
      for (let b = 0; b < bones.length; b++) {
        const [parent, px, py, pz] = a.joints[b],
          m = bones[b];
        if (rot[b]) {
          const r = rot[b][j],
            s = rot[b][l];
          m.makeRotationFromEuler(
            euler.set(
              r[0] + t * (s[0] - r[0]),
              r[1] + t * (s[1] - r[1]),
              r[2] + t * (s[2] - r[2]),
            ),
          );
        } else m.identity();
        pin.set(px, py, pz);
        q.copy(pin).applyMatrix4(m);
        pin.sub(q);
        if (b === 0 && shift)
          pin.add(
            q.fromArray(shift[j]).lerp(dropPosition.fromArray(shift[l]), t),
          );
        m.setPosition(pin);
        if (parent >= 0) m.premultiply(bones[parent]);
      }
    }
    shadows.count = sc;
    shadows.instanceMatrix.needsUpdate = true;
  };
}
const dropPosition = new T.Vector3();
export async function loadMarket(scene, report, withPeople = false) {
  const root = new T.Group();
  root.rotation.x = -Math.PI / 2;
  scene.add(root);
  let complete = 0;
  const assets = [
    binary("info"),
    binary("city"),
    surfaces(),
    binary("walk"),
    binary("shadows"),
    image("harbour"),
  ];
  if (withPeople)
    assets.push(binary("poses"), binary("crowd"), image("wardrobe"));
  const [
    meta,
    geom,
    textures,
    grid,
    shadowBytes,
    panorama,
    poses,
    characters,
    atlas,
  ] = await Promise.all(
    assets.map(async (promise) => {
      const asset = await promise;
      report(++complete, assets.length);
      return asset;
    }),
  );
  const info = JSON.parse(new TextDecoder().decode(meta));
  const shadows = new T.DataTexture(
    new Uint8Array(shadowBytes),
    768,
    1152,
    T.RGFormat,
  );
  shadows.magFilter = shadows.minFilter = T.LinearFilter;
  shadows.needsUpdate = true;
  const harbour = new T.Texture(panorama);
  harbour.wrapS = T.RepeatWrapping;
  harbour.needsUpdate = true;
  const cull = city(root, info, geom, textures, shadows, harbour, withPeople);
  lettering(root, info);
  const actors = withPeople
    ? JSON.parse(new TextDecoder().decode(poses))
    : null;
  const animate = actors ? crowd(root, actors, characters, atlas) : null;
  lamps(root, info);
  const sky = new T.Mesh(
    new T.SphereGeometry(140, 24, 16),
    new T.ShaderMaterial({
      side: T.BackSide,
      depthWrite: false,
      uniforms: { env: vec(harbour) },
      vertexShader: `varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
      fragmentShader: `uniform sampler2D env;
 varying vec3 v;
 void main(){
   vec3 d=normalize(v);
   vec2 co=vec2(.5-(atan(-d.z,d.x)+.665)*.15915494,.5+asin(d.y)*.3183099);
   // atan wraps at the seam above the clock. Its derivative would otherwise
   // select the coarsest mip and draw a vertical line through the sky.
   vec3 source=textureLod(env,co,0.).rgb;
   gl_FragColor=vec4(mix(source,vec3(.67,.74,.79),.15),1.);
 }`,
    }),
  );
  scene.add(sky);
  return {
    grid: new Int16Array(grid),
    actorCount: actors?.people.length ?? 0,
    update(x, y, vr, time) {
      cull(x, y, vr);
      animate?.(x, y, vr, time);
      sky.position.set(x, 0, -y);
    },
  };
}

// A single additive pass for soft scatter around practical lamps and the hanging signs.
function lamps(root, info) {
  const offsets = [],
    size = [],
    tints = [],
    idx = [],
    xyz = [];
  function glow(p, r, color) {
    const i = size.length;
    for (const [x, y] of [
      [-1, -1],
      [1, -1],
      [1, 1],
      [-1, 1],
    ]) {
      xyz.push(...p);
      offsets.push(x, y);
      size.push(r);
      tints.push(...color);
    }
    idx.push(i, i + 1, i + 2, i, i + 2, i + 3);
  }
  for (const [str, p, u, v, key] of info.labels) {
    if (
      !["strip", "neon", "blue neon", "marigold"].includes(key) ||
      Math.hypot(...v) < 0.096
    )
      continue;
    const r = Math.min(0.61, Math.hypot(...v) * 2.25);
    const n = Math.ceil(Math.hypot(...u) / r);
    for (let j = 0; j < n; j++) {
      glow(
        p.map((x, i) => x + u[i] * ((j + 0.5) / n - 0.5)),
        r,
        key == "blue neon"
          ? [0.042, 0.113, 0.16]
          : key == "neon"
            ? [0.24, 0.026, 0.016]
            : [0.123, 0.082, 0.034],
      );
    }
  }
  for (const [x, y, z, r, g, b, energy, width] of info.lights || []) {
    if (width < 1.2 && energy > 10)
      glow([x, y, z], Math.min(width + 0.19, 0.79), [
        r * 0.245,
        g * 0.221,
        b * 0.206,
      ]);
  }
  const geo = new T.BufferGeometry();
  geo.setIndex(idx);
  for (const [k, v, c] of [
    ["position", xyz, 3],
    ["corner", offsets, 2],
    ["glow", tints, 3],
    ["size", size, 1],
  ])
    geo.setAttribute(k, a(new Float32Array(v), c));
  const material = new T.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    blending: T.AdditiveBlending,
    vertexShader: `
 attribute vec2 corner;
 attribute float size;
 attribute vec3 glow;
 varying vec2 uv0;
 varying vec3 tint;
 void main(){
  vec4 p=modelViewMatrix*vec4(position,1.);
  p.xy+=corner*size;p.z+=.075;
  uv0=corner;tint=glow;
  gl_Position=projectionMatrix*p;
 }`,
    fragmentShader: `
 varying vec2 uv0;
 varying vec3 tint;
 void main(){
  float r=length(uv0);
  gl_FragColor=vec4(tint,pow(max(1.-r,0.),2.4));
 }`,
  });
  root.add(new T.Mesh(geo, material));
}
