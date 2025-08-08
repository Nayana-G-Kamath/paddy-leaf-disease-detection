# import streamlit as st
# import tensorflow as tf
# import numpy as np

# #tensorflow model prediction
# def model_prediction(test_image):
#     model=tf.keras.models.load_model('trained_model.keras')
#     image = tf.keras.preprocessing.image.load_img(test_image, target_size=(150, 150))
#     input_arr = tf.keras.preprocessing.image.img_to_array(image)
#     input_arr = np.array([input_arr])  # Create a batch size (1 image)
#     input_arr = input_arr / 255.0  # Normalize pixel values
#     predictions = model.predict(input_arr)
#     result_index = np.argmax(predictions)
#     return result_index

# #sidebar
# st.sidebar.title("Dash board")
# app_mode=st.sidebar.selectbox("select page",["Home","About","Disease Recognition"])

# #home page
# if(app_mode=="Home"):
#     st.header("PLANT DISEASE RECOGNITION SYSTEM")
#     image_path="plant-bg.jpg"
#     st.image(image_path,use_column_width=True)
#     st.markdown("""
#      Welcome to the Paddy Plant Disease Recognition System!!🌾
    
# ### 🌾 About Us
#  Welcome to the Paddy Leaf Disease Detection System, a smart and simple way to safeguard your crops from three common paddy diseases: **Bacterial Leaf Blight**, **Brown Spot**, and **Leaf Smut.** Our platform leverages cutting-edge AI to help farmers and agricultural experts diagnose plant health with ease.

# ### 🚀 Our Mission
# We aim to empower farmers by providing accessible, quick, and accurate disease detection for healthier crops and better yields. Through innovation and AI, we’re helping agriculture thrive.

# ### 🛠️ How It Works
# 1. **Upload an Image:** Simply take a photo of the affected paddy leaf and upload it to our system.
# 2. **AI Detection:** Our trained machine learning model analyzes the leaf to detect any signs of the targeted diseases.
# 3. **Instant Results**: Receive instant feedback on the health of your crop and actionable suggestions.
                
# ### 🌟 Why Choose Us?
# 1. **Accuracy:** Our model is designed to provide highly accurate disease detection.
# 2. **User-Friendly:** Built for simplicity, our platform makes it easy for anyone to use, from tech experts to farmers.
# 3. **Fast and Reliable:** Get real-time results to take immediate action for crop management.
# 4. **Expert-backed:** Our system is developed with inputs from agricultural professionals.
                
# ### 🌱 Get Started
# It’s easy! Upload your paddy leaf image and let our AI guide you toward healthier crops today.


#    """)
# ## about page
# elif(app_mode=="About"):
#     st.header("About")
#     image_path="about-us.jpg"
#     st.image(image_path,use_column_width=True)
#     st.markdown("""
    

# ### 📂 Dataset Overview
# Our dataset consists of 120 images, with 40 images for each of the three diseases: Bacterial Leaf Blight, Brown Spot, and Leaf Smut, all in JPG format. The images were manually curated by consulting farmers who provided disease names in their native language (Gujarati), which were later verified with agricultural experts.

# The dataset has been used for rice plant disease detection, focusing on tasks such as feature extraction, image processing, and classification. It has also contributed to research published in IEEE and IOS Press journals, exploring how image features aid in accurate disease classification.
# ### Content
# 1. Train(915 images)
# 2. Test(165 images)
# 3. valid(219 images)
#     """)

# #prediction
# elif(app_mode == "Disease Recognition"):
#     st.header("Disease Recognition")
#     image_path = "disease.jpg"

#     # Custom CSS to style the page and file uploader
#     st.markdown(
#         """
#         <style>
#         /* Set a very light green background for the whole page */
#         .stApp {
#             background-color: #E8F5E9;  /* Very light green background */
#             color: #333;                /* Dark text color for contrast */
#         }

#         /* Style the file uploader */
#         .stFileUploader {
#             border: 2px dashed #4CAF50;  /* Dashed border color */
#             border-radius: 10px;          /* Rounded corners */
#             padding: 20px;                 /* Padding inside the uploader */
#             text-align: center;            /* Center the text */
#             font-size: 16px;               /* Font size */
#             color: #4CAF50;                /* Text color for uploader */
#         }
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

#     # Create two columns
#     col1, col2 = st.columns(2)

