from wsgiref.simple_server import make_server
import os


def app(environ, start_response):
    status = "200 OK"
    headers = [("Content-Type", "text/plain; charset=utf-8")]
    body = (
        "Bank Bot is ready. \n"
        "The main Streamlit app is defined in BotUI.py. \n"
        "Run locally with: streamlit run BotUI.py"
    ).encode("utf-8")
    start_response(status, headers)
    return [body]


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    with make_server("0.0.0.0", port, app) as httpd:
        print(f"Serving on port {port}")
        httpd.serve_forever()
