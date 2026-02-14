function openPopup() {
    var popup = window.open("", "Popup", "width=400,height=600");
    popup.document.write('<!DOCTYPE html><html lang="pt-br"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Popup</title><style>body{background-color:black;color:white;font-family:Arial,sans-serif;margin:0;padding:0;}img{width:100%;height:auto;}video{width:100%;height:auto;}</style></head><body>');
    popup.document.write('<div class="container"><div class="right-section"><div class="video-container" style="position:relative;"><h2>Guiagem</h2><div id="crosshair" style="position:absolute; top:70%; left:50%; width:360px; height:640px; background-color:transparent; border:2px solid red; transform: translate(-50%, -50%);"><video src="<iframe width="716" height="403" src="https://www.youtube.com/embed/G6zm82F2pbc" title="A New Polyrhythm Experiment Called &quot;Space Pendulum 2&quot;: Harmonic Melodies and Relaxing Polyrhythms" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></video></div></div></div></body></html>');
    popup.document.close();
}

