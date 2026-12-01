// Automatically attach the signed-session CSRF token to browser API calls.
(function(){
  if(!window.fetch || window.__cyberlordFetchPatched) return;
  const nativeFetch=window.fetch.bind(window);
  window.__cyberlordFetchPatched=true;
  window.fetch=(url,options)=>{
    options=options||{};
    const method=String(options.method||"GET").toUpperCase();
    if(["POST","PUT","PATCH","DELETE"].includes(method)){
      const meta=document.querySelector('meta[name="csrf-token"]');
      const token=meta?meta.content:"";
      const headers=new Headers(options.headers||{});
      if(token) headers.set("X-CSRF-Token",token);
      options.headers=headers;
    }
    return nativeFetch(url,options);
  };
})();

async function cyberLordPrepareImage(file){
  if(!/^image\/(png|jpeg|webp)$/.test(file.type)||file.size>25*1024*1024)throw new Error("Use JPG, PNG or WEBP images up to 25 MB each.");
  let bitmap;try{bitmap=await createImageBitmap(file);}catch(e){throw new Error("This image could not be opened. Try JPG, PNG or WEBP.");}
  try{
    let scale=Math.min(1,4096/Math.max(bitmap.width,bitmap.height));
    const canvas=document.createElement("canvas");canvas.width=Math.max(1,Math.round(bitmap.width*scale));canvas.height=Math.max(1,Math.round(bitmap.height*scale));
    const ctx=canvas.getContext("2d");ctx.fillStyle="#ffffff";ctx.fillRect(0,0,canvas.width,canvas.height);ctx.drawImage(bitmap,0,0,canvas.width,canvas.height);
    let quality=0.9, blob=await new Promise(resolve=>canvas.toBlob(resolve,"image/jpeg",quality));
    while(blob&&blob.size>4500000&&quality>0.5){quality-=0.08;blob=await new Promise(resolve=>canvas.toBlob(resolve,"image/jpeg",quality));}
    if(!blob||blob.size>4500000)throw new Error("This image is too large to optimize. Try a smaller image.");
    const data=await new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(String(reader.result).split(",")[1]);reader.onerror=reject;reader.readAsDataURL(blob);});
    return {mime_type:"image/jpeg",data};
  }finally{bitmap.close();}
}
window.cyberLordPrepareImage=cyberLordPrepareImage;

function cyberLordHumanizeScanResult(result) {
 const output=document.createElement("section");
 output.className="scan-results-view";
 const findings=[];
 function collectFindings(value,path){
  if(!value||typeof value!=="object")return;
  if(Array.isArray(value)){
   value.forEach(item=>collectFindings(item,path));
   return;
  }
  if(Array.isArray(value.findings)){
   value.findings.forEach(item=>findings.push({item:item,section:path}));
  }
  Object.keys(value).forEach(key=>{
   if(key!=="findings"&&value[key]&&typeof value[key]==="object"){
    collectFindings(value[key],path?path+" · "+key.replace(/_/g," "):key.replace(/_/g," "));
   }
  });
 }
 collectFindings(result,"");

 let heading="Check completed";
 if(result.status==="source_unavailable"||result.provider_status==="not_connected")heading="This information source is unavailable";
 else if(result.found===true)heading="A possible exposure was reported";
 else if(result.found===false&&result.status==="ok")heading="No exposure was reported by this source";
 else if(findings.length)heading=findings.length+" item"+(findings.length===1?"":"s")+" to review";
 else if(result.cve_matches&&result.cve_matches.length===0)heading="No verified product/version match";

 const title=document.createElement("h4");
 title.className="scan-result-title";
 title.textContent=heading;
 output.appendChild(title);

 const facts=document.createElement("dl");
 facts.className="scan-result-facts";
 const fields=[
  ["target","Target"],["count","Records found"],["subdomain_count","Hostnames found"],
  ["http_status","Website response"],["dmarc_policy","DMARC policy"],["valid","Number format valid"],
  ["region","Number region"],["carrier_hint","Carrier hint"],["reverse_dns","Reverse DNS"],
  ["detected_hints","Technology hints"],["checked_at","Checked at"],["date_compromised","Exposure date"],
  ["total_user_services","Personal accounts reported"],["total_corporate_services","Work accounts reported"]
 ];
 fields.forEach(([key,label])=>{
  if(result[key]===undefined||result[key]===null||result[key]==="")return;
  let value=result[key];
  if(key==="checked_at"){
   const date=new Date(value);
   if(!Number.isNaN(date.getTime()))value=date.toLocaleString();
  }else if(Array.isArray(value)){
   value=value.length?value.join(", "):"None reported";
  }else if(typeof value==="boolean"){
   value=value?"Yes":"No";
  }else if(typeof value==="object"){
   value=JSON.stringify(value);
  }
  const term=document.createElement("dt");
  term.textContent=label;
  const description=document.createElement("dd");
  description.textContent=String(value);
  facts.append(term,description);
 });
 if(result.registration&&typeof result.registration==="object"){
  const registryFacts=[
   ["status","Registry lookup"],["network_name","Network name"],["country","Registry country"],
   ["start_address","Address range starts"],["end_address","Address range ends"]
  ];
  registryFacts.forEach(([key,label])=>{
   let value=result.registration[key];
   if(value===undefined||value===null||value==="")return;
   if(key==="status")value=value==="available"?"Available":"Unavailable";
   const term=document.createElement("dt");
   term.textContent=label;
   const description=document.createElement("dd");
   description.textContent=String(value);
   facts.append(term,description);
  });
 }
 if(facts.childElementCount)output.appendChild(facts);

 if(result.message){
  const message=document.createElement("p");
  message.className="scan-result-message";
  message.textContent=result.message;
  output.appendChild(message);
 }
 const notes=[
  ["Coverage",result.coverage_note||result.coverage],
  ["Limitations",result.scope_note||result.privacy_limit||result.confidence_note||result.note]
 ];
 notes.forEach(([label,note])=>{
  if(!note)return;
  const scope=document.createElement("p");
  scope.className="scan-result-note";
  scope.textContent=label+": "+note;
  output.appendChild(scope);
 });

 if(findings.length){
  const heading=document.createElement("h5");
  heading.className="scan-findings-heading";
  heading.textContent="What to review";
  output.appendChild(heading);
  const list=document.createElement("ul");
  list.className="scan-findings-list";
  findings.forEach(({item,section})=>{
   const row=document.createElement("li");
   const rowHead=document.createElement("div");
   rowHead.className="scan-finding-head";
   const name=document.createElement("strong");
   name.textContent=item.title||"Finding";
   rowHead.appendChild(name);
   if(item.severity){
    const level=document.createElement("span");
    level.className="scan-severity "+String(item.severity).toLowerCase();
    level.textContent=String(item.severity).toUpperCase();
    rowHead.appendChild(level);
   }
   row.appendChild(rowHead);
   if(section){
    const source=document.createElement("small");
    source.className="scan-finding-source";
    source.textContent=section;
    row.appendChild(source);
   }
   if(item.detail){
    const detail=document.createElement("p");
    detail.textContent=item.detail;
    row.appendChild(detail);
   }
   if(item.fix){
    const action=document.createElement("p");
    action.className="scan-finding-action";
    action.textContent="Suggested next step: "+item.fix;
    row.appendChild(action);
   }
   list.appendChild(row);
  });
  output.appendChild(list);
 }

 if(result.sections&&typeof result.sections==="object"){
  const summary=document.createElement("p");
  summary.className="scan-result-message";
  const sectionEntries=Object.entries(result.sections);
  const available=sectionEntries.filter(([,value])=>!value||!value.status||!["error","unavailable","not_available"].includes(value.status)).length;
  summary.textContent="Data sources completed: "+available+" of "+sectionEntries.length+". Open technical evidence to review individual sections.";
  output.appendChild(summary);
 }

 const details=document.createElement("details");
 details.className="scan-technical-details";
 const summary=document.createElement("summary");
 summary.textContent="View technical evidence";
 const pre=document.createElement("pre");
 pre.textContent=JSON.stringify(result,null,2);
 details.append(summary,pre);
 output.appendChild(details);
 return output;
}

document.querySelectorAll(".scan-form").forEach(form=>{
 form.addEventListener("submit",async e=>{
  e.preventDefault(); const button=form.querySelector("button"), card=form.closest(".tool-card"), out=card.querySelector(".result");
  button.disabled=true; button.textContent="Checking…"; card.classList.add("scanning"); out.textContent="⏳ Checking public information. Please wait…";
  try{
   const response=await fetch("/scan/"+form.dataset.tool,{method:"POST",body:new FormData(form),headers:{"X-Requested-With":"fetch"}});
   const data=await response.json(); if(!response.ok) throw new Error(data.error||"Check failed");
   out.replaceChildren(cyberLordHumanizeScanResult(data.result||{}));
  }catch(err){out.textContent="Error: "+err.message;}
  finally{button.disabled=false;button.textContent="Run check";card.classList.remove("scanning");}
 });
});


// Keep scan history compact by default while making the loaded records searchable.
const historyList=document.getElementById("scan-history");
if(historyList){
 const historyRows=Array.from(historyList.querySelectorAll(".history-item"));
 const historyToggle=document.getElementById("history-toggle");
 const historySearch=document.getElementById("history-search");
 const historyTool=document.getElementById("history-tool-filter");
 const historyStatus=document.getElementById("history-status-filter");
 const historyCount=document.getElementById("history-match-count");
 const historyEmpty=document.getElementById("history-no-results");
 let historyExpanded=false;
 const applyHistoryFilters=()=>{
  const query=(historySearch&&historySearch.value||"").trim().toLowerCase();
  const tool=historyTool&&historyTool.value||"";
  const status=historyStatus&&historyStatus.value||"";
  const filtering=Boolean(query||tool||status);
  let matches=0;
  historyRows.forEach((row,index)=>{
   const match=(!query||(row.dataset.search||"").includes(query))
    &&(!tool||row.dataset.tool===tool)
    &&(!status||row.dataset.status===status);
   if(match)matches+=1;
   row.hidden=!match||(!filtering&&!historyExpanded&&index>=5);
  });
  if(historyCount)historyCount.textContent=matches+" of "+historyRows.length+" loaded scans";
  if(historyEmpty)historyEmpty.hidden=matches!==0;
  if(historyToggle){
   historyToggle.hidden=historyRows.length<=5||filtering;
   historyToggle.setAttribute("aria-expanded",String(historyExpanded));
   historyToggle.textContent=historyExpanded?"Show fewer scans":"See all "+historyRows.length+" recent scans";
  }
 };
 if(historySearch)historySearch.addEventListener("input",applyHistoryFilters);
 [historyTool,historyStatus].forEach(control=>{
  if(control)control.addEventListener("change",applyHistoryFilters);
 });
 if(historyToggle)historyToggle.addEventListener("click",()=>{
  historyExpanded=!historyExpanded;
  applyHistoryFilters();
 });
 applyHistoryFilters();
}


// Expand/collapse the full tool catalogue while keeping the dashboard compact.
const toolsToggle=document.getElementById("tools-toggle");
if(toolsToggle){
  toolsToggle.addEventListener("click",()=>{
    const expanded=toolsToggle.getAttribute("aria-expanded")==="true";
    document.querySelectorAll(".tool-extra").forEach(card=>card.hidden=expanded);
    toolsToggle.setAttribute("aria-expanded",String(!expanded));
    toolsToggle.textContent=expanded
      ? "View all security tools"
      : "Show fewer tools";
  });
}

// Copy public payment destinations and bank account numbers with a clear confirmation.
document.querySelectorAll(".copy-value").forEach(button=>{
  button.addEventListener("click",async()=>{
    const value=button.dataset.copy||"";
    const original=button.textContent;
    try{
      await navigator.clipboard.writeText(value);
      button.textContent="Copied";
      setTimeout(()=>button.textContent=original,1400);
    }catch(error){
      button.textContent="Copy unavailable";
      setTimeout(()=>button.textContent=original,1600);
    }
  });
});


// Scan progress markup + AI typing indicator (academy-upgrades).
document.querySelectorAll(".tool-card").forEach(card=>{
  const form=card.querySelector(".scan-form"); if(!form) return;
  const body=document.createElement("div");
  body.innerHTML='<div class="scan-progress" aria-hidden="true"></div><div class="scan-card-indicator"><span class="spinner" aria-hidden="true"></span>Scanning, please wait…</div>';
  form.after(body);
});

// Academy exercise: show one question at a time while preserving all answers for submit.
(function(){
  document.querySelectorAll("[data-quiz-form]").forEach(form=>{
    const card=form.closest(".lesson-quiz")||form.parentElement;
    const questions=[...form.querySelectorAll("[data-quiz-question]")];
    const navigation=card.querySelectorAll("[data-quiz-jump]");
    const progressTrack=card.querySelector(".quiz-progress-track");
    const progressFill=card.querySelector("[data-quiz-progress]");
    const prev=form.querySelector("[data-quiz-prev]");
    const next=form.querySelector("[data-quiz-next]");
    const submit=form.querySelector("[data-quiz-submit]");
    const status=card.querySelector("[data-quiz-status]");
    if(!questions.length) return;
    let index=0;
    function isAnswered(i){
      return Boolean(questions[i].querySelector("input[type='radio']:checked"));
    }
    function render(){
      questions.forEach((question,i)=>{ question.hidden=i!==index; });
      const answered=questions.reduce((count,question,i)=>count+Number(isAnswered(i)),0);
      if(progressFill)progressFill.style.width=((index+1)/questions.length*100)+"%";
      if(progressTrack)progressTrack.setAttribute("aria-valuenow",String(index+1));
      prev.disabled=index===0;
      next.hidden=index===questions.length-1;
      submit.hidden=index!==questions.length-1;
      navigation.forEach((button,i)=>{
        const answered=isAnswered(i);
        const state=button.querySelector("[data-quiz-answer-state]");
        if(answered)button.classList.add("is-answered");
        else button.classList.remove("is-answered");
        if(state)state.textContent=answered?"Answered":"Not answered";
        if(i===index)button.setAttribute("aria-current","step");
        else button.removeAttribute("aria-current");
      });
      if(status) status.textContent="Question "+(index+1)+" of "+questions.length+" · "+answered+" answered";
    }
    function go(i,focusQuestion){
      index=Math.max(0,Math.min(questions.length-1,i));
      render();
      if(focusQuestion){
        const heading=questions[index].querySelector("h3");
        if(heading){heading.tabIndex=-1;heading.focus();}
      }
    }
    prev.addEventListener("click",()=>go(index-1));
    next.addEventListener("click",()=>go(index+1));
    navigation.forEach(button=>button.addEventListener("click",()=>{
      go(Number(button.dataset.quizJump),true);
    }));
    form.addEventListener("change",render);
    form.addEventListener("submit",event=>{
      const unanswered=questions.findIndex((question,i)=>!isAnswered(i));
      if(unanswered<0)return;
      event.preventDefault();
      go(unanswered,true);
      if(status)status.textContent="Question "+(unanswered+1)+" of "+questions.length+" needs an answer before you submit.";
    });
    render();
  });
})();