#     with col1:
#         # File uploader for drag and drop with custom class
#         test_image = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"], key="file_uploader", label_visibility="collapsed")
        
#         # Predict button below the file uploader
#         if st.button("Predict"):
#             if test_image is not None:
#                 st.write("Our prediction:")
#                 result_index = model_prediction(test_image)
#                 # Define class
#                 class_names = ['Bacterial leaf blight', 'Brown spot', 'Leaf smut']
#                 st.success("Model is predicting it's a {}".format(class_names[result_index]))
#             else:
#                 st.warning("Please upload an image to make a prediction.")

#     with col2:
#         # Display the uploaded image with a specified width
#         if test_image is not None:
#             st.image(test_image, width=600)  # Set the width of the uploaded image
#         else:
#             st.image(image_path, width=600)  # Display default image with specified width

import streamlit as st
import tensorflow as tf
import numpy as np

# TensorFlow model prediction
def model_prediction(test_image):
    model = tf.keras.models.load_model('trained_model.keras')
    image = tf.keras.preprocessing.image.load_img(test_image, target_size=(150, 150))
    input_arr = tf.keras.preprocessing.image.img_to_array(image)
    input_arr = np.array([input_arr])  # Create a batch size (1 image)
    input_arr = input_arr / 255.0  # Normalize pixel values
    predictions = model.predict(input_arr)
    result_index = np.argmax(predictions)
    return result_index

# Sidebar for navigation
st.sidebar.title("Dashboard")
app_mode = st.sidebar.selectbox("Select page", ["Home", "About", "Disease Recognition"])

