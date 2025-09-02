#!/usr/bin/env python                                                                                                                                                

import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#logging in
s = requests.Session()
#login_url = 'https://login.fidelity.com/ftgw/Fas/Fidelity/RtlCust/Login/'
login_url = 'https://login.fidelity.com/ftgw/Fas/Fidelity/RtlCust/Login/Response/dj.chf.ra'

payload = {
    'SSN' : os.environ.get('FIDELITY_USER'),
    'PIN' : os.environ.get('FIDELITY_PIN')
}

s.post(login_url, data=payload, headers=dict(referer='https://login.fidelity.com'))

#page to scrape
response = s.get('https://fixedincome.fidelity.com/ftgw/fi/FIBondDetails?requestType=&displayFormat=TABLE&cusip=30382LDK1&ordersystem=TORD&preferenceName=')

print(response.content)