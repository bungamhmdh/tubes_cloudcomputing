async function renderBloom(){
 const selected=document.querySelector('.canvas-element.selected');if(selected)selected.classList.remove('selected');
 const canvas=document.getElementById('bouquetCanvas');const result=await html2canvas(canvas,{backgroundColor:null,scale:2,useCORS:true});
 if(selected)selected.classList.add('selected');return result;
}
document.getElementById('downloadBtn').onclick=async()=>{const canvas=await renderBloom();const a=document.createElement('a');a.download=(document.getElementById('bouquetName').value||'my-bloom')+'.png';a.href=canvas.toDataURL('image/png');a.click()};
document.getElementById('saveBtn').onclick=async function(){
 const button=this;button.disabled=true;button.classList.add('saving');button.innerHTML='<i class="fa-solid fa-cloud-arrow-up"></i> Saving to cloud...';
 try{const canvas=await renderBloom();const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/png'));const form=new FormData();form.append('bouquet',blob,'bouquet.png');form.append('name',document.getElementById('bouquetName').value);
 const response=await fetch('/editor/save',{method:'POST',body:form});const data=await response.json();alert(data.message);if(data.ok)location.href=data.gallery_url;
 }catch(error){alert('Bloomora could not save your bouquet. Please try again.')}finally{button.disabled=false;button.classList.remove('saving');button.innerHTML='<i class="fa-solid fa-cloud-arrow-up"></i> Save My Bloom ♡'}
};
