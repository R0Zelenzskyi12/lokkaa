# Versa Hospitality - OHIP GraphQL System

## 🏨 Oracle Hospitality Integration Platform GraphQL Interface

A modern web application for hotel reservation management using GraphQL, featuring:

### Features
- 🔐 OAuth 2.0 Authentication (Client Credentials / Password Grant)
- 📅 Single Reservation Creation
- 📂 Bulk CSV Upload with Preview
- 🔍 Reservation Lookup with Date Filters
- 📋 Real-time Activity Logs
- 🎨 Postman Orange + DeepSeek Blue Theme

### Tech Stack
- **Backend**: Flask + Graphene (GraphQL)
- **Frontend**: HTML/CSS/JavaScript
- **API**: OHIP REST API

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py

# Open browser
http://localhost:5000
```

### CSV Format for Bulk Upload
```csv
arrival,departure,room_type,rate_code,guest_first,guest_last,adults,children,amount,market_code,source_code,payment_method
2025-06-01,2025-06-03,DLX,USD-A,John,Doe,2,0,350,INT,FIT,CA
```

### Environment Configuration
Update credentials in the sidebar before authentication:
- Base URL: OHIP API endpoint
- App Key, Client ID, Client Secret
- Enterprise ID, Hotel ID

### License
MIT