# Custom CSS to style the page
st.markdown(
    """
    <style>
    /* Gradient Background */
    .stApp {
        background: linear-gradient(to bottom right, #A3C1DA, #E3F2FD); /* Soft blue to light blue */
        color: #000000;              /* Dark text color for contrast */
        padding: 20px;               /* Padding around the content */
    }
    .header {
        display: flex;
        align-items: center;
        justify-content: center;
        background-color: white;     /* White background for the header */
        padding: 20px;               /* Padding for the header */
        position: relative;          /* Positioning for logo */
    }
  
    h1 {
        font-size: 32px;             /* Font size for the header text */
        margin: 0;                   /* Remove default margin */
        text-align: center;          /* Center the text */
    }
    .card {
        background-color: #FFFFFF;
        border-radius: 10px;
        padding: 20px;
        margin: 10px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2); /* Added box shadow */
    }
    .disease-recognition {
        margin: 40px 0;              /* Add margin above and below the section */
    }
    .footer {
        text-align: center;
        padding: 20px;
        background-color: #FFCCCB;   /* Light red for footer */
        border-radius: 10px;          /* Rounded corners for footer */
        position: relative;           /* Positioning footer */
        bottom: 0;
        width: 100%;
        font-size: 14px;              /* Smaller font size for footer */
        color: #333;                  /* Dark text color for contrast */
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Header with Logo


# Continue with the rest of your code...


# Header with Logo


# Home page
if app_mode == "Home":
    # Custom CSS for styling
    st.markdown(
        """
        <style>
        .header-container {
            background-color: white;
            border-radius: 15px; /* Rounded edges */
            padding: 6px; /* Reduced padding around the text */
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2); /* Box shadow */
            text-align: center; /* Center the text */
            margin: 0 auto; /* Center the header */
            margin-bottom: 15px;
            margin-top: -20px; /* Space below the header */
            width: 70%; /* Decrease the width of the header */
            position: sticky; /* Makes the header sticky */
            top: 0; /* Sticks to the top */
            z-index: 1000; /* Ensures it stays on top of other elements */
        }
        .header-container h1 {
            font-size: 24px; /* Adjust font size if necessary */
            margin: 0; /* Remove default margin */
        }
        .card {
            background-color: white;
            border-radius: 15px; /* Rounded edges */
            padding: 20px; /* Padding around the text */
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2); /* Box shadow */
            margin-bottom: 20px; /* Space between cards */
        }
        .image-container {
            margin-top: 20px;
            display: flex; /* Margin above the image */
            justify-content: center;
             /* Center the image */
        }

        .center-image {
        display: flex;
        justify-content: center;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    
    # Header with custom styling
    # Header with custom styling
    st.markdown('<div class="header-container"><h1>PADDY LEAF-DISEASE DETECTION</h1></div>', unsafe_allow_html=True)

# Add multiple images with st.image()
    # st.image(["plant-bag.jpg", "plant-bg.jpg", "disease.jpg"], width=600, caption=["Paddy field", "Healthy crops", "Farmers inspecting fields"])

# You can also arrange images in columns
    col1, col2, col3 = st.columns(3)

    with col1:
            st.image("plant-bag.jpg", use_column_width=True, caption="Healthy Field", width=60)

    with col2:
        st.image("plant-bg.jpg", use_column_width=True, caption="Paddy Crop", width=60)

    with col3:
        st.image("disease.jpg", use_column_width=True, caption="Technology", width=60)

# Continue with your 'About Us' and other sections below...



    # Image with increased size
    # st.image("plant-bag.jpg", width=600)  # Use st.image to display the image
    # st.markdown('<div class="center-image"><img src="plant-bg.jpg" width="1000"></div>', unsafe_allow_html=True)

    # About Us section
    st.markdown(
        """
        <div class="card">
        <h3>🌾 About Us</h3>
        <p>Welcome to the Paddy Leaf Disease Detection System, a smart and simple way to safeguard your crops from three common paddy diseases: <strong>Bacterial Leaf Blight</strong>, <strong>Brown Spot</strong>, and <strong>Leaf Smut.</strong> Our platform leverages cutting-edge AI to help farmers and agricultural experts diagnose plant health with ease.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Our Mission section
    st.markdown(
        """
        <div class="card">
        <h3>🚀 Our Mission</h3>
        <p>We aim to empower farmers by providing accessible, quick, and accurate disease detection for healthier crops and better yields. Through innovation and AI, we’re helping agriculture thrive.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # How It Works section
    st.markdown(
        """
        <div class="card">
        <h3>🛠️ How It Works</h3>
        <ul>
            <li><strong>Upload an Image:</strong> Simply take a photo of the affected paddy leaf and upload it to our system.</li>
            <li><strong>AI Detection:</strong> Our trained machine learning model analyzes the leaf to detect any signs of the targeted diseases.</li>
            <li><strong>Instant Results:</strong> Receive instant feedback on the health of your crop and actionable suggestions.</li>
        </ul>
        </div>
        """,
        unsafe_allow_html=True
    )


# About page
elif app_mode == "About":
    st.header("About")
    st.image("about-us.jpg", use_column_width=True)
    
    st.markdown(
        """
        <div class="card">
        <h3>📂 Dataset Overview</h3>
        <p>Our dataset consists of 120 images, with 40 images for each of the three diseases: Bacterial Leaf Blight, Brown Spot, and Leaf Smut, all in JPG format. The images were manually curated by consulting farmers who provided disease names in their native language (Gujarati), which were later verified with agricultural experts.</p>
        <p>The dataset has been used for rice plant disease detection, focusing on tasks such as feature extraction, image processing, and classification.</p>
        <h4>Content</h4>
        <ul>
            <li>Train (915 images)</li>
            <li>Test (165 images)</li>
            <li>Valid (219 images)</li>
        </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

# Prediction page
elif app_mode == "Disease Recognition":
    st.markdown('<div class="disease-recognition">', unsafe_allow_html=True)
    st.header("Disease Recognition")
    
    image_path = "disease.jpg"

    # File uploader
    st.markdown(
        """
        <div class="card">
        <h3>Upload a Leaf Image</h3>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    test_image = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"], key="file_uploader")

    # Create two columns
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Predict"):
            if test_image is not None:
                st.write("Our prediction:")
                result_index = model_prediction(test_image)
                # Define class
                class_names = ['Bacterial leaf blight', 'Brown spot', 'Leaf smut']
                st.success("Model is predicting it's a {}".format(class_names[result_index]))
            else:
                st.warning("Please upload an image to make a prediction.")

    with col2:
        # Display the uploaded image with a specified width
        if test_image is not None:
            st.image(test_image, width=300)  # Set the width of the uploaded image
        else:
            st.image(image_path, width=300)  # Display default image with specified width

    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown(
    """
    <div class="footer" style="background-color: #FFCCCB; border-radius: 10px; padding: 20px;">
        <p>&copy; 2024 Plant Disease Recognition System | Developed by Nayana and Neha</p>
        <p>For more information, contact us at <a href="mailto:info@plantdiseaserecognition.com">info@plantdiseaserecognition.com</a></p>
    </div>
    """,
    unsafe_allow_html=True
)
