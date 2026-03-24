async function analyze() {
  const log = document.getElementById("logInput").value;
  const res = await fetch("/analyze", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({log})
  });
  const data = await res.json();
  document.getElementById("output").innerText =
    "Explanation:\n" + data.explanation + "\n\nFix:\n" + data.fix;
}
