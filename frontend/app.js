function loadCases() {
  fetch("http://127.0.0.1:8000/cases")
    .then(response => response.json())
    .then(data => {
      const table = document.getElementById("caseTable");
      table.innerHTML = "";

      if (data.length === 0) {
        table.innerHTML = "<tr><td colspan='6'>No cases found</td></tr>";
        return;
      }

      data.forEach(c => {
        table.innerHTML += `
          <tr>
            <td>${c.customer_name}</td>
            <td>${c.amount}</td>
            <td>${c.days_overdue}</td>
            <td class="${c.priority}">${c.priority}</td>
            <td>${c.assigned_dca}</td>
            <td>${c.status}</td>
          </tr>
        `;
      });
    })
    .catch(error => {
      alert("Backend not reachable. Is server running?");
      console.error(error);
    });
}
