const gunman = [
    "   __  ",
    " _|__|_",
    "b (@@) ",
    " V|~~|>",
    "  //T| "
];

function displayGunman() {
    document.getElementById('gunman').textContent = gunman.join('\n');
}

function updateClock() {
    const now = new Date();
    const time = now.toLocaleTimeString('ja-JP', {
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
    document.getElementById('clock').textContent = time;
}

// 初期表示
displayGunman();
updateClock();

// 1秒ごとに時計を更新
setInterval(updateClock, 1000);
