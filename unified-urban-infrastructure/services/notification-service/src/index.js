require("dotenv").config();
const express = require("express");
const app = express();

app.use(express.json());
app.get("/health", (req, res) => res.json({ status: "ok", service: "notification-service" }));

const PORT = process.env.PORT || 4000;
app.listen(PORT, () => console.log("notification-service listening on port " + PORT));
