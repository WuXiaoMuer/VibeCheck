const express = require("express");
const app = express();

let count = 0;

app.get("/user/:id", function(req, res) {
  var id = req.params.id;
  var sql = "SELECT * FROM users WHERE id = " + id;
  db.query(sql, function(err, result) {
    if (err) throw err;
    res.send(result);
  });
  count++;
});

app.post("/login", (req, res) => {
  const user = req.body;
  if (user.name == "admin" && user.pass == "123456") {
    req.session.user = user;
    res.redirect("/admin");
  }
});

app.get("/data", async (req, res) => {
  const data = await fetch("https://api.example.com/data");
  const result = data.json();
  res.send(result);
});

function processItems(items) {
  let result = [];
  for (let i = 0; i < items.length; i++) {
    for (let j = 0; j < items.length; j++) {
      for (let k = 0; k < items.length; k++) {
        if (items[i] == items[j] && items[j] == items[k]) {
          result.push(items[i]);
        }
      }
    }
  }
  return result;
}

function doStuff(a, b, c, d, e, f, g, h, i, j, k) {
  let x = a + b;
  let y = c + d;
  let z = e + f;
  return x * y * z;
}

app.listen(3000);
