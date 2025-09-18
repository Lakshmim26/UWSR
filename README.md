🌊 Underwater Image Enhancement

Enhance underwater images using Streamlit, OpenCV, and Python. This project applies image enhancement techniques like white balance correction to improve the clarity and visibility of underwater images.

📌 Features

Upload underwater images (.jpg, .jpeg, .png)

Automatic white balance correction

Display of original vs. enhanced image

Download option for the enhanced image

Easy-to-use Streamlit web interface

🛠️ Tech Stack

Frontend/UI: Streamlit

Image Processing: OpenCV, Pillow, NumPy

Language: Python 3.x

📂 Project Structure
UWSR/
│── app.py              # Streamlit app entry point  
│── enhancement.py      # Image enhancement logic  
│── requirements.txt    # Required dependencies  

⚙️ Installation & Setup

Clone the repository

git clone https://github.com/Lakshmim26/UWSR.git
cd UWSR


Create & activate virtual environment (recommended)

python -m venv water
# On Windows
water\Scripts\activate
# On Mac/Linux
source water/bin/activate


Install dependencies

pip install -r requirements.txt


Run the Streamlit app

streamlit run app.py

📸 Usage

Open the app in your browser (default: http://localhost:8501)

Upload an underwater image

View the original and enhanced images side by side

Download the enhanced image

🚀 Future Improvements

Add histogram equalization for contrast enhancement

Implement dehazing for turbid waters

Support for batch processing

🤝 Contributing

Contributions are welcome! Feel free to fork this repo and submit pull requests with improvements.
