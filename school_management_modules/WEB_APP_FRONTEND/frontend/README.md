# School front end (React + Vite)

Needs Node.js 22.12 or newer (check with `node -v`).

1. Start the back end first: `python run_all.py` in the project folder.
2. In a second terminal:

       cd frontend
       npm install
       npm run dev

3. Open http://localhost:5173

## Folders

| File | What it does |
|---|---|
| src/api.js | calls the gateway and renews expired logins |
| src/auth.jsx | signed-in user, login, logout |
| src/App.jsx | pages and which roles see them |
| src/config/resources.js | columns and form fields for each table |
| src/pages/ResourcePage.jsx | list, add, edit, delete for any table |
| src/pages/ (others) | attendance, leave, payments, results, notifications |

Lists load at most 500 records.
