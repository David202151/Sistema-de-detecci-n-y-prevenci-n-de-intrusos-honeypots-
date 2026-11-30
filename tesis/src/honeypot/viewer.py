from flask import Flask, render_template, jsonify
from services.adaptive_honeypot_service import AdaptiveHoneypotService
from src.services.brute_force_prevention_service import BruteForcePreventionService

app = Flask(__name__)
honeypot_service = AdaptiveHoneypotService()
brute_force_service = BruteForcePreventionService()

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/data')
def get_data():
    phishing_emails = honeypot_service.get_honeypot_emails()
    brute_force_attempts = brute_force_service.get_brute_force_attempts()
    
    predictor_data = {}
    domain_data = {}
    ip_data = {}
    url_data = {}
    
    for email in phishing_emails:
        predictor = email.get('predictor', 'Unknown')
        predictor_data[predictor] = predictor_data.get(predictor, 0) + 1
        
        domain = email.get('domain', 'Unknown')
        domain_data[domain] = domain_data.get(domain, 0) + 1
        
        ip = email.get('ip', 'Unknown')
        ip_data[ip] = ip_data.get(ip, 0) + 1
        
        for url in email.get('urls', []):
            url_data[url] = url_data.get(url, 0) + 1
    
    return jsonify({
        'phishing_emails': phishing_emails,
        'brute_force_attempts': brute_force_attempts,
        'predictor_data': predictor_data,
        'domain_data': domain_data,
        'ip_data': ip_data,
        'url_data': url_data
    })

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)