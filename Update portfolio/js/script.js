
AOS.init({
duration:1000,
once:true
});
/*
var typed = new Typed("#typing",{

strings:[
"Python Full Stack Developer",
"Frontend Developer",
"Flask Developer",
"Web Designer"
],

typeSpeed:70,

backSpeed:40,

loop:true

}); */




window.onload=function(){

setTimeout(function(){

document.getElementById("loader").style.display="none";

},1200);

}  
/*
// Scroll Progress
window.addEventListener("load", () => {

const loader=document.getElementById("loader");

loader.style.opacity="0";

setTimeout(()=>{

loader.remove();

},500);

});  */

window.addEventListener("load", function () {
    const loader = document.getElementById("loader");
    if (loader) {
        loader.style.opacity = "0";
        setTimeout(() => {
            loader.style.display = "none";
        }, 500);
    }
});  

window.addEventListener("scroll",()=>{

let winScroll=document.documentElement.scrollTop;

let height=document.documentElement.scrollHeight-document.documentElement.clientHeight;

let scrolled=(winScroll/height)*100;

document.getElementById("progress-bar").style.width=scrolled+"%";

}); 

// Cursor Glow

const cursor=document.querySelector(".cursor");

document.addEventListener("mousemove",(e)=>{

cursor.style.left=e.clientX+"px";

cursor.style.top=e.clientY+"px";

});

const btn=document.getElementById("theme-toggle");

btn.onclick=()=>{

document.body.classList.toggle("dark");

btn.innerHTML=document.body.classList.contains("dark")?"☀":"🌙";

}
document.querySelector(".menu-btn").onclick=()=>{

document.querySelector("nav ul").classList.toggle("show");

}
