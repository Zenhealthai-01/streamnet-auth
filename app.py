import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import io

# Page configuration
st.set_page_config(
    page_title="ZenHealth.ai", 
    page_icon="🏥", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional medical UI
st.markdown("""
<style>
    /* Main styling */
    .main-header {
        font-size: 2.5rem;
        font-weight: 600;
        color: #2c5282;
        text-align: center;
        margin-bottom: 2rem;
        border-bottom: 3px solid #4299e1;
        padding-bottom: 1rem;
    }
    
    .medical-card {
        background: linear-gradient(135deg, #4299e1 0%, #2b77cb 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 12px rgba(66, 153, 225, 0.15);
        margin-bottom: 1rem;
    }
    
    .info-card {
        background: #f7fafc;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #4299e1;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }
    
    .diagnosis-card {
        background: #fff5f5;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #fc8181;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }
    
    .success-card {
        background: #f0fff4;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #48bb78;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }
    
    .warning-card {
        background: #fffbeb;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #ed8936;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 20px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding-left: 20px;
        padding-right: 20px;
        background-color: #edf2f7;
        border-radius: 8px;
        color: #4a5568;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #4299e1;
        color: white;
    }
    
    .upload-section {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 12px;
        border: 2px dashed #4299e1;
        text-align: center;
        margin: 1rem 0;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: white;
    }
    
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### ZenHealth.ai")
    st.markdown("**AI-Powered Medical Diagnosis**")
    st.markdown("---")
    
    st.markdown("### Platform Stats")
    st.metric("Total Diagnoses", "12,847", "156 today")
    st.metric("Accuracy Rate", "94.7%", "0.3% improvement")
    st.metric("Active Users", "3,421", "24 online")
    
    st.markdown("---")
    st.markdown("### Quick Actions")
    if st.button("Emergency Consultation", type="primary"):
        st.error("Redirecting to emergency services...")
    
    st.markdown("---")
    st.markdown("### Support")
    st.info("Need help? Contact our medical support team 24/7")

# Main Navigation
tabs = st.tabs(["Dashboard", "Medical Analysis", "AI Assistant", "Settings"])

# Dashboard Tab
with tabs[0]:
    st.markdown('<h1 class="main-header">ZenHealth.ai Medical Dashboard</h1>', unsafe_allow_html=True)
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('''
        <div class="medical-card">
            <div class="metric-value">247</div>
            <div class="metric-label">Diagnoses Today</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown('''
        <div class="medical-card">
            <div class="metric-value">94.7%</div>
            <div class="metric-label">Accuracy Rate</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        st.markdown('''
        <div class="medical-card">
            <div class="metric-value">1.2s</div>
            <div class="metric-label">Avg Response Time</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col4:
        st.markdown('''
        <div class="medical-card">
            <div class="metric-value">98.2%</div>
            <div class="metric-label">User Satisfaction</div>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Recent Activity & Analytics
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Diagnosis Trends (Last 30 Days)")
        
        # Sample medical data
        dates = pd.date_range(start=datetime.now() - timedelta(days=30), end=datetime.now(), freq='D')
        diagnoses = np.random.poisson(200, len(dates)) + np.random.normal(0, 20, len(dates))
        trend_data = pd.DataFrame({'Date': dates, 'Diagnoses': diagnoses})
        
        fig = px.line(trend_data, x='Date', y='Diagnoses', 
                     title="Daily Diagnosis Volume",
                     color_discrete_sequence=['#4299e1'])
        fig.update_layout(showlegend=False, height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Common Conditions")
        
        conditions = ['Hypertension', 'Diabetes', 'Common Cold', 'Anxiety', 'Allergies']
        percentages = [25, 22, 18, 15, 12]
        
        fig = px.pie(values=percentages, names=conditions, 
                    title="Most Diagnosed Conditions",
                    color_discrete_sequence=['#4299e1', '#63b3ed', '#90cdf4', '#bee3f8', '#e6f3ff'])
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    # Recent Diagnoses Table
    st.subheader("Recent Diagnoses")
    sample_data = pd.DataFrame({
        'Time': ['2 min ago', '5 min ago', '12 min ago', '18 min ago', '25 min ago'],
        'Patient ID': ['P001', 'P002', 'P003', 'P004', 'P005'],
        'Condition': ['Hypertension', 'Type 2 Diabetes', 'Common Cold', 'Anxiety Disorder', 'Seasonal Allergies'],
        'Confidence': ['96%', '94%', '98%', '89%', '92%'],
        'Status': ['Completed', 'Completed', 'Completed', 'Under Review', 'Completed']
    })
    st.dataframe(sample_data, use_container_width=True)

# Medical Analysis Tab
with tabs[1]:
    st.title("Medical Analysis & Diagnosis")
    st.markdown("Upload your medical data for instant AI-powered diagnosis and treatment recommendations")
    
    # File Upload Section
    st.markdown('''
    <div class="upload-section">
        <h3>Upload Medical Data</h3>
        <p>Supported formats: CSV, Excel, Images (X-rays, scans), Lab reports (PDF)</p>
    </div>
    ''', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "Choose file",
            type=['csv', 'xlsx', 'pdf', 'jpg', 'jpeg', 'png'],
            help="Upload your medical data, lab reports, or medical images"
        )
    
    with col2:
        analysis_type = st.selectbox(
            "Analysis Type",
            ["Symptom Analysis", "Lab Results Analysis", "Medical Image Analysis", "Comprehensive Health Check"]
        )
    
    # Patient Information
    st.subheader("Patient Information")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age = st.number_input("Age", min_value=0, max_value=120, value=35)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    
    with col2:
        height = st.number_input("Height (cm)", min_value=0, max_value=300, value=170)
        weight = st.number_input("Weight (kg)", min_value=0, max_value=500, value=70)
    
    with col3:
        medical_history = st.multiselect(
            "Medical History",
            ["Diabetes", "Hypertension", "Heart Disease", "Asthma", "None"]
        )
    
    # Symptoms Input
    st.subheader("Current Symptoms")
    symptoms = st.text_area(
        "Describe your symptoms",
        placeholder="Please describe your current symptoms in detail..."
    )
    
    # Analysis Button
    if st.button("Analyze Medical Data", type="primary"):
        if uploaded_file or symptoms:
            with st.spinner("Analyzing medical data using AI..."):
                import time
                time.sleep(3)  # Simulate analysis time
                
                # Mock diagnosis results
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown('''
                    <div class="diagnosis-card">
                        <h4>Primary Diagnosis</h4>
                        <h3 style="color: #e53e3e;">Hypertension (High Blood Pressure)</h3>
                        <p><strong>Confidence:</strong> 94.2%</p>
                        <p><strong>Severity:</strong> Moderate</p>
                    </div>
                    ''', unsafe_allow_html=True)
                    
                    st.markdown('''
                    <div class="warning-card">
                        <h4>Secondary Conditions to Monitor</h4>
                        <ul>
                            <li>Pre-diabetes indicators detected</li>
                            <li>Elevated stress markers</li>
                            <li>Possible sleep disorder</li>
                        </ul>
                    </div>
                    ''', unsafe_allow_html=True)
                
                with col2:
                    st.markdown('''
                    <div class="info-card">
                        <h4>Risk Factors</h4>
                        <ul>
                            <li>Age: 35 years</li>
                            <li>BMI: 24.2 (Normal)</li>
                            <li>Family history</li>
                            <li>Stress levels</li>
                        </ul>
                    </div>
                    ''', unsafe_allow_html=True)
                
                # Treatment Recommendations
                st.subheader("Treatment Recommendations")
                
                tab1, tab2, tab3 = st.tabs(["Immediate Actions", "Lifestyle Changes", "Medications"])
                
                with tab1:
                    st.markdown('''
                    <div class="success-card">
                        <h4>Immediate Actions Required</h4>
                        <ul>
                            <li>Monitor blood pressure daily</li>
                            <li>Schedule appointment with cardiologist</li>
                            <li>Reduce sodium intake immediately</li>
                            <li>Avoid strenuous activities until cleared</li>
                        </ul>
                    </div>
                    ''', unsafe_allow_html=True)
                
                with tab2:
                    st.markdown('''
                    <div class="info-card">
                        <h4>Recommended Lifestyle Changes</h4>
                        <ul>
                            <li><strong>Diet:</strong> DASH diet, reduce sodium to <2300mg/day</li>
                            <li><strong>Exercise:</strong> 30 minutes moderate activity, 5 days/week</li>
                            <li><strong>Sleep:</strong> 7-9 hours quality sleep nightly</li>
                            <li><strong>Stress:</strong> Practice meditation, deep breathing</li>
                            <li><strong>Weight:</strong> Maintain current weight (healthy BMI)</li>
                        </ul>
                    </div>
                    ''', unsafe_allow_html=True)
                
                with tab3:
                    st.markdown('''
                    <div class="warning-card">
                        <h4>Potential Medications (Consult Doctor)</h4>
                        <p><strong>Note:</strong> These are AI suggestions. Always consult with a healthcare professional.</p>
                        <ul>
                            <li><strong>ACE Inhibitors:</strong> Lisinopril (first-line treatment)</li>
                            <li><strong>Diuretics:</strong> Hydrochlorothiazide (if needed)</li>
                            <li><strong>Monitoring:</strong> Regular BP checks, kidney function tests</li>
                        </ul>
                    </div>
                    ''', unsafe_allow_html=True)
                
                # Follow-up Schedule
                st.subheader("Recommended Follow-up Schedule")
                followup_data = pd.DataFrame({
                    'Timeline': ['1 Week', '1 Month', '3 Months', '6 Months'],
                    'Action': [
                        'Blood pressure monitoring results review',
                        'Lifestyle changes assessment',
                        'Comprehensive health check',
                        'Annual physical examination'
                    ],
                    'Provider': ['Self-monitoring', 'Primary Care', 'Cardiologist', 'Primary Care']
                })
                st.dataframe(followup_data, use_container_width=True)
        
        else:
            st.warning("Please upload medical data or describe your symptoms to proceed with analysis.")

# AI Assistant Tab
with tabs[2]:
    st.title("Medical AI Assistant")
    st.markdown("Ask questions about your health, symptoms, or medical conditions")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I'm your medical AI assistant. I can help you understand symptoms, provide health information, and offer guidance. Please remember that I cannot replace professional medical advice. How can I assist you today?"}
        ]
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask about your health concerns..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate assistant response
        with st.chat_message("assistant"):
            with st.spinner("Analyzing your query..."):
                # Medical AI response simulation
                medical_responses = {
                    "headache": "Headaches can have various causes including tension, dehydration, lack of sleep, or underlying conditions. For immediate relief: rest in a dark room, apply cold/warm compress, stay hydrated. Consult a doctor if headaches are severe, frequent, or accompanied by fever, vision changes, or neck stiffness.",
                    "fever": "Fever is typically a sign that your body is fighting an infection. For adults, fever over 103°F (39.4°C) requires immediate medical attention. Treatment includes rest, fluids, and fever reducers like acetaminophen. Seek emergency care if accompanied by difficulty breathing, severe headache, or persistent vomiting.",
                    "chest pain": "Chest pain requires immediate evaluation as it can indicate serious conditions. Call emergency services if you experience severe chest pain, especially with shortness of breath, nausea, sweating, or pain radiating to arms/jaw. Even mild chest pain should be evaluated by a healthcare provider.",
                    "diabetes": "Diabetes management involves blood sugar monitoring, proper diet, regular exercise, and medication as prescribed. Key symptoms include excessive thirst, frequent urination, and unexplained weight loss. Regular check-ups with your healthcare provider are essential for proper management.",
                }
                
                # Simple keyword matching for demo
                response = "I understand your concern. Based on your query, I recommend consulting with a healthcare professional for proper evaluation and treatment. In the meantime, monitor your symptoms and seek immediate medical attention if they worsen."
                
                for keyword, medical_response in medical_responses.items():
                    if keyword.lower() in prompt.lower():
                        response = medical_response
                        break
                
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Quick Medical Questions
    st.markdown("---")
    st.markdown("### Common Health Questions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Symptom Checker"):
            st.info("Symptom checker activated. Please describe your symptoms in detail.")
    
    with col2:
        if st.button("Medication Info"):
            st.info("Please ask about specific medications for dosage, side effects, and interactions.")
    
    with col3:
        if st.button("Emergency Guidelines"):
            st.error("For medical emergencies, call emergency services immediately. This AI is not for emergency situations.")

# Settings Tab
with tabs[3]:
    st.title("Account Settings")
    
    # User Profile
    st.subheader("Medical Profile")
    col1, col2 = st.columns(2)
    
    with col1:
        st.text_input("Full Name", value="Dr. Sarah Johnson")
        st.text_input("Email", value="sarah.johnson@zenhealth.ai")
        st.selectbox("User Type", ["Patient", "Healthcare Provider", "Medical Researcher"])
        st.text_input("Medical License (if applicable)", placeholder="License number")
    
    with col2:
        st.markdown('''
        <div class="info-card">
            <h4>Account Information</h4>
            <p><strong>Plan:</strong> Professional Medical</p>
            <p><strong>Diagnoses Used:</strong> 1,247 / 5,000</p>
            <p><strong>Account Status:</strong> Active</p>
            <p><strong>Last Login:</strong> Today, 2:30 PM</p>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Medical Preferences
    st.subheader("Medical Preferences")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.selectbox("Primary Language", ["English", "Spanish", "French", "German", "Hindi"])
        st.selectbox("Units", ["Metric (kg, cm)", "Imperial (lbs, ft)"])
    
    with col2:
        st.checkbox("Enable Critical Alerts", value=True)
        st.checkbox("Share Anonymous Data for Research", value=False)
        st.checkbox("Email Diagnosis Reports", value=True)
    
    with col3:
        st.selectbox("Time Zone", ["UTC-5 (EST)", "UTC-8 (PST)", "UTC+0 (GMT)"])
        st.selectbox("Date Format", ["MM/DD/YYYY", "DD/MM/YYYY", "YYYY-MM-DD"])
    
    st.markdown("---")
    
    # Privacy & Security
    st.subheader("Privacy & Security")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('''
        <div class="info-card">
            <h4>Data Privacy</h4>
            <p><strong>HIPAA Compliance:</strong> Enabled</p>
            <p><strong>Data Encryption:</strong> AES-256</p>
            <p><strong>Data Retention:</strong> 7 years</p>
            <p><strong>Third-party Sharing:</strong> Disabled</p>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown('''
        <div class="success-card">
            <h4>Security Status</h4>
            <p><strong>Two-Factor Auth:</strong> Enabled</p>
            <p><strong>Last Password Change:</strong> 30 days ago</p>
            <p><strong>Active Sessions:</strong> 1</p>
            <p><strong>Security Score:</strong> Excellent</p>
        </div>
        ''', unsafe_allow_html=True)
    
    # Action Buttons
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("Save Settings", type="primary"):
            st.success("Medical profile settings saved successfully!")
    
    with col2:
        if st.button("Export Data"):
            st.info("Medical data export initiated. You'll receive an email with download link.")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; padding: 2rem; color: #666; background: #f8f9fa; border-radius: 8px;">
        <p><strong>ZenHealth.ai</strong> - AI-Powered Medical Diagnosis Platform</p>
        <p style="font-size: 0.9rem;">© 2024 ZenHealth Technologies | HIPAA Compliant | 
        <a href="#" style="color: #4299e1;">Privacy Policy</a> | 
        <a href="#" style="color: #4299e1;">Terms of Service</a> | 
        <a href="#" style="color: #4299e1;">Medical Disclaimer</a></p>
        <p style="font-size: 0.8rem; color: #999;">This platform provides AI-assisted medical information and should not replace professional medical advice, diagnosis, or treatment.</p>
    </div>
    """,
    unsafe_allow_html=True
)