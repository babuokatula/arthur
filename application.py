"""
MOBILE-OPTIMIZED RESTAURANT AUTOMATION DEMO
Specifically designed for phone presentations and pitches
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import random
import time

# ==================== MOBILE-SPECIFIC CONFIG ====================
st.set_page_config(
    page_title="Restaurant AI Demo",
    page_icon="🤖",
    layout="centered",  # Mobile-friendly layout
    initial_sidebar_state="collapsed",  # Hide sidebar on mobile
    menu_items={
        'Get Help': None,
        'Report a bug': None,
        'About': "Restaurant Automation Demo for Mobile Presentations"
    }
)

# Hide Streamlit branding and reduce padding
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0rem;
    }
    .element-container {
        padding: 0.5rem 0rem;
    }
    .stButton > button {
        width: 100%;
        margin: 0.2rem 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 2.5rem;
        white-space: pre-wrap;
        font-size: 0.9rem;
        padding: 0.5rem 0.75rem;
    }
    div[data-testid="stExpander"] details {
        padding: 0.5rem;
    }
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ==================== SIMPLE DATA MODELS ====================
def generate_demo_data():
    """Generate minimal demo data for mobile"""
    return {
        "orders": [
            {"id": "ORD1001", "table": 5, "items": ["Burger", "Fries"], "status": "Preparing"},
            {"id": "ORD1002", "table": 12, "items": ["Pizza", "Salad"], "status": "Ready"},
            {"id": "ORD1003", "table": 3, "items": ["Pasta"], "status": "Delivered"},
        ],
        "tables": [
            {"number": 1, "status": "Available"},
            {"number": 2, "status": "Occupied", "time": "45min"},
            {"number": 3, "status": "Available"},
            {"number": 4, "status": "Reserved"},
            {"number": 5, "status": "Occupied", "time": "20min"},
            {"number": 6, "status": "Available"},
        ],
        "loyalty_customers": [
            {"name": "John D.", "points": 250, "tier": "Gold"},
            {"name": "Sarah M.", "points": 120, "tier": "Silver"},
            {"name": "Mike T.", "points": 50, "tier": "Bronze"},
        ]
    }

# ==================== MOBILE-OPTIMIZED COMPONENTS ====================
def mobile_header():
    """Simple header for mobile"""
    st.markdown("""
    <div style="text-align: center; padding: 0.5rem 0;">
        <h1 style="font-size: 1.8rem; margin: 0;">🤖 Restaurant AI</h1>
        <p style="font-size: 1rem; color: #666; margin: 0;">Tap to explore features</p>
    </div>
    """, unsafe_allow_html=True)

def mobile_kpi_cards():
    """Large, touch-friendly KPI cards"""
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    color: white; padding: 1rem; border-radius: 10px; text-align: center;">
            <div style="font-size: 2rem; font-weight: bold;">$5,240</div>
            <div style="font-size: 0.9rem;">Revenue Today</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                    color: white; padding: 1rem; border-radius: 10px; text-align: center; margin-top: 0.5rem;">
            <div style="font-size: 2rem; font-weight: bold;">1,243</div>
            <div style="font-size: 0.9rem;">Loyalty Members</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
                    color: white; padding: 1rem; border-radius: 10px; text-align: center;">
            <div style="font-size: 2rem; font-weight: bold;">23</div>
            <div style="font-size: 0.9rem;">WhatsApp Orders</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); 
                    color: white; padding: 1rem; border-radius: 10px; text-align: center; margin-top: 0.5rem;">
            <div style="font-size: 2rem; font-weight: bold;">4.6/5</div>
            <div style="font-size: 0.9rem;">Avg Rating</div>
        </div>
        """, unsafe_allow_html=True)

