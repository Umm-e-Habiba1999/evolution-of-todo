// const API_URL = process.env.NEXT_PUBLIC_API_URL;;

// export const addTask = async (title, description, token) => {
//   try {
//     const res = await fetch(`${API_URL}/api/tasks`, {
//       method: "POST",
//       headers: {
//         "Content-Type": "application/json",
//         Authorization: `Bearer ${token}`,
//       },
//       body: JSON.stringify({ title, description }),
//     });

//     if (!res.ok) throw new Error("Failed to add task");

//      return await res.json();
//   } catch (err) {
//     console.error("Add Task Error:", err);
//     throw err;
//   }
// };




const API_URL = process.env.NEXT_PUBLIC_API_URL;

export const enhanceTask = async (title, description) => {
  try {
    const res = await fetch(`${API_URL}/api/ai/enhance-task`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ title, description }),
    });

    if (!res.ok) throw new Error("Failed to enhance task");

    return await res.json();
  } catch (err) {
    console.error("Enhance Task Error:", err);
    throw err;
  }
};

