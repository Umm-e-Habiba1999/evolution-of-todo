// import { addTask } from "../utils/api";

// function AddTaskForm() {
//   const handleAdd = async () => {
//     const title = "hi";
//     const description = "njnk";
//     const token = localStorage.getItem("access_token"); // login token

//     try {
//       const task = await addTask(title, description, token);
//       console.log("Task added:", task);
//     } catch (err) {
//       console.error("Error adding task:", err);
//       alert("Network Error: Check backend or token");
//     }
//   };

//   return <button onClick={handleAdd}>Add Task</button>;
// }

// export default AddTaskForm;





import { addTask, enhanceTask } from "../utils/api";

function AddTaskForm() {
  const handleAdd = async () => {
    const title = "Finish homework";
    const description = "Math and Science tasks";

    try {
      // Pehle AI se enhance karo
      const enhanced = await enhanceTask(title, description);
      console.log("Enhanced Task:", enhanced);

      // Fir backend me add karo
      const token = localStorage.getItem("access_token");
      const task = await addTask(enhanced.data.title, enhanced.data.description, token);
      console.log("Task added:", task);

    } catch (err) {
      console.error("Error:", err);
      alert("Network or AI Error. Check backend and Hugging Face token.");
    }
  };

  return <button onClick={handleAdd}>Add Task</button>;
}

export default AddTaskForm;
