from flask import Flask, request, make_response

app = Flask(__name__)

FLAG = "cyh{n0_0n3_sh0u1d_exp3c1s_tH3_pUt_m3th0d_476}"

LANDING_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Shaastra 2026 | IIT Madras</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            background-color: #f9f9f9;
            color: #333;
            line-height: 1.6;
        }
        header {
            background-color: #222;
            color: white;
            padding: 20px 0;
            text-align: center;
        }
        h1 { margin: 0; font-size: 2rem; }
        .container {
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            background: white;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            border-radius: 5px;
        }
        h2 { color: #003366; border-bottom: 2px solid #eee; padding-bottom: 10px; }
        ul { list-style-type: square; padding-left: 20px; }
        li { margin-bottom: 10px; font-size: 1.1rem; }
        .footer-links {
            margin-top: 40px;
            border-top: 1px solid #ddd;
            padding-top: 20px;
            text-align: center;
            font-size: 0.9rem;
        }
        a { color: #555; text-decoration: none; margin: 0 10px; }
        a:hover { color: #000; text-decoration: underline; }
    </style>
</head>
<body>

    <header>
        <h1>SHAASTRA 2026</h1>
        <p>The Annual Technical Festival of IIT Madras</p>
    </header>

    <div class="container">
        <h2>About Us</h2>
        <p>Shaastra is the annual tech fest of the Indian Institute of Technology Madras (IITM). It is a platform for young minds to showcase their technical prowess.</p>
        
        <h3>Key Facts</h3>
        <ul>
            <li><strong>Largest in India:</strong> Shaastra is the largest student-run technical festival in India.</li>
            <li><strong>ISO Certified:</strong> It is the first student-run festival in the world to be ISO 9001:2015 certified.</li>
        </ul>

        <div class="footer-links">
            <a href="#">Home</a> | 
            <a href="#">Events</a> | 
            <a href="#">Sponsors</a> | 
            <a href="#">Contact Us</a>
        </div>
        <p style="text-align: center; font-size: 0.8rem; color: #aaa; margin-top: 20px;">
            &copy; 2026 Shaastra Team. All rights reserved.
        </p>
    </div>

</body>
</html>
"""

@app.route("/")
def index():
    return LANDING_PAGE

@app.route("/robots.txt")
def robots():
    
    response = make_response("User-agent: *\nDisallow: /admin")
    response.headers["Content-Type"] = "text/plain"
    return response

@app.route("/admin", methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"])
def admin():
    if request.method == "GET":
        return "Access Denied: Method not allowed for this resource.", 405
    elif request.method == "POST":
        return "Access Denied: Admin creation disabled.", 403
    elif request.method == "OPTIONS":
        response = make_response()
        response.headers["Allow"] = "GET, POST, PUT, OPTIONS"
        return response
    elif request.method == "PUT":
        return FLAG
    else:
        return "Method Not Allowed", 405

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=1337,debug=False)