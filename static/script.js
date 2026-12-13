// Runs in the browser, after Python has built the page
const rows = [...document.querySelectorAll('tbody tr')];
const search = document.getElementById('search');
const empty = document.getElementById('empty');
const theme = document.getElementById('theme');

// Show only the rows whose name contains the typed text
function filterRows(text) {
  const wanted = text.trim().toLowerCase();
  let shown = 0;
  for (const row of rows) {
    const match = row.cells[0].textContent.toLowerCase().includes(wanted);
    row.hidden = !match;
    if (match) shown += 1;
  }
  empty.hidden = shown > 0;
}

// Sort the table by the clicked column; click again to reverse
function sortRows(column, direction) {
  const sorted = [...rows].sort(
    (a, b) => direction * a.cells[column].textContent.localeCompare(b.cells[column].textContent, 'en', { numeric: true }),
  );
  document.querySelector('tbody').append(...sorted);
}

function setDark(dark) {
  document.body.classList.toggle('dark', dark);
  theme.textContent = dark ? 'Light mode' : 'Dark mode';
  localStorage.setItem('dark', dark);
}

search.addEventListener('input', () => filterRows(search.value));
theme.addEventListener('click', () => setDark(!document.body.classList.contains('dark')));
document.querySelectorAll('th').forEach((header, column) => {
  let direction = 1;
  header.addEventListener('click', () => {
    sortRows(column, direction);
    direction *= -1;
  });
});
setDark(localStorage.getItem('dark') === 'true');