// CyberLord AI support chat: conversations are sent to the authenticated Flask backend.
(()=>{
  const panel=document.getElementById("cl-ai-panel");
  const open=document.getElementById("cl-ai-open");
  const close=document.getElementById("cl-ai-close");
  const form=document.getElementById("cl-ai-form");
  const input=document.getElementById("cl-ai-input");
  const messagesEl=document.getElementById("cl-ai-messages");
  if(!panel||!open||!form)return;
  const history=[];
  const chatKey="cl-ai-main-chat";
  const initialMessages=messagesEl.innerHTML;
  const options=()=>messagesEl.querySelector(".cl-ai-options");
  const composeStatus=document.getElementById("cl-ai-compose-status");
  const attachBtn=document.getElementById("cl-ai-attach");
  const imageInput=document.getElementById("cl-ai-image");
  const clearButton=document.getElementById("cl-ai-clear");
  let selectedFiles=[];
  let sending=false;
  const scroll=()=>{messagesEl.scrollTop=messagesEl.scrollHeight};
  const saveHistory=()=>{
    try{
      sessionStorage.setItem(chatKey,JSON.stringify(history.slice(-40).map(({role,content})=>({role,content}))));
    }catch(error){
      console.warn("CyberLord AI chat history could not be saved for this browser session.",error);
    }
  };
  const restoreHistory=()=>{
    try{
      const saved=JSON.parse(sessionStorage.getItem(chatKey)||"[]");
      if(!Array.isArray(saved))return;
      saved.forEach(message=>{
        if(!message||!["user","assistant"].includes(message.role)||typeof message.content!=="string")return;
        history.push({role:message.role,content:message.content});
        bubble(message.content,message.role==="user"?"user":"bot");
      });
      const optionList=options();
      if(history.length&&optionList)optionList.hidden=true;
    }catch(error){
      console.warn("CyberLord AI chat history could not be restored.",error);
    }
  };

  const linkify=(el)=>{
    // Escape-first: bubble() uses textContent, so re-scan and wrap URLs as links safely.
    const txt = el.textContent;
    if(!/https?:\/\//.test(txt)) return;
    el.textContent = "";
    txt.split(/(https?:\/\/[^\s)]+)/g).forEach(part=>{
      if(/^https?:\/\//.test(part)){
        const a=document.createElement("a");a.href=part;a.target="_blank";a.rel="noopener noreferrer";a.textContent=part;
        el.appendChild(a);
      } else {
        el.appendChild(document.createTextNode(part));
      }
    });
  };
  const bubble=(text,role)=>{
    // Reuse the live voice bubble so a spoken question already shown
    // as text before sending is not added twice.
    if (role === "user") {
      var pending = messagesEl.querySelector("[data-voice-pending='1']");
      if (pending && pending.textContent === text) {
        pending.removeAttribute("data-voice-pending");
        return pending;
      }
    }
    const el=document.createElement("div");
    el.className="cl-ai-message "+role;
    el.textContent=text;
    messagesEl.appendChild(el);if(role==="bot")linkify(el);scroll();return el;
  };
  const renderGeneratedMedia=(data, target)=>{
    (data.generated_files||[]).forEach(file=>{
      const wrap=document.createElement("div"),a=document.createElement("a");
      a.href="data:"+(file.mime_type||"application/octet-stream")+";base64,"+file.data;
      a.download=file.filename||"cyberlord-file";a.textContent="⬇ Download "+(file.filename||"file");
      a.className="cl-ai-image-download";wrap.appendChild(a);target.appendChild(wrap);
    });
    (data.generated_videos||[]).forEach(video=>{
      const wrap=document.createElement("div"),el=document.createElement("video");
      const src="data:"+(video.mime_type||"video/mp4")+";base64,"+video.data;
      el.controls=true;el.preload="metadata";el.src=src;el.style.width="100%";el.style.maxWidth="560px";el.style.borderRadius="12px";
      const dl=document.createElement("a");dl.href=src;dl.download=video.filename||"cyberlord-video.mp4";dl.textContent="Download video";dl.className="cl-ai-image-download";
      wrap.appendChild(el);wrap.appendChild(dl);target.appendChild(wrap);
    });
    if(data.file_generation_note) bubble(data.file_generation_note,"bot");
    if(data.video_generation_note) bubble(data.video_generation_note,"bot");
    if(data.video_generation_job_id) watchAgnesVideo(data.video_generation_job_id,target);
  };
  const renderSourceLinks=(data,target)=>{
    const sources=Array.isArray(data.source_links)?data.source_links:[];
    const links=sources.map(source=>{
      if(!source||typeof source!=="object")return null;
      let url;
      try{url=new URL(source.url||"");}catch(error){return null;}
      if(url.protocol!=="https:"||url.username||url.password)return null;
      return {url:url.href,title:String(source.title||url.hostname).slice(0,160)};
    }).filter(Boolean);
    if(!links.length)return;
    const section=document.createElement("section");
    section.className="ai-source-links";
    const heading=document.createElement("strong");
    heading.textContent="Sources";
    const list=document.createElement("ul");
    links.forEach(source=>{
      const item=document.createElement("li"),link=document.createElement("a");
      link.href=source.url;link.target="_blank";link.rel="noopener noreferrer";link.textContent=source.title;
      item.appendChild(link);list.appendChild(item);
    });
    section.append(heading,list);target.appendChild(section);
  };
  async function watchAgnesVideo(jobId,target){
    const status=bubble("Building your video…","bot");
    for(let attempt=0;attempt<1800;attempt++){
      try{
        const response=await fetch("/api/agnes-video/"+encodeURIComponent(jobId));
        const job=await response.json();
        if(!response.ok)throw new Error(job.error||"Could not read video status.");
        status.textContent=(job.message||"Building your video…")+" ("+(job.progress||0)+"%)";
        if(job.status==="completed"){
          const wrap=document.createElement("div"),video=document.createElement("video");
          video.controls=true;video.preload="metadata";video.src=job.preview_url;video.style.width="100%";video.style.maxWidth="560px";video.style.borderRadius="12px";
          const link=document.createElement("a");link.href=job.download_url;link.download="cyberlord-generated-video.mp4";link.textContent="Download video";link.className="cl-ai-image-download";
          wrap.appendChild(video);wrap.appendChild(link);target.appendChild(wrap);status.textContent="Your video is ready.";scroll();return;
        }
        if(job.status==="failed"){status.textContent="Video generation failed: "+(job.error||"Please try again.");return;}
      }catch(error){status.textContent=error.message||"Unable to check video progress.";return;}
      await new Promise(resolve=>setTimeout(resolve,2000));
    }
    status.textContent="Video generation is taking longer than expected. You can send the request again later.";
  }
  const toggle=(show)=>{
    panel.hidden=!show;open.setAttribute("aria-expanded",String(show));
    if(show)input.focus();
  };
  restoreHistory();
  open.addEventListener("click",()=>toggle(panel.hidden));
  close.addEventListener("click",()=>toggle(false));
  if(clearButton)clearButton.addEventListener("click",()=>{
    if(sending)return;
    history.length=0;
    try{sessionStorage.removeItem(chatKey);}catch(error){console.warn("CyberLord AI chat history could not be cleared.",error);}
    selectedFiles=[];
    if(imageInput)imageInput.value="";
    if(attachBtn)attachBtn.textContent="＋";
    if(composeStatus)composeStatus.textContent="";
    messagesEl.innerHTML=initialMessages;
    scroll();
    input.focus();
  });
  messagesEl.addEventListener("click",event=>{
    const btn=event.target.closest(".cl-ai-options button");
    if(btn)send(btn.dataset.question||btn.textContent);
  });
  document.querySelectorAll("[data-ai-guide]").forEach(btn=>{
    btn.addEventListener("click",()=>{toggle(true);send(btn.dataset.aiGuide||btn.textContent);});
  });
  async function cyberLordJSON(url, body){const r=await fetch(url,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});const d=await r.json();if(!r.ok)throw new Error(d.error||"Request failed.");return d;}
  function cyberLordPutPart(url, blob){return new Promise((resolve,reject)=>{const x=new XMLHttpRequest();x.open("PUT",url);x.onload=()=>{if(x.status>=200&&x.status<300){const etag=x.getResponseHeader("ETag");etag?resolve(etag):reject(new Error("Storage did not return an upload receipt. Check B2 CORS exposes ETag."));}else reject(new Error("File upload failed (HTTP "+x.status+")."));};x.onerror=()=>reject(new Error("Upload interrupted. Check your connection and try again."));x.send(blob);});}
  async function cyberLordLargeFile(file, question){
    const ext=(file.name.split(".").pop()||"").toLowerCase();const mime=file.type||({docx:"application/vnd.openxmlformats-officedocument.wordprocessingml.document",xlsx:"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",pptx:"application/vnd.openxmlformats-officedocument.presentationml.presentation",txt:"text/plain",md:"text/markdown",csv:"text/csv"}[ext]||"application/octet-stream");
    const init=await cyberLordJSON("/api/large-upload/initiate",{filename:file.name,mime_type:mime,size:file.size});const parts=[];const count=Math.ceil(file.size/init.part_size);
    for(let i=0;i<count;i++){const signed=await cyberLordJSON("/api/large-upload/sign-part",{key:init.key,upload_id:init.upload_id,part_number:i+1});parts.push({PartNumber:i+1,ETag:await cyberLordPutPart(signed.url,file.slice(i*init.part_size,Math.min(file.size,(i+1)*init.part_size)))});}
    await cyberLordJSON("/api/large-upload/complete",{key:init.key,upload_id:init.upload_id,parts});return cyberLordJSON("/api/large-upload/analyse",{key:init.key,question:question||"Analyse this file carefully. Explain its important contents and limitations."});
  }
  async function cyberLordAttachment(file, question){
    const ext=(file.name.split(".").pop()||"").toLowerCase();
    if(file.type.startsWith("image/")){const image=await cyberLordPrepareImage(file);return {image};}
    if(file.type.startsWith("audio/") || ["mp3","wav","m4a","ogg"].includes(ext)){
      if(file.size>25*1024*1024)return cyberLordLargeFile(file,question||"Transcribe and analyse this audio.");
      const fd=new FormData();fd.append("audio",file,file.name);const r=await fetch("/api/super-mode/transcribe-audio",{method:"POST",body:fd});const d=await r.json();if(!r.ok)throw new Error(d.error||"Audio transcription failed.");return {text:"Voice note transcription ("+file.name+"):\n"+d.transcript};
    }
    if(["mp4","mov","webm","mpeg","mpg"].includes(ext)||file.size>20*1024*1024)return cyberLordLargeFile(file,question||"Analyse this video or file carefully and summarise the important content.");
    const fd=new FormData();fd.append("document",file,file.name);fd.append("question",question||"Read and analyse this file. Summarise its important contents.");const r=await fetch("/api/super-mode/analyse-document",{method:"POST",body:fd});const d=await r.json();if(!r.ok)throw new Error(d.error||"Document analysis failed.");return {text:"File analysis ("+file.name+"):\n"+(d.analysis||d.text||"")};
  }
  async function send(text, images, files){
    text=(text||"").trim(); images=images||[]; files=files||[];
    if(sending||(!text && !images.length && !files.length))return;
    if(!text)text=images.length?"Please analyse the attached picture and explain what you can see.":"Please analyse the attached file.";
    sending=true;
    const submit=form.querySelector('button[type="submit"]');
    if(submit)submit.disabled=true;
    if(attachBtn)attachBtn.disabled=true;
    form.querySelectorAll(".voice-toggle, [data-mic-btn]").forEach(button=>button.disabled=true);
    input.disabled=true;
    if(clearButton)clearButton.disabled=true;
    const optionList=options();
    if(optionList)optionList.hidden=true;
    if(composeStatus)composeStatus.textContent=files.length?files.length+" attachment(s) selected.":"";
    bubble(text,"user");history.push({role:"user",content:text,images:images});saveHistory();
    const pending=bubble("Thinking…","bot");
    const typing=document.createElement("span");typing.className="cl-ai-typing";
    for(let i=0;i<3;i++){typing.appendChild(document.createElement("span"));}
    pending.textContent="";pending.appendChild(typing);
    try{
      if(files.length){
        for(const file of files){pending.textContent="Reading "+file.name+"…";const result=await cyberLordAttachment(file,text);if(result.image){images.push(result.image);}else if(result.text){text+="\n\n"+result.text;history[history.length-1].content=text;}else if(result.analysis){text+="\n\nFile analysis ("+file.name+"):\n"+result.analysis;history[history.length-1].content=text;}}
      }
      const ytMatch=/\b(youtube|youtube video|video on youtube)\b/i.test(text);
      if(ytMatch){try{pending.textContent="Researching YouTube…";const yt=await cyberLordJSON("/api/super-mode/youtube",{query:text});pending.remove();const answer=yt.summary||((yt.items||[]).map(v=>v.title+" — "+v.channel+"\n"+v.url).join("\n\n"))||yt.message||"No YouTube results were returned.";bubble(answer,"bot");history.push({role:"assistant",content:answer});saveHistory();if(composeStatus)composeStatus.textContent="";return;}catch(ytErr){if(pending.isConnected)pending.remove();bubble("YouTube research: "+ytErr.message,"bot");history.push({role:"assistant",content:"YouTube research: "+ytErr.message});saveHistory();if(composeStatus)composeStatus.textContent="";return;}}
      const res=await fetch("/api/ai-assistant",{method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify({persona:"main",messages:history.slice(-12)})});
      const data=await res.json().catch(()=>({}));
      if(!res.ok)throw new Error(data.error||"The assistant is temporarily unavailable.");
      pending.remove();
      const reply=typeof data.reply==="string"&&data.reply.trim()?data.reply:"The assistant returned an empty reply. Please try asking again.";
      bubble(reply,"bot");history.push({role:"assistant",content:reply});
      saveHistory();
      renderSourceLinks(data,messagesEl);
      if(data.image_generation_note) bubble(data.image_generation_note,"bot");
      if(Array.isArray(data.generated_images)&&data.generated_images.length){
        data.generated_images.forEach(im=>{const wrap=document.createElement("div");const src="data:"+(im.mime_type||"image/png")+";base64,"+im.data;const el=document.createElement("img");el.alt="Generated by CyberLord";el.src=src;el.style.maxWidth="100%";el.style.borderRadius="12px";const dl=document.createElement("a");dl.href=src;dl.download="cyberlord-generated-image.png";dl.textContent="Download image";dl.className="cl-ai-image-download";wrap.appendChild(el);wrap.appendChild(dl);messagesEl.appendChild(wrap);});
      }
      renderGeneratedMedia(data,messagesEl);
      if(Array.isArray(data.images)&&data.images.length){
        const grid=document.createElement("div");grid.className="cl-ai-images";
        data.images.forEach(img=>{
          const a=document.createElement("a");a.href=img.url||"#";a.target="_blank";a.rel="noopener noreferrer";
          const im=document.createElement("img");im.src=img.thumb||img.url;im.alt=img.title||"image";im.loading="lazy";
          a.appendChild(im);grid.appendChild(a);
        });
        messagesEl.appendChild(grid);scroll();
      }
      if(composeStatus)composeStatus.textContent="";
    }catch(err){
        const lastMessage=history[history.length-1];
        if(lastMessage&&lastMessage.role==="user")history.pop();
      saveHistory();
      if(files.length){
        selectedFiles=files;
        if(attachBtn)attachBtn.textContent="＋ "+files.length;
      }
      if(!input.value)input.value=text;
      pending.textContent=err.message||"Something went wrong. Please try again.";
      if(composeStatus)composeStatus.textContent="Your message is ready to retry.";
    }finally{
      sending=false;
      if(submit)submit.disabled=false;
      if(attachBtn)attachBtn.disabled=false;
      form.querySelectorAll(".voice-toggle, [data-mic-btn]").forEach(button=>button.disabled=false);
      input.disabled=false;
      if(clearButton)clearButton.disabled=false;
      input.focus();
      scroll();
    }
  }
  if(attachBtn&&imageInput)attachBtn.addEventListener("click",()=>imageInput.click());
  if(imageInput)imageInput.addEventListener("change",()=>{
    const files=Array.from(imageInput.files||[]);
    selectedFiles=files.slice(0,4);
    if(attachBtn)attachBtn.textContent=selectedFiles.length?"＋ "+selectedFiles.length:"＋";
    if(composeStatus)composeStatus.textContent=(files.length>4?"Only the first 4 files are attached. ":"")+selectedFiles.map(file=>file.name).join(", ");
    imageInput.value="";
  });
  if(input)input.addEventListener("input",()=>{
    input.style.height="auto";
    input.style.height=Math.min(input.scrollHeight,140)+"px";
  });
  form.addEventListener("submit",e=>{
    e.preventDefault();
    const value=input.value;
    input.value="";
    input.style.height="auto";
    const files=selectedFiles;
    selectedFiles=[];
    if(attachBtn)attachBtn.textContent="＋";
    send(value,[],files);
  });
  input.addEventListener("keydown",event=>{
    if(event.key==="Enter"&&!event.shiftKey){event.preventDefault();form.requestSubmit();}
  });
  const launchQuestion=new URLSearchParams(window.location.search).get("ask");
  if(launchQuestion){toggle(true);send(launchQuestion);window.history.replaceState({},document.title,window.location.pathname+window.location.hash);}
})();

