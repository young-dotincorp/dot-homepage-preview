/* Tiny runtime for the A+C mockup: binds {{ }} values, sc-if, sc-for, refs and events. Mockup only. */
(function(){
function DCLogic(props){this.props=props||{};this.state={};}
DCLogic.prototype.setState=function(p){Object.assign(this.state,p);if(this.__update)this.__update();};
window.DCLogic=DCLogic;
var RE=/\{\{\s*([\w.]+)\s*\}\}/g;
function get(scope,path){var v=scope;path.split('.').forEach(function(k){v=v==null?undefined:v[k];});return v;}
function mount(tplNodes,parent,before,scope,binds){
  var made=[];
  tplNodes.forEach(function(n){var c=build(n,scope,binds);if(c){parent.insertBefore(c,before);made.push(c);}});
  return made;
}
function build(n,scope,binds){
  if(n.nodeType===3){
    var t=document.createTextNode(n.nodeValue);
    if(RE.test(n.nodeValue)){RE.lastIndex=0;var src=n.nodeValue;binds.push({u:function(s){var v=src.replace(RE,function(_,p){var x=get(s(),p);return x==null?'':x;});if(t.nodeValue!==v)t.nodeValue=v;}});}
    return t;
  }
  if(n.nodeType!==1)return null;
  var tag=n.tagName.toLowerCase();
  if(tag==='sc-if'||tag==='sc-for'){
    var anchor=document.createComment(tag),kids=[].slice.call(n.childNodes),expr=n.getAttribute(tag==='sc-if'?'value':'list').replace(/[{}\s]/g,''),as=n.getAttribute('as');
    var st={nodes:[],binds:[],key:null};
    binds.push({u:function(s){
      var v=get(s(),expr),key;
      if(tag==='sc-if'){key=!!v;}else{key=JSON.stringify((v||[]).map(function(it){var o={};for(var k in it)if(typeof it[k]!=='function')o[k]=it[k];return o;}));}
      if(key===st.key){st.binds.forEach(function(b){b.u(st.scope||s);});return;}
      st.key=key;st.nodes.forEach(function(x){x.remove();});st.nodes=[];st.binds=[];
      var par=anchor.parentNode;if(!par)return;
      if(tag==='sc-if'){if(v){st.scope=s;st.nodes=mount(kids,par,anchor,s,st.binds);}}
      else{(v||[]).forEach(function(it){var b=[];var sc=function(){var o=Object.create(s());o[as]=it;return o;};st.nodes=st.nodes.concat(mount(kids,par,anchor,sc,b));b.forEach(function(x){x.u(sc);});b.forEach(function(x){x.mounted=true;});st.binds=st.binds.concat(b.map(function(x){return {u:function(){}};}));});}
      st.binds.forEach(function(b){b.u(st.scope||s);});
    }});
    return anchor;
  }
  var el=n.cloneNode(false);
  [].slice.call(n.attributes).forEach(function(a){
    if(a.name.indexOf('hint-')===0){el.removeAttribute(a.name);return;}
    if(!/\{\{/.test(a.value))return;
    var name=a.name,src=a.value;el.removeAttribute(name);
    var m=/^\{\{\s*([\w.]+)\s*\}\}$/.exec(src);
    if(name==='ref'){var done=false;binds.push({u:function(s){if(done)return;done=true;var f=get(s(),m[1]);if(typeof f==='function')setTimeout(function(){f(el);},0);}});return;}
    if(/^on[a-z]+$/.test(name)){var ev=name.slice(2),cur=null;el.addEventListener(ev,function(e){if(cur)cur(e);});binds.push({u:function(s){cur=get(s(),m[1]);}});return;}
    binds.push({u:function(s){var v=src.replace(RE,function(_,p){var x=get(s(),p);return x==null?'':x;});if(el.getAttribute(name)!==v)el.setAttribute(name,v);}});
  });
  [].slice.call(n.childNodes).forEach(function(c){var x=build(c,scope,binds);if(x)el.appendChild(x);});
  return el;
}
window.addEventListener('DOMContentLoaded',function(){
  var tpl=document.getElementById('dc-template'),root=document.getElementById('dc-root');
  var C=(typeof Component!=='undefined')?Component:window.Component;var comp=new C({}),binds=[];
  var vals=comp.renderVals();var scope=function(){return vals;};
  mount([].slice.call(tpl.content.childNodes),root,null,scope,binds);
  comp.__update=function(){vals=comp.renderVals();binds.forEach(function(b){b.u(scope);});};
  binds.forEach(function(b){b.u(scope);});
  setTimeout(function(){if(comp.componentDidMount)comp.componentDidMount();},0);
});
})();
