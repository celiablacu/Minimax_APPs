import { useState } from "react";
import "./App.css";

export default function App() {
  const [board, setBoard] = useState(Array(9).fill(" "));
  const [loading, setLoading] = useState(false);

  const move = async (index) => {
    if (board[index] !== " " || loading) return;

    setLoading(true);

    const res = await fetch("http://127.0.0.1:5000/move", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ board, pos: index }),
    });

    const data = await res.json();
    setBoard(data);
    setLoading(false);
  };

  const reset = () => setBoard(Array(9).fill(" "));

  return (
    <div className="container">
      <h1>Tic Tac Toe</h1>

      <div className="grid">
        {board.map((cell, i) => (
          <button key={i} onClick={() => move(i)}>
            {cell}
          </button>
        ))}
      </div>

      <button className="reset" onClick={reset}>
        Restart
      </button>
    </div>
  );
}
