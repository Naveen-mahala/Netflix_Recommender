# Netflix Movie Recommender System

A content-based movie recommendation system built with Streamlit and machine learning that suggests Netflix movies based on your viewing preferences.

## 🎬 Features

- **Content-Based Filtering**: Recommends movies based on director, cast, genre, and description
- **Interactive Web Interface**: User-friendly Streamlit web app
- **Multi-Movie Selection**: Select multiple movies you've watched to get better recommendations
- **Real-Time Recommendations**: Instant results based on your selections
- **TF-IDF Vectorization**: Advanced text processing for accurate similarity matching

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project files**
   ```
   # Make sure you have these files in your project directory:
   - netflix_recommender.py
   - netflix_titles.csv
   ```

2. **Install required dependencies**
   ```bash
   pip install streamlit pandas scikit-learn
   ```

3. **Download the Netflix dataset**
   - Place `netflix_titles.csv` in `C:/Users/navin/Downloads/` directory
   - Or update the file path in the code to match your dataset location

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run netflix_recommender.py
   ```

2. **Access the web interface**
   - Open your browser and go to: `http://localhost:8501`
   - The app will automatically open in your default browser

## 📖 How to Use

1. **Select Movies**: Choose movies you have watched from the dropdown menu
2. **Get Recommendations**: Click the "Get Recommendations" button
3. **View Results**: See personalized movie recommendations based on your selections

## 🔧 Technical Details

### Algorithm
- **Content-Based Filtering**: Uses movie features (director, cast, genre, description)
- **TF-IDF Vectorization**: Converts text features into numerical vectors
- **Cosine Similarity**: Measures similarity between movies using linear kernel

### Data Processing
- Removes duplicate titles
- Handles missing values
- Combines multiple features for better recommendations

### Features Used
- **Director**: Movie director information
- **Cast**: Actor/actress information
- **Genre**: Movie categories and genres
- **Description**: Movie plot summaries

## 📁 Project Structure

```
netflix_recommender/
├── netflix_recommender.py    # Main application file
├── netflix_titles.csv        # Netflix dataset
└── README.md                # This file
```

## 🛠️ Dependencies

- **streamlit**: Web application framework
- **pandas**: Data manipulation and analysis
- **scikit-learn**: Machine learning library for TF-IDF and similarity calculations

## 📊 Dataset

The application uses the Netflix Titles dataset containing:
- Movie and TV show titles
- Director and cast information
- Genres and categories
- Plot descriptions
- Release dates and ratings

## 🎯 How It Works

1. **Data Loading**: Loads Netflix titles dataset
2. **Feature Engineering**: Combines director, cast, genre, and description
3. **Vectorization**: Converts text features to TF-IDF vectors
4. **Similarity Calculation**: Computes similarity between selected and all movies
5. **Recommendation**: Returns top similar movies (excluding already watched)

## 🔍 Troubleshooting

### Common Issues

1. **File not found error**
   - Ensure `netflix_titles.csv` is in the correct location
   - Update the file path in the code if needed

2. **Missing dependencies**
   - Run: `pip install streamlit pandas scikit-learn`

3. **Port already in use**
   - Streamlit will automatically use the next available port
   - Check the terminal output for the correct URL

### Performance Tips

- The app loads the entire dataset into memory
- For large datasets, consider using a subset for faster loading
- Recommendations are computed in real-time

## 🤝 Contributing

Feel free to contribute to this project by:
- Adding new features
- Improving the recommendation algorithm
- Enhancing the user interface
- Fixing bugs or issues

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Netflix for the dataset
- Streamlit for the web framework
- Scikit-learn for machine learning capabilities

---

**Happy Movie Watching! 🍿** 