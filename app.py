from flask import Flask, request, redirect
import datetime, requests

app = Flask(__name__)

@app.route('/go')
def go():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    if ip and ',' in ip:
        ip = ip.split(',')[0].strip()

    city = country = isp = "unknown"
    try:
        r = requests.get(f'http://ip-api.com/json/{ip}?fields=city,country,isp', timeout=3)
        data = r.json()
        city = data.get('city', 'unknown')
        country = data.get('country', 'unknown')
        isp = data.get('isp', 'unknown')
    except:
        pass

    with open('visits.log', 'a') as f:
        f.write(f"{datetime.datetime.now()} | IP:{ip} | {city},{country} | ISP:{isp} | UA:{request.headers.get('User-Agent')}\n")

    return redirect('https://youtu.be/zhwwmdh2oyc?list=RDzhwwmdh2oyc&t=122', code=302)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
