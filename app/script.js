let body = document.querySelector("body");
let myVideo = document.getElementById("myVideo");

myVideo.style.transform = "rotateY(180deg)";
myVideo.setAttribute("autoplay", true);
myVideo.setAttribute("playsinloine", true);

let stream = navigator.mediaDevices.getUserMedia({video: true});

stream.then(function(rawData) {
  myVideo.srcObject = rawData;
  myVideo.play();
}).catch(function(err){
  alert("Camera error: " + err);
});

