# 🌱 VegSpace Sri Lanka - Home Vegetable Garden Planning Tool

A comprehensive, interactive crop space planning tool designed specifically for Sri Lankan home gardeners, using Department of Agriculture Sri Lanka recommendations for optimal plant spacing and intercropping.

## 🚀 Features

### **Core Functionality**
- **Plot Planning**: Support for rectangle, circle, and irregular plot shapes
- **Crop Selection**: Database of 20+ Sri Lankan vegetables with official spacing recommendations
- **Plant Calculations**: Accurate plant count calculations based on plot dimensions
- **Margin Management**: Automatic border margins and walkway calculations

### **Advanced Intercropping**
- **Equal Space Allocation**: Automatic equal distribution among selected crops
- **Custom Allocation**: User-defined percentage allocation for each crop
- **Multi-Crop Support**: Plan up to 6 different crops in a single plot
- **Spacing Optimization**: Department of Agriculture approved spacing guidelines

### **Visual Planning Tools**
- **ASCII Diagram Generation**: Two-level visualization system
- **Plot Layout Overview**: Crop zones with distinct symbols and proportionate spaces
- **Plant-Level Layout**: Individual plant positions for precise planting guidance
- **Unique Crop Symbols**: Each crop type represented by distinct symbols (●◆▲■★♦)

## 🛠️ Technology Stack

- **Backend**: Django 5.2.5 (Python web framework)
- **Database**: SQLite (with Django ORM)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Calculations**: Python with Decimal precision
- **Deployment**: Development server ready for production deployment

## 📋 Requirements

- Python 3.8+
- Django 5.2.5
- Virtual environment support

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Tharmendra711/Home-Vegetable-Garden.git
cd Home-Vegetable-Garden
```

### 2. Create Virtual Environment
```bash
python -m venv myenv
myenv\Scripts\activate  # Windows
# or
source myenv/bin/activate  # Linux/Mac
```

### 3. Install Dependencies
```bash
pip install django
```

### 4. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Populate Crop Database
```bash
python populate_crops.py
```

### 6. Start Development Server
```bash
python manage.py runserver
```

### 7. Access Application
Open your browser and navigate to: `http://127.0.0.1:8000/`

## 📊 Database Schema

### Crop Model
- **Name**: Crop name (e.g., Bitter Gourd, Brinjal, Cabbage)
- **Spacing**: Row spacing and in-row spacing in centimeters
- **Category**: Vegetable, Legume, or Gourd
- **Planting Season**: Optimal planting periods
- **Harvest Time**: Expected harvest duration
- **Growth Type**: Vine or Bush classification

### Plot Model
- **Shape**: Rectangle, Circle, or Irregular
- **Dimensions**: Length and width in meters
- **Margins**: Border margins and walkway widths
- **Creation Date**: Timestamp for tracking

## 🎯 Usage Guide

### **Basic Plot Planning**
1. Enter plot dimensions (length × width)
2. Select plot shape (rectangle/circle/irregular)
3. Choose single crop for mono-cropping
4. Click "Calculate Plant Counts"

### **Intercropping Planning**
1. Select multiple crops (up to 6)
2. Choose allocation method:
   - **Equal**: Automatic equal distribution
   - **Custom**: Enter percentages manually
3. View results with ASCII diagrams

### **Understanding Results**
- **Plant Counts**: Total plants, plants per row, number of rows
- **Area Allocation**: Percentage and square meter allocation
- **Visual Layouts**: ASCII diagrams showing crop zones and plant positions
- **Spacing Details**: Official Department of Agriculture recommendations

## 🌿 Supported Crops

### **Vegetables**
- Bitter Gourd, Brinjal, Cabbage, Carrot, Cauliflower
- Green Chili, Leeks, Long Bean, Okra, Onion
- Potato, Pumpkin, Radish, Snake Gourd, Tomato
- Winged Bean, Yard Long Bean

### **Legumes**
- Cowpea, Green Gram

### **Gourds**
- Various gourd varieties with specific spacing requirements

## 📐 Calculation Methodology

### **Spacing Calculations**
- Converts Department of Agriculture spacing from cm to meters
- Applies border margins (default: 0.5m) and walkways (default: 0.3m)
- Calculates usable area after margin deduction