def mobile_whatsapp_demo():
    """Simple WhatsApp simulation for mobile"""
    st.markdown("### 💬 WhatsApp Demo")
    
    # Chat simulation
    st.markdown("""
    <div style="background-color: #E5FDD7; padding: 1rem; border-radius: 10px; margin: 0.5rem 0;">
        <strong>Customer:</strong><br>
        "Can I order a pizza for delivery?"
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background-color: #F0F0F0; padding: 1rem; border-radius: 10px; margin: 0.5rem 0;">
        <strong>🤖 Bot:</strong><br>
        "Hello! I can help with that. Would you like Pepperoni or Margherita?"
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🍕 Choose Pepperoni", type="primary", use_container_width=True):
            st.success("Order placed! Tracking sent via WhatsApp.")
            time.sleep(1)
            st.rerun()
    
    with col2:
        if st.button("🍅 Choose Margherita", type="secondary", use_container_width=True):
            st.success("Order placed! Loyalty points added.")
            time.sleep(1)
            st.rerun()
    
    # Stats
    st.markdown("---")
    st.markdown("**WhatsApp Stats Today:**")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Chats", "42", "+8")
    with col2:
        st.metric("Orders", "23", "+5")
    with col3:
        st.metric("Avg Time", "2m", "-30s")

def mobile_loyalty_demo():
    """Simple loyalty program demo"""
    st.markdown("### 🏆 Loyalty Program")
    
    # Customer cards
    data = generate_demo_data()
    for customer in data["loyalty_customers"][:2]:  # Show only 2 on mobile
        tier_color = {
            "Bronze": "#CD7F32",
            "Silver": "#C0C0C0", 
            "Gold": "#FFD700"
        }.get(customer["tier"], "gray")
        
        st.markdown(f"""
        <div style="border: 2px solid {tier_color}; padding: 0.8rem; border-radius: 10px; margin: 0.5rem 0;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <strong>{customer['name']}</strong><br>
                    <small>{customer['tier']} Member</small>
                </div>
                <div style="font-size: 1.5rem; font-weight: bold;">{customer['points']} pts</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Add points button
    if st.button("🎁 Add 50 Points to John", use_container_width=True):
        st.balloons()
        st.success("50 points added! Notification sent to customer.")
        time.sleep(1)
        st.rerun()
    
    # Quick stats
    st.markdown("---")
    st.markdown("**Program Impact:**")
    st.progress(0.42, text="42% of customers are members")
    st.caption("Increases repeat visits by 35%")

def mobile_digital_menu():
    """Mobile-optimized digital menu"""
    st.markdown("### 📱 Digital Menu")
    
    # QR Code
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: #f8f9fa; border-radius: 10px;">
        <p><strong>Scan to view menu</strong></p>
        <img src="https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=https://restaurant-demo.com/menu" 
             style="width: 150px; height: 150px; margin: 0 auto;">
        <p><small>Customers can order directly from phone</small></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Menu items
    menu_items = [
        {"name": "🍔 Burger Deluxe", "price": "$16.99", "popular": True},
        {"name": "🍕 Margherita Pizza", "price": "$14.99", "popular": True},
        {"name": "🥗 Caesar Salad", "price": "$8.99", "popular": False},
        {"name": "🍝 Pasta Carbonara", "price": "$15.99", "popular": True},
    ]
    
    for item in menu_items:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.write(f"**{item['name']}**")
            if item['popular']:
                st.caption("🔥 Popular choice")
        with col2:
            st.write(item['price'])
            if st.button("➕", key=f"add_{item['name']}"):
                st.success(f"Added {item['name']} to order!")

def mobile_order_management():
    """Simplified order tracking"""
    st.markdown("### 📋 Live Orders")
    
    data = generate_demo_data()
    for order in data["orders"]:
        status_color = {
            "Preparing": "orange",
            "Ready": "green",
            "Delivered": "blue"
        }.get(order["status"], "gray")
        
        with st.expander(f"Order {order['id']} - Table {order['table']}", expanded=False):
            st.markdown(f"**Items:** {', '.join(order['items'])}")
            st.markdown(f"**Status:** :{status_color}[{order['status']}]")
            
            if order["status"] == "Preparing":
                if st.button(f"Mark Ready", key=f"ready_{order['id']}", use_container_width=True):
                    st.success(f"Order {order['id']} ready for pickup!")
                    time.sleep(1)
                    st.rerun()

def mobile_feedback_system():
    """Simple feedback collection"""
    st.markdown("### ⭐ Feedback System")
    
    # Recent feedback
    st.markdown("""
    <div style="background: #FFF8E1; padding: 1rem; border-radius: 10px; margin: 0.5rem 0;">
        ⭐⭐⭐⭐⭐<br>
        <strong>John D.</strong>: "WhatsApp ordering was amazing!"
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: #FFF8E1; padding: 1rem; border-radius: 10px; margin: 0.5rem 0;">
        ⭐⭐⭐⭐<br>
        <strong>Sarah M.</strong>: "Great food, quick service"
    </div>
    """, unsafe_allow_html=True)
    
    # Simulate new feedback
    if st.button("📱 Request Feedback", type="primary", use_container_width=True):
        with st.spinner("Sending WhatsApp message..."):
            time.sleep(1.5)
            st.success("Feedback request sent to 10 customers!")
        
        # Show auto-response
        time.sleep(0.5)
        st.info("🤖 Auto-response: 'Thank you for your feedback! Here's 10% off your next order.'")

def mobile_table_management():
    """Simple table status view"""
    st.markdown("### 🪑 Tables")
    
    data = generate_demo_data()
    cols = st.columns(3)
    
    for idx, table in enumerate(data["tables"][:6]):  # Show 6 tables max
        with cols[idx % 3]:
            emoji = {
                "Available": "🟢",
                "Occupied": "🔴",
                "Reserved": "🟡"
            }.get(table["status"], "⚪")
            
            st.markdown(f"""
            <div style="text-align: center; padding: 0.5rem; margin: 0.2rem 0;">
                <div style="font-size: 2rem;">{emoji}</div>
                <div><strong>Table {table['number']}</strong></div>
                <div style="font-size: 0.8rem;">{table['status']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Quick actions
    st.markdown("---")
    if st.button("🔄 Update All Statuses", use_container_width=True):
        st.success("Table statuses updated!")
        time.sleep(0.5)
        st.rerun()

# ==================== MAIN MOBILE APP ====================
def main():
    # Minimal header
    mobile_header()
    
    # KPI cards at top
    mobile_kpi_cards()
    
    # Create tabs for different features
    tab1, tab2, tab3, tab4 = st.tabs([
        "🤖 Demo", 
        "📱 Menu", 
        "📊 Live", 
        "⭐ Feedback"
    ])
    
    with tab1:
        st.markdown("### Tap to Try Features")
        
        # Feature buttons in grid
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("💬 WhatsApp Order", use_container_width=True, type="primary"):
                st.session_state.demo_mode = "whatsapp"
                st.rerun()
            
            if st.button("📋 Live Orders", use_container_width=True):
                st.session_state.demo_mode = "orders"
                st.rerun()
            
            if st.button("🪑 Tables", use_container_width=True):
                st.session_state.demo_mode = "tables"
                st.rerun()
        
        with col2:
            if st.button("🏆 Loyalty", use_container_width=True):
                st.session_state.demo_mode = "loyalty"
                st.rerun()
            
            if st.button("📱 Digital Menu", use_container_width=True):
                st.session_state.demo_mode = "menu"
                st.rerun()
            
            if st.button("⭐ Feedback", use_container_width=True):
                st.session_state.demo_mode = "feedback"
                st.rerun()
        
        # Show demo based on selection
        if hasattr(st.session_state, 'demo_mode'):
            st.markdown("---")
            if st.session_state.demo_mode == "whatsapp":
                mobile_whatsapp_demo()
            elif st.session_state.demo_mode == "orders":
                mobile_order_management()
            elif st.session_state.demo_mode == "tables":
                mobile_table_management()
            elif st.session_state.demo_mode == "loyalty":
                mobile_loyalty_demo()
            elif st.session_state.demo_mode == "menu":
                mobile_digital_menu()
            elif st.session_state.demo_mode == "feedback":
                mobile_feedback_system()
        
        # Quick ROI calculator
        st.markdown("---")
        st.markdown("### 📈 ROI Calculator")
        monthly = st.slider("Monthly Revenue ($)", 10000, 100000, 50000, 5000)
        
        col1, col2 = st.columns(2)
        with col1:
            increase = monthly * 0.25  # 25% increase
            st.metric("Monthly Increase", f"${increase:,.0f}")
        with col2:
            annual = increase * 12
            st.metric("Annual ROI", f"${annual:,.0f}")
    
    with tab2:
        mobile_digital_menu()
        
        st.markdown("---")
        st.markdown("### 📊 Menu Analytics")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Most Popular", "Burger", "42 orders")
        with col2:
            st.metric("Highest Margin", "Pizza", "58%")
        
        st.progress(0.65, text="65% of customers use digital menu")
    
    with tab3:
        mobile_order_management()
        st.markdown("---")
        mobile_table_management()
        st.markdown("---")
        mobile_loyalty_demo()
    
    with tab4:
        mobile_feedback_system()
        
        st.markdown("---")
        st.markdown("### 📊 Feedback Stats")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Rating", "4.6/5", "+0.3")
        with col2:
            st.metric("Response", "92%", "+8%")
        with col3:
            st.metric("Volume", "Daily", "+15%")
        
        # Auto-response example
        st.markdown("---")
        st.markdown("### ⚡ Auto-Response Rules")
        st.info("""
        **Example Rule:**
        - If rating < 3 stars
        - Send: "We apologize! Here's 15% off next visit"
        - Alert manager immediately
        """)
        
        if st.button("Test Auto-Response", use_container_width=True):
            st.success("Sent: 'Thank you! Here's 10 loyalty points for your feedback!'")

    # Footer with call-to-action
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem;">
        <h4>Ready to see the full demo?</h4>
        <p>Contact us for a complete walkthrough!</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()