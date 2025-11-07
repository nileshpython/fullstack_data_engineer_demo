<h1 align="center">💡 Full Stack Data Engineer Demo (Django + PostgreSQL / Supabase)</h1>

<p align="center">
A simple Django REST Framework project showcasing CRUD APIs, external API integration, and data visualization.
</p>

<hr/>

<h2>🚀 Project Overview</h2>
<ul>
  <li>Built using <b>Django</b> and <b>Django REST Framework</b></li>
  <li>Database: <b>PostgreSQL</b> or <b>Supabase</b></li>
  <li>CRUD APIs for Customer management</li>
  <li>External API integration example</li>
  <li>Unified JSON response structure</li>
  <li>Postman collection for quick testing</li>
</ul>

<hr/>

<h2>⚙️ Setup & Installation</h2>

<ol>
  <li><b>Clone the repository:</b></li>
  <pre><code>git clone https://github.com/nileshpython/fullstack_data_engineer_demo.git
cd fullstack_data_engineer_demo
</code></pre>

  <li><b>Create and activate virtual environment:</b></li>
  <pre><code>python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
</code></pre>

  <li><b>Install dependencies:</b></li>
  <pre><code>pip install -r requirements.txt</code></pre>

  <li><b>Create .env file:</b></li>
  <pre><code># Copy to .env and fill
SECRET_KEY=CHANGE_ME
DEBUG=True
DATABASE_URL=postgres://user:pass@localhost:5432/dbname
</code></pre>

  <li><b>Run migrations:</b></li>
  <pre><code>python manage.py makemigrations
python manage.py migrate
</code></pre>

  <li><b>Start development server:</b></li>
  <pre><code>python manage.py runserver</code></pre>
</ol>

<hr/>

<h2>📡 API Endpoints</h2>

<table border="1" cellspacing="0" cellpadding="6">
  <tr><th>Method</th><th>Endpoint</th><th>Description</th></tr>
  <tr><td>GET</td><td>/api/customers/</td><td>List all customers</td></tr>
  <tr><td>POST</td><td>/api/customers/</td><td>Create a new customer</td></tr>
  <tr><td>GET</td><td>/api/customers/&lt;id&gt;/</td><td>Retrieve a customer</td></tr>
  <tr><td>PUT</td><td>/api/customers/&lt;id&gt;/</td><td>Update a customer</td></tr>
  <tr><td>DELETE</td><td>/api/customers/&lt;id&gt;/</td><td>Delete a customer</td></tr>
  <tr><td>GET</td><td>/api/external/</td><td>Fetch data from external API</td></tr>
  <tr><td>GET</td><td>/api/stats/</td><td>Customer statistics / reporting</td></tr>
</table>

<hr/>

<h2>🧾 Sample JSON Response</h2>

<pre><code>{
  "msg": "Customer fetched successfully",
  "success": true,
  "error": false,
  "data": {
    "id": 1,
    "name": "Nilesh Patil",
    "email": "nilesh@example.com",
    "age": 28
  }
}
</code></pre>

<hr/>

<h2>🧪 Testing with Postman</h2>
<p>Import the included <b>postman_collection.json</b> in Postman to test APIs:</p>
<ol>
  <li>Open Postman → File → Import</li>
  <li>Select <b>postman_collection.json</b> from the project folder</li>
  <li>Use the ready-made API requests</li>
</ol>

<hr/>

<h2>👨‍💻 Author</h2>
<p>
<b>Nilesh Patil</b><br/>
📧 <a href="mailto:nileshpatil5438@gmail.com">nileshpatil5438@gmail.com</a><br/>
🌐 <a href="https://github.com/nileshpython/fullstack_data_engineer_demo" target="_blank">
https://github.com/nileshpython/fullstack_data_engineer_demo
</a>
</p>
