// 1. Alert Button
document.getElementById("alertBtn").addEventListener("click", () => {
    alert("Hello JavaScript!");
});

// 2. Input → Paragraph
document.getElementById("showBtn").addEventListener("click", () => {
    document.getElementById("output").innerText =
        document.getElementById("textInput").value;
});

// 3. Mouse enter div
document.getElementById("box").addEventListener("mouseenter", () => {
    document.getElementById("box").style.background = "yellow";
});

// 4. Print numbers 1-10
function printNumbers(){
    for(let i=1;i<=10;i++) console.log(i);
}
printNumbers();

// 5. Promise resolves after 2 seconds
new Promise(resolve => {
    setTimeout(()=>resolve("Done!"),2000);
}).then(console.log);

// 6. Hide element
document.getElementById("hideBtn").addEventListener("click", () => {
    document.getElementById("toHide").style.display = "none";
});

// 7. Display names
const names = ["Alice", "Bob", "John"];
names.forEach(n => {
    document.getElementById("nameList").innerHTML += `<li>${n}</li>`;
});

// 8. Change heading text
document.getElementById("changeHeadingBtn").addEventListener("click", () => {
    document.getElementById("heading").innerText = "Welcome";
});

// 9. Fetch joke
async function getJoke(){
    const res = await fetch("https://official-joke-api.appspot.com/random_joke");
    const data = await res.json();
    console.log(data.setup + " - " + data.punchline);
}
getJoke();

// 10. Increase text size
document.getElementById("bigBtn").addEventListener("click", () => {
    document.getElementById("bigPara").style.fontSize = "30px";
});

// 11. Counter
let num = 0;
document.getElementById("incBtn").addEventListener("click", () => {
    num++;
    document.getElementById("count").innerText = num;
});
document.getElementById("decBtn").addEventListener("click", () => {
    num--;
    document.getElementById("count").innerText = num;
});

// 12. Random background
document.getElementById("colorBtn").addEventListener("click", () => {
    document.body.style.background =
        "#" + Math.floor(Math.random()*16777215).toString(16);
});

// 13. Promise number > 10
function checkNumber(n){
    return new Promise((resolve, reject) => {
        if(n > 10) resolve("Success");
        else reject("Number too small");
    });
}
checkNumber(12).then(console.log).catch(console.log);

// 14. To-do list
document.getElementById("todoBtn").addEventListener("click", () => {
    const item = document.getElementById("todoInput").value;
    if(item){
        document.getElementById("todoList").innerHTML += `<li>${item}</li>`;
        document.getElementById("todoInput").value = "";
    }
});

// 15. Change all li color
document.getElementById("blueBtn").addEventListener("click", () => {
    document.querySelectorAll("li").forEach(li => {
        li.style.color = "blue";
    });
});

// 16. Date & time
document.getElementById("date").innerText = new Date().toString();

// 17. Toggle paragraph
document.getElementById("toggleBtn").addEventListener("click", () => {
    const p = document.getElementById("toggleP");
    p.style.display = (p.style.display === "none") ? "block" : "none";
});

// 18. Pokémon fetch
document.getElementById("pokeBtn").addEventListener("click", async () => {
    const res = await fetch("https://pokeapi.co/api/v2/pokemon/1");
    const data = await res.json();
    document.getElementById("poke").innerText = data.name;
});

// 19. Add image
document.getElementById("imgBtn").addEventListener("click", () => {
    const img = document.createElement("img");
    img.src = "https://via.placeholder.com/150";
    document.getElementById("imgHolder").appendChild(img);
});

// 20. Display pressed key
document.addEventListener("keydown", e => {
    document.getElementById("key").innerText = "You pressed: " + e.key;
});

