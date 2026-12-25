// Mobile menu, service panels, and the hero picture: the logo's U-curves as lit, fluted waves.
(() => {
  const root = document.documentElement;
  root.classList.add('js');

  const bar = document.querySelector('.bar');
  const burger = document.querySelector('.burger');
  if (bar) {
    const menu = on => { root.classList.toggle('menu', on); burger.setAttribute('aria-expanded', on); };
    burger.addEventListener('click', () => menu(!root.classList.contains('menu')));
    bar.querySelector('nav').addEventListener('click', e => { if (e.target.closest('a')) menu(false); });
    addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('menu')) { menu(false); burger.focus(); } });
    const solid = () => bar.classList.toggle('solid', scrollY > 24);
    addEventListener('scroll', solid, { passive: true });
    solid();
  }

  // Remember a language picked by hand; the script in the head of the English home page reads it.
  document.querySelectorAll('.lang a, .langs a[hreflang]').forEach(a => a.addEventListener('click', () => {
    try { localStorage.setItem('lang', { 'zh-HK': 'hk', 'zh-Hans': 'zh' }[a.hreflang] || 'en'); } catch {}
  }));

  // Service panels: one open at a time on wide screens, each opens and closes on its own on narrow ones.
  const panels = [...document.querySelectorAll('.panel')];
  const wide = matchMedia('(min-width:901px)');
  let open = 0;
  const set = (p, on) => { p.classList.toggle('on', on); p.querySelector('button').setAttribute('aria-expanded', on); };
  const show = n => { open = n; panels.forEach((p, i) => set(p, i === n)); };
  panels.forEach((p, i) => {
    const button = p.querySelector('button');
    p.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && wide.matches) show(i); });
    p.addEventListener('click', () => { if (wide.matches) show(i); });
    button.addEventListener('focus', () => { if (wide.matches) show(i); });
    button.addEventListener('click', () => { if (!wide.matches) set(p, !p.classList.contains('on')); });
  });
  wide.addEventListener('change', () => show(open));
  const fromHash = () => {
    const i = panels.findIndex(p => '#' + p.id === location.hash);
    if (i >= 0) wide.matches ? show(i) : set(panels[i], true);
  };
  if (panels.length) { show(0); fromHash(); addEventListener('hashchange', fromHash); }

  // Panel photos load shortly before they are seen.
  const near = new IntersectionObserver(es => es.forEach(({ isIntersecting, target }) => {
    if (!isIntersecting) return;
    near.unobserve(target);
    target.querySelectorAll('[data-srcset]').forEach(x => { x.srcset = x.dataset.srcset; if (x.dataset.src) x.src = x.dataset.src; });
  }), { rootMargin: '300px' });
  panels.forEach(p => near.observe(p.querySelector('picture')));

  // Client reviews: swipe, arrow keys or the two buttons. Never moves by itself.
  const quotes = document.querySelector('.quotes');
  if (quotes && quotes.children.length > 1) {
    const [prev, next] = document.querySelectorAll('.turn button');
    const at = () => Math.round(quotes.scrollLeft / (quotes.clientWidth + 16));
    const ends = () => { prev.disabled = at() === 0; next.disabled = at() === quotes.children.length - 1; };
    const go = n => quotes.scrollTo({ left: (at() + n) * (quotes.clientWidth + 16), behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
    prev.addEventListener('click', () => go(-1));
    next.addEventListener('click', () => go(1));
    quotes.addEventListener('scroll', ends, { passive: true });
    prev.parentElement.hidden = false;
    ends();
  }

  const copy = document.querySelector('.copy');
  if (copy && navigator.clipboard) {
    const label = copy.textContent;
    copy.hidden = false;
    copy.addEventListener('click', () => navigator.clipboard.writeText(copy.dataset.copy).then(() => {
      copy.textContent = copy.dataset.done;
      setTimeout(() => { copy.textContent = label; }, 2000);
    }, () => {}));
  }

  // Hero picture
  const cv = document.querySelector('.hero canvas');
  const gl = cv && cv.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'low-power' });
  if (!gl) return;
  const vs = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  const fs = `precision highp float;
uniform vec2 res;uniform float t;uniform vec2 m;
void main(){
  vec2 uv=(gl_FragCoord.xy-.5*res)/res.y;
  float port=step(res.x,res.y);
  float R=mix(.62,.42,port);
  vec2 p=(uv-mix(vec2(.36*res.x/res.y,.16),vec2(.1,.28),port))/R;
  p.y+=.05*sin(p.x*1.1+t*.22);
  float Y=-p.y,h=.5,gap=1.,hit=0.,d=0.;vec2 v=vec2(0.);
  float j0=ceil((Y-1.)/h)-2.;
  for(int k=0;k<8;k++){
    float j=j0+float(k),o=mod(j,2.);
    vec2 c=vec2(2.*floor((p.x-o)*.5+.5)+o,j*h);
    vec2 q=vec2(p.x,Y)-c;float l=length(q);
    if(l<1.){d=l;v=q/max(l,1e-4);hit=1.;break;}
    gap=min(gap,l-1.);
  }
  float s=fract(d*5.)*2.-1.;
  float z=sqrt(max(1.-s*s,0.));
  vec3 n=normalize(vec3(v.x*s,-v.y*s,z*.9+.08));
  vec3 L=normalize(vec3(.75*sin(t*.16+.6)+m.x*.5,.75+m.y*.4,.62));
  vec3 L2=normalize(vec3(-.8,-.35,.5));
  float df=max(dot(n,L),0.),sp=pow(max(dot(n,normalize(L+vec3(0.,0.,1.))),0.),42.);
  float rim=pow(max(dot(n,L2),0.),3.);
  float ao=mix(.12,1.,smoothstep(0.,.36,gap))*mix(.1,1.,smoothstep(0.,.5,z));
  float sweep=.55+.45*sin(p.x*.9-p.y*.6-t*.28);
  vec3 c=mix(vec3(.3,.72,.24),vec3(.66,.95,.47),smoothstep(.05,.95,df));
  c=mix(vec3(.17,.55,.16),c,ao);
  c+=vec3(.12,.16,.06)*rim;
  c=mix(c,vec3(.97,1.,.88),clamp(sp*(.4+.55*sweep)*ao,0.,1.));
  gl_FragColor=vec4(min(c,1.),1.);
}`;
  const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
  const pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs));
  gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs));
  gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
  gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.bindAttribLocation(pr, 0, 'a');
  gl.vertexAttribPointer(gl.getAttribLocation(pr, 'a'), 2, gl.FLOAT, false, 0, 0);
  const [ures, ut, um] = ['res', 't', 'm'].map(n => gl.getUniformLocation(pr, n));
  const still = matchMedia('(prefers-reduced-motion:reduce)');
  let time = 4, last = 0, seen = true, raf = 0, mx = 0, my = 0, tx = 0, ty = 0;

  const draw = () => {
    gl.uniform2f(ures, cv.width, cv.height);
    gl.uniform1f(ut, time);
    gl.uniform2f(um, mx, my);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  const loop = now => {
    raf = 0;
    if (now - last > 30) {
      time += Math.min(now - last, 60) / 1000; last = now;
      mx += (tx - mx) * .05; my += (ty - my) * .05;
      draw();
    }
    run();
  };
  const run = () => { if (!raf && seen && !document.hidden && !still.matches) raf = requestAnimationFrame(loop); };
  new ResizeObserver(() => {
    const k = Math.min(devicePixelRatio || 1, 1.75);
    cv.width = Math.round(cv.clientWidth * k); cv.height = Math.round(cv.clientHeight * k);
    gl.viewport(0, 0, cv.width, cv.height);
    draw();
    cv.classList.add('ready');
  }).observe(cv);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }).observe(cv);
  document.addEventListener('visibilitychange', run);
  still.addEventListener('change', run);
  addEventListener('pointermove', e => {
    if (e.pointerType === 'mouse') { tx = e.clientX / innerWidth * 2 - 1; ty = 1 - e.clientY / innerHeight * 2; }
  }, { passive: true });
})();