// Academy tutor: per-lesson questions go to /api/ai-assistant with lesson_slug for context.
(function(){
  document.querySelectorAll(".tutor-form").forEach(form=>{
    const card=form.closest(".tutor-card"); if(!card) return;
    const slug=card.dataset.lesson||"";
    const box=card.querySelector(".tutor-messages");
    const input=form.querySelector('input[type="text"]');
    const imageInput=form.querySelector(".tutor-image-input");
    const attachBtn=form.querySelector(".tutor-image-attach");
    const submit=form.querySelector('button[type="submit"]');
    let busy=false;
    let limitReached=false;
    let attachmentStatus=card.querySelector(".tutor-attachment-status");
    if(!attachmentStatus){
      attachmentStatus=document.createElement("small");
      attachmentStatus.className="tutor-attachment-status";
      attachmentStatus.setAttribute("role","status");
      attachmentStatus.setAttribute("aria-live","polite");
      form.after(attachmentStatus);
    }
    let selectedImages=[];
    function add(text,role){
      // Reuse the live voice bubble so a spoken question already shown
      // as text before sending is not added twice.
      if (role === "user") {
        var pending = box.querySelector("[data-voice-pending='1']");
        if (pending && pending.textContent === text) {
          pending.removeAttribute("data-voice-pending");
          return pending;
        }
      }
      const el=document.createElement("div");
      el.className="tutor-msg "+role; el.textContent=text;
      box.appendChild(el); box.scrollTop=box.scrollHeight;
      return el;
    }
    function renderGeneratedMedia(data,target){
      (data.generated_files||[]).forEach(file=>{const a=document.createElement("a");a.href="data:"+(file.mime_type||"application/octet-stream")+";base64,"+file.data;a.download=file.filename||"cyberlord-file";a.textContent="⬇ Download "+(file.filename||"file");a.className="cl-ai-image-download";target.appendChild(a);});
      (data.generated_videos||[]).forEach(video=>{const wrap=document.createElement("div"),el=document.createElement("video"),src="data:"+(video.mime_type||"video/mp4")+";base64,"+video.data;el.controls=true;el.preload="metadata";el.src=src;el.style.width="100%";el.style.maxWidth="560px";el.style.borderRadius="12px";const a=document.createElement("a");a.href=src;a.download=video.filename||"cyberlord-video.mp4";a.textContent="Download video";a.className="cl-ai-image-download";wrap.appendChild(el);wrap.appendChild(a);target.appendChild(wrap);});
      if(data.file_generation_note)add(data.file_generation_note,"bot");if(data.video_generation_note)add(data.video_generation_note,"bot");
      if(data.video_generation_job_id)watchTutorAgnesVideo(data.video_generation_job_id,target);
    }
    async function watchTutorAgnesVideo(jobId,target){
      const status=add("Building your video…","bot");
      for(let attempt=0;attempt<1800;attempt++){
        try{
          const response=await fetch("/api/agnes-video/"+encodeURIComponent(jobId));const job=await response.json();
          if(!response.ok)throw new Error(job.error||"Could not read video status.");
          status.textContent=(job.message||"Building your video…")+" ("+(job.progress||0)+"%)";
          if(job.status==="completed"){
            const wrap=document.createElement("div"),video=document.createElement("video");video.controls=true;video.preload="metadata";video.src=job.preview_url;video.style.width="100%";video.style.maxWidth="560px";video.style.borderRadius="12px";
            const link=document.createElement("a");link.href=job.download_url;link.download="cyberlord-generated-video.mp4";link.textContent="Download video";link.className="cl-ai-image-download";wrap.appendChild(video);wrap.appendChild(link);target.appendChild(wrap);status.textContent="Your video is ready.";return;
          }
          if(job.status==="failed"){status.textContent="Video generation failed: "+(job.error||"Please try again.");return;}
        }catch(error){status.textContent=error.message||"Unable to check video progress.";return;}
        await new Promise(resolve=>setTimeout(resolve,2000));
      }
      status.textContent="Video generation is taking longer than expected.";
    }
    function readSelected(files){
      return Promise.all(Array.from(files||[]).slice(0,4).map(file=>{
        return cyberLordPrepareImage(file);
      }));
    }
    if(attachBtn&&imageInput){
      attachBtn.addEventListener("click",()=>imageInput.click());
      imageInput.addEventListener("change",async()=>{
        try{
          const files=Array.from(imageInput.files||[]).slice(0,4);
          selectedImages=await readSelected(files);
          attachBtn.textContent=selectedImages.length?"📎 "+selectedImages.length:"📎 Image";
          attachmentStatus.textContent=selectedImages.length?selectedImages.length+" image(s) ready: "+files.map(file=>file.name).join(", "):"";
        }catch(err){
          selectedImages=[];
          attachmentStatus.textContent=err.message||"This image could not be prepared. Please try another file.";
        }
        imageInput.value="";
      });
    }
    form.addEventListener("submit",async e=>{
      e.preventDefault();
      if(busy||limitReached)return;
      let text=(input.value||"").trim();const images=selectedImages;selectedImages=[];if(attachBtn)attachBtn.textContent="📎 Image";
      if(!text&&!images.length) return;
      if(!text)text="Please analyse the attached picture and explain what you can see.";
      busy=true;
      if(submit)submit.disabled=true;
      if(attachBtn)attachBtn.disabled=true;
      form.querySelectorAll(".voice-toggle, [data-mic-btn]").forEach(button=>button.disabled=true);
      input.disabled=true;
      attachmentStatus.textContent="";
      add(text,"user"); input.value="";
      const pending=add("Thinking…","bot");
      try{
        const res=await fetch("/api/ai-assistant",{method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify({persona:"tutor",lesson_slug:slug,messages:[{role:"user",content:text,images:images}]})});
        const data=await res.json().catch(()=>({}));
        if(!res.ok){
          if(res.status===429&&data.tutor_remaining===0){
            limitReached=true;
            var lock=card.querySelector(".tutor-lock")||document.getElementById("tutor-lock");
            if(lock) lock.hidden=false;
          }
          throw new Error(data.error||"The tutor is temporarily unavailable.");
        }
        pending.remove();
        add(data.reply,"bot");
        if(data.image_generation_note) add(data.image_generation_note,"bot");
        if(Array.isArray(data.generated_images)) data.generated_images.forEach(im=>{const wrap=document.createElement("div"),src="data:"+(im.mime_type||"image/png")+";base64,"+im.data,pic=document.createElement("img");pic.src=src;pic.alt="Generated by CyberLord Tutor";pic.style.maxWidth="100%";pic.style.borderRadius="12px";const dl=document.createElement("a");dl.href=src;dl.download="cyberlord-tutor-image.png";dl.textContent="Download image";dl.className="cl-ai-image-download";wrap.appendChild(pic);wrap.appendChild(dl);box.appendChild(wrap);});
        renderGeneratedMedia(data,box);
      }catch(err){
        if(!limitReached){
          selectedImages=images;
          input.value=text;
          attachmentStatus.textContent=images.length?images.length+" image(s) ready to retry.":"";
        }
        pending.textContent=err.message||"Something went wrong. Please try again.";
      }finally{
        busy=false;
        input.disabled=limitReached;
        if(submit)submit.disabled=limitReached;
        if(attachBtn)attachBtn.disabled=limitReached;
        form.querySelectorAll(".voice-toggle, [data-mic-btn]").forEach(button=>button.disabled=limitReached);
      }
    });
  });
})();