### **Plant Count Logic**
- **Mono-cropping**: Full plot area utilization
- **Intercropping**: Proportional area allocation based on percentages
- **Row Calculations**: Floor division for practical plant placement
- **Total Plants**: Plants per row × Number of rows

### **ASCII Diagram Generation**
- **Scale Factors**: Proportional representation based on plot dimensions
- **Crop Zones**: Distinct symbols for each crop type
- **Plant Positions**: Individual plant placement visualization
- **Proportionate Spaces**: Accurate allocation representation

## 🔧 Customization

### **Adding New Crops**
1. Update `populate_crops.py` with new crop data
2. Include spacing recommendations from Department of Agriculture
3. Run population script to add to database

### **Modifying Spacing Guidelines**
1. Edit crop spacing in database or population script
2. Spacing follows official Sri Lankan agricultural standards
3. All calculations automatically use updated values

### **Plot Shape Extensions**
- Rectangle and Circle shapes fully implemented
- Irregular shape framework ready for custom algorithms
- Easy to add new shape calculations

## 🧪 Testing

### **Run Test Scripts**
```bash
# Test enhanced features
python test_enhanced_features.py

# Test ASCII diagrams
python test_ascii_diagrams.py
```

### **Test Scenarios**
- Mono-cropping calculations
- Equal allocation intercropping
- Custom percentage allocation
- ASCII diagram generation
- Error handling and edge cases

## 📱 Web Interface Features

### **Responsive Design**
- Mobile-friendly interface
- Clean, modern styling
- Intuitive user experience
- Professional appearance

### **Dynamic Forms**
- Real-time crop selection
- Custom allocation inputs
- Automatic validation
- User-friendly error messages

### **Results Display**
- Comprehensive crop information
- ASCII diagram integration
- Detailed spacing breakdown
- Professional formatting

## 🌟 Key Benefits

### **For Home Gardeners**
- **Accurate Planning**: Official spacing recommendations
- **Space Optimization**: Maximum plant utilization
- **Visual Guidance**: Clear planting layouts
- **Professional Results**: Department of Agriculture standards

### **For Agricultural Education**
- **Learning Tool**: Understanding crop spacing
- **Planning Practice**: Real-world garden planning
- **Best Practices**: Official Sri Lankan guidelines
- **Visual Learning**: ASCII diagram representations

## 🔮 Future Enhancements

### **Planned Features**
- **PDF Export**: Save plans as printable documents
- **Crop Recommendations**: Seasonal planting suggestions
- **Weather Integration**: Planting advice based on weather
- **3D Visualization**: Enhanced plot layouts
- **Multi-language Support**: Sinhala/Tamil interface
- **Advanced Optimization**: Maximum yield calculations

### **Technical Improvements**
- **API Enhancements**: RESTful endpoints for mobile apps
- **Database Optimization**: Performance improvements
- **User Accounts**: Save and share garden plans
- **Cloud Deployment**: Web-based access

## 🤝 Contributing

### **Development Setup**
1. Fork the repository
2. Create feature branch
3. Implement changes
4. Test thoroughly
5. Submit pull request

### **Code Standards**
- Follow Django best practices
- Maintain code documentation
- Include test coverage
- Follow PEP 8 Python guidelines

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Department of Agriculture Sri Lanka**: For official spacing recommendations
- **Sri Lankan Agricultural Community**: For local knowledge and feedback
- **Open Source Community**: For tools and frameworks used

## 📞 Support

For questions, issues, or contributions:
- **Repository**: [https://github.com/Tharmendra711/Home-Vegetable-Garden](https://github.com/Tharmendra711/Home-Vegetable-Garden)
- **Issues**: Use GitHub Issues for bug reports and feature requests

## 🎉 Getting Started

Ready to plan your perfect home vegetable garden? 

1. **Clone the repository**
2. **Follow installation steps**
3. **Start planning your garden**
4. **Enjoy fresh, home-grown vegetables!**

---

**🌱 Happy Gardening from VegSpace Sri Lanka! 🌱**

*Empowering Sri Lankan home gardeners with professional planning tools and official agricultural guidance.*
