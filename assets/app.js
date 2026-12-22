"use strict";
const menu = document.querySelector(".menu-toggle"), nav = document.querySelector(".nav");
if (menu && nav) {
  menu.addEventListener("click", () => {
    const open = menu.getAttribute("aria-expanded") !== "true";
    menu.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("open", open);
    menu.textContent = open ? "Close" : "Menu";
  });
  nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
    menu.setAttribute("aria-expanded", "false");nav.classList.remove("open");menu.textContent="Menu";
  }));
}
document.querySelectorAll(".play").forEach(button => {
  button.addEventListener("click", () => {
    const img=button.parentElement.querySelector("img");
    const playing=button.getAttribute("aria-pressed")==="true";
    img.src=playing?img.dataset.still:img.dataset.animation;
    button.setAttribute("aria-pressed", String(!playing));
    button.textContent=playing?"▶ Play demo":"■ Stop demo";
  });
});
const filters=document.querySelectorAll("[data-project-filter]");
if (filters.length) {
  const projects=[...document.querySelectorAll("[data-project-topic]")];
  function filterProjects(topic) {
    filters.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.projectFilter===topic)));
    projects.forEach(p=>p.hidden=topic!=="all" && p.dataset.projectTopic!==topic);
  }
  filters.forEach(b=>b.addEventListener("click",()=>filterProjects(b.dataset.projectFilter)));
  const topic=new URLSearchParams(window.location.search).get("topic");
  if ([...filters].some(b=>b.dataset.projectFilter===topic)) filterProjects(topic);
}
const pubSearch=document.querySelector("#pub-search");
if(pubSearch){
  const yearSelect=document.querySelector("#pub-year"),topicSelect=document.querySelector("#pub-topic"),count=document.querySelector("#pub-count"),empty=document.querySelector("#pub-empty");
  const years=[...document.querySelectorAll(".year-section")];
  const normalize=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replaceAll("ı","i");
  function update(){
    const q=normalize(pubSearch.value.trim()), year=yearSelect.value, topic=topicSelect.value;
    let shown=0;
    years.forEach(section=>{
      let yearCount=0;
      section.querySelectorAll(".paper").forEach(row=>{
        const match=(year==="all"||row.dataset.year===year)&&(topic==="all"||row.dataset.topic===topic)&&(!q||normalize(row.textContent).includes(q));
        row.hidden=!match;if(match){shown++;yearCount++}
      });
      section.hidden=yearCount===0;
    });
    count.textContent=shown+" publication"+(shown===1?"":"s")+" shown";
    empty.hidden=shown!==0;
  }
  [pubSearch,yearSelect,topicSelect].forEach(el=>el.addEventListener("input",update));update();
}
