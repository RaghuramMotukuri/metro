import streamlit as st
import time
import qrcode
from io import BytesIO
import base64
import uuid
import urllib.parse
from datetime import datetime, timedelta

# ============================================================================
#                        PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Metro Smart Book",
    page_icon="🎫",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ============================================================================
#                      INITIALIZE SESSION STATES
# ============================================================================
if 'step' not in st.session_state:
    st.session_state.step = 'form'
if 'booking_data' not in st.session_state:
    st.session_state.booking_data = {}
if 'booking_history' not in st.session_state:
    st.session_state.booking_history = []

# ============================================================================
#                          CUSTOM CSS STYLING
# ============================================================================
st.markdown("""
<style>
    /* Remove top padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Button Styles */
    .stButton > button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        font-weight: 600;
        transition: all 0.3s ease;
        border: none;
        box-shadow: 0 2px 8px rgba(40, 167, 69, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(40, 167, 69, 0.3);
    }
    
    /* Price Box */
    .price-box {
        background: linear-gradient(135deg, #f0f2f6 0%, #ffffff 100%);
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #28a745;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    }
    
    /* Ticket Card */
    .ticket-card {
        background-color: #ffffff;
        border-radius: 15px;
        padding: 30px;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.12);
        border-top: 8px solid #28a745;
        color: #333;
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .ticket-header {
        text-align: center;
        color: #28a745;
        font-weight: 800;
        font-size: 22px;
        border-bottom: 2px dashed #eee;
        padding-bottom: 15px;
        margin-bottom: 20px;
        letter-spacing: 1px;
    }
    
    .ticket-row {
        display: flex;
        justify-content: space-between;
        padding: 12px 0;
        border-bottom: 1px solid #f0f0f0;
        align-items: center;
    }
    
    .ticket-label {
        color: #999;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .ticket-value {
        font-weight: 700;
        color: #1a1a1a;
        font-size: 14px;
    }
    
    /* QR Container */
    .qr-container {
        text-align: center;
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 25px;
        border-radius: 15px;
        border: 2px solid #e9ecef;
        margin: 15px 0;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
    }
    
    .qr-container img {
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    /* Status Badges */
    .status-badge {
        display: inline-block;
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        background-color: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    /* Info Box */
    .info-box {
        background-color: #e7f3ff;
        border-left: 4px solid #0066cc;
        padding: 15px;
        border-radius: 6px;
        margin: 15px 0;
        color: #003366;
    }
    
    /* Form Container */
    .form-container {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    }
    
    /* Responsive */
    @media (max-width: 640px) {
        .ticket-card {
            padding: 20px;
        }
        .ticket-header {
            font-size: 18px;
        }
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
#                            HELPER FUNCTIONS
# ============================================================================

def generate_qr_base64(data):
    """Generate QR code and return base64 string + raw bytes."""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=1,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_bytes = buffer.getvalue()
    img_b64 = base64.b64encode(img_bytes).decode()
    return img_b64, img_bytes

def calculate_fare(from_station, to_station, num_passengers, has_cab):
    """Calculate total fare based on route and services."""
    fare_matrix = {
        ("Ameerpet", "Hitech City"): 30,
        ("Hitech City", "Ameerpet"): 30,
        ("Ameerpet", "Jubilee Hills"): 40,
        ("Jubilee Hills", "Ameerpet"): 40,
        ("Ameerpet", "Kukatpally"): 50,
        ("Kukatpally", "Ameerpet"): 50,
        ("Ameerpet", "Secunderabad"): 60,
        ("Secunderabad", "Ameerpet"): 60,
        ("Hitech City", "Miyapur"): 45,
        ("Miyapur", "Hitech City"): 45,
        ("Jubilee Hills", "Secunderabad"): 55,
        ("Secunderabad", "Jubilee Hills"): 55,
    }
    
    route_key = (from_station, to_station)
    base_fare = fare_matrix.get(route_key, 45)
    total_fare = (base_fare * num_passengers) + (120 if has_cab else 0)
    return base_fare, total_fare

def reset_app():
    """Clear session and return to home screen."""
    st.session_state.step = 'form'
    st.session_state.booking_data = {}
    st.rerun()

def add_to_history(booking_data):
    """Add booking to history."""
    st.session_state.booking_history.append({
        **booking_data,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

def format_ticket_data():
    """Format booking data for display."""
    d = st.session_state.booking_data
    return {
        "name": d.get("name", "N/A"),
        "from": d.get("from", "N/A"),
        "to": d.get("to", "N/A"),
        "tickets": d.get("tickets", 0),
        "cab": d.get("cab", False),
        "drop": d.get("drop", ""),
        "total": d.get("total", 0),
        "id": d.get("id", "N/A")
    }

# ============================================================================
#                          STEP 1: BOOKING FORM
# ============================================================================

if st.session_state.step == 'form':
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("# 🚇 Metro Smart Book")
        st.markdown("**Hyderabad Metro Rail**", help="Fast, reliable, and eco-friendly metro service")
    
    st.divider()
    
    with st.container():
        st.subheader("📋 Booking Details", divider="green")
        
        # Passenger Name
        name = st.text_input(
            "👤 Passenger Name",
            placeholder="Enter your full name",
            key="passenger_name"
        )
        
        # Station Selection
        stations = ["Ameerpet", "Hitech City", "Jubilee Hills", "Kukatpally", "Secunderabad", "Miyapur"]
        
        col1, col2 = st.columns(2)
        with col1:
            from_st = st.selectbox("🚆 From Station", stations, key="from_station")
        with col2:
            available_to = [s for s in stations if s != from_st]
            to_st = st.selectbox("🏁 To Station", available_to, key="to_station")
        
        # Number of Passengers
        tickets = st.number_input(
            "👥 Number of Passengers",
            min_value=1,
            max_value=10,
            value=1,
            step=1,
            key="num_passengers"
        )
        
        st.divider()
        
        # Add-on Services
        st.subheader("🚖 Add-on Services", divider="green")
        cab_req = st.toggle(
            "Add Last-Mile Cab Service",
            value=False,
            help="Get a cab from destination station",
            key="cab_toggle"
        )
        
        drop_loc = ""
        if cab_req:
            drop_loc = st.text_input(
                "📍 Cab Drop-off Location",
                placeholder="e.g., Mindspace Building 12, Hyderabad",
                key="drop_location"
            )
        
        st.divider()
        
        # Price Calculation
        base_fare, total_amt = calculate_fare(from_st, to_st, tickets, cab_req)
        
        st.markdown(f"""
        <div class="price-box">
            <div style="font-size: 12px; color: #666; font-weight: 600; text-transform: uppercase; margin-bottom: 10px;">
                💰 Fare Breakdown
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 10px; font-size: 14px;">
                <span>Metro Fare (₹{base_fare} × {tickets})</span>
                <span style="font-weight: 600;">₹{base_fare * tickets}</span>
            </div>
            {"<div style='display: flex; justify-content: space-between; margin-bottom: 10px; font-size: 14px;'><span>Cab Service</span><span style='font-weight: 600;'>₹120</span></div>" if cab_req else ""}
            <div style="border-top: 1px solid rgba(0,0,0,0.1); padding-top: 10px; display: flex; justify-content: space-between; font-size: 16px;">
                <span style="font-weight: 700;">Total Payable</span>
                <span style="color: #28a745; font-weight: 800; font-size: 20px;">₹{total_amt}.00</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Action Buttons
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Confirm & Pay", type="primary", use_container_width=True):
                if not name:
                    st.error("❌ Please enter your passenger name.")
                    st.stop()
                elif cab_req and not drop_loc:
                    st.error("❌ Please enter a cab drop-off location.")
                    st.stop()
                else:
                    st.session_state.booking_data = {
                        "name": name,
                        "from": from_st,
                        "to": to_st,
                        "tickets": tickets,
                        "cab": cab_req,
                        "drop": drop_loc,
                        "total": total_amt,
                        "id": str(uuid.uuid4())[:8].upper(),
                        "base_fare": base_fare
                    }
                    st.session_state.step = 'payment'
                    st.rerun()
        
        with col2:
            if st.button("📖 View Booking History", use_container_width=True):
                if st.session_state.booking_history:
                    st.info("📜 **Recent Bookings:**")
                    for idx, booking in enumerate(st.session_state.booking_history[-5:], 1):
                        st.write(f"{idx}. **{booking['name']}** | {booking['from']} → {booking['to']} | ₹{booking['total']} | {booking['timestamp']}")
                else:
                    st.info("No bookings yet. Make your first booking!")

# ============================================================================
#                      STEP 2: PAYMENT GATEWAY
# ============================================================================

elif st.session_state.step == 'payment':
    st.markdown("# 💳 Payment Gateway")
    st.markdown("Complete your payment to issue the ticket", help="Secure UPI payment")
    st.divider()
    
    d = st.session_state.booking_data
    
    # Generate UPI QR Code
    upi_id = "metrosmartbook@icici"
    note = urllib.parse.quote(f"Metro Ticket {d['id']}")
    upi_url = f"upi://pay?pa={upi_id}&pn=MetroSmartBook&am={d['total']}&tn={note}&cu=INR"
    
    payment_qr_b64, _ = generate_qr_base64(upi_url)
    
    col1, col2 = st.columns([1.3, 1], gap="medium")
    
    with col1:
        st.markdown(f"""
        <div class="qr-container">
            <div style="margin-bottom: 15px; font-size: 14px; font-weight: 500; color: #555;">
                📱 Scan with GPay, PhonePe, or any UPI App
            </div>
            <img src="data:image/png;base64,{payment_qr_b64}" width="240" style="border-radius: 10px;">
            <div style="margin-top: 20px; font-size: 28px; font-weight: 800; color: #28a745;">
                ₹{d['total']}.00
            </div>
            <div style="margin-top: 10px; font-size: 12px; color: #999;">
                Transaction ID: <code>{d['id']}</code>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### ✈️ Trip Summary")
        
        st.info(f"**Route:** {d['from']} → {d['to']}", icon="🛤️")
        st.info(f"**Passengers:** {d['tickets']}", icon="👥")
        st.info(f"**Fare:** ₹{d['base_fare']} × {d['tickets']} = ₹{d['base_fare'] * d['tickets']}", icon="💵")
        
        if d['cab']:
            st.success("✅ Cab Drop-off Included", icon="🚖")
            st.caption(f"**Drop Location:** {d['drop']}")
        
        st.warning("⚠️ Do not refresh this page during payment processing.", icon="🔔")
        
        st.divider()
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            if st.button("✅ Payment Done", type="primary", use_container_width=True):
                with st.spinner("🔄 Verifying payment with bank..."):
                    time.sleep(2)
                    add_to_history(st.session_state.booking_data)
                    st.session_state.step = 'ticket'
                    st.rerun()
        
        with col_b:
            if st.button("🔙 Cancel", use_container_width=True):
                reset_app()

# ============================================================================
#                      STEP 3: TICKET DISPLAY
# ============================================================================

elif st.session_state.step == 'ticket':
    st.balloons()
    st.markdown("# 🎟️ Ticket Issued Successfully!")
    st.markdown("Your ticket has been confirmed and ready to use.", help="Save or download your ticket")
    st.divider()
    
    d = st.session_state.booking_data
    
    # Generate Ticket QR
    ticket_payload = f"METRO_V1|ID:{d['id']}|PAX:{d['tickets']}|ROUTE:{d['from']}-{d['to']}|TIME:{datetime.now().isoformat()}"
    ticket_qr_b64, raw_bytes = generate_qr_base64(ticket_payload)
    
    # Ticket validity
    valid_until = (datetime.now() + timedelta(hours=24)).strftime("%Y-%m-%d %H:%M:%S")
    
    # Render Ticket Card
    cab_section = f"""
    <div class="ticket-row">
        <span class="ticket-label">🚖 Cab Status</span>
        <span class="ticket-value">READY AT {d['to']}</span>
    </div>
    <div class="ticket-row">
        <span class="ticket-label">📍 Destination</span>
        <span class="ticket-value">{d['drop']}</span>
    </div>
    """ if d['cab'] else ""
    
    st.markdown(f"""
    <div class="ticket-card">
        <div class="ticket-header">🚆 HYDERABAD METRO BOARDING PASS</div>
        
        <div class="ticket-row">
            <span class="ticket-label">👤 Passenger Name</span>
            <span class="ticket-value">{d['name']}</span>
        </div>
        
        <div class="ticket-row">
            <span class="ticket-label">🛤️ Route</span>
            <span class="ticket-value">{d['from']} ➜ {d['to']}</span>
        </div>
        
        <div class="ticket-row">
            <span class="ticket-label">👥 Number of Passes</span>
            <span class="ticket-value">{d['tickets']}</span>
        </div>
        
        <div class="ticket-row">
            <span class="ticket-label">💰 Amount Paid</span>
            <span class="ticket-value">₹{d['total']}</span>
        </div>
        
        <div class="ticket-row">
            <span class="ticket-label">⏰ Valid Until</span>
            <span class="ticket-value">{valid_until}</span>
        </div>
        
        {cab_section}
        
        <div style="text-align: center; margin-top: 25px; background: #f8f9fa; padding: 20px; border-radius: 10px; border: 2px solid #e9ecef;">
            <div style="font-size: 12px; color: #999; margin-bottom: 10px; text-transform: uppercase; font-weight: 600;">
                📱 Tap this QR at entry gate
            </div>
            <img src="data:image/png;base64,{ticket_qr_b64}" width="200" style="border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);">
            <div style="font-family: 'Courier New', monospace; margin-top: 15px; color: #555; font-size: 13px; background: white; padding: 10px; border-radius: 6px; word-break: break-all;">
                <strong>TXN REF:</strong> {d['id']}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # Download Section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.download_button(
            label="📥 Download Ticket",
            data=raw_bytes,
            file_name=f"Metro_Ticket_{d['id']}.png",
            mime="image/png",
            use_container_width=True
        )
    
    with col2:
        if st.button("🔄 New Booking", use_container_width=True):
            reset_app()
    
    with col3:
        if st.button("📋 View History", use_container_width=True):
            if st.session_state.booking_history:
                st.info("📜 **Your Booking History:**")
                for idx, booking in enumerate(st.session_state.booking_history, 1):
                    st.write(f"""
                    **{idx}. {booking['name']}**  
                    Route: {booking['from']} → {booking['to']} | Passengers: {booking['tickets']} | Amount: ₹{booking['total']}  
                    Time: {booking['timestamp']}
                    """)
            else:
                st.info("No bookings in history yet.")
    
    st.divider()
    
    # Additional Information
    with st.expander("ℹ️ Important Information", expanded=False):
        st.markdown("""
        ### 📌 Ticket Details
        - **Validity:** Your ticket is valid for 24 hours from issuance
        - **Usage:** Show this QR code at the entry gate of the metro station
        - **Passengers:** This ticket covers all mentioned passengers
        - **Non-Transferable:** Ticket is personal and cannot be transferred
        
        ### 🚖 Cab Service (if booked)
        - A cab will be waiting at the destination station
        - Driver will have your name and ticket ID
        - Service valid for 2 hours from arrival
        
        ### 📞 Support
        - For issues, contact: support@metrosmartbook.in
        - Call: 1800-METRO-24
        """)
