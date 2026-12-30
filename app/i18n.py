"""English text -> Tamil text. If a text is missing here, English is shown."""

TAMIL = {
    # navbar, footer
    "Dashboard": "டேஷ்போர்டு", "Detect": "கண்டறி", "Weather": "வானிலை", "History": "வரலாறு",
    "Logout": "வெளியேறு", "Login": "உள்நுழை", "Register": "பதிவு செய்",
    "AI guidance only. Please confirm with your agriculture officer before treating crops.":
        "இது செயற்கை நுண்ணறிவு வழிகாட்டுதல் மட்டுமே. பயிருக்கு சிகிச்சை அளிக்கும் முன் உங்கள் வேளாண் அலுவலரிடம் உறுதிசெய்யுங்கள்.",
    # home
    "Find crop diseases early": "பயிர் நோய்களை முன்கூட்டியே கண்டறியுங்கள்",
    "Upload a photo of a leaf. Our AI model suggests the possible disease and shows simple guidance.":
        "இலையின் புகைப்படத்தைப் பதிவேற்றுங்கள். எங்கள் செயற்கை நுண்ணறிவு மாதிரி சாத்தியமான நோயைக் கூறி எளிய வழிகாட்டுதலைத் தரும்.",
    "Detect disease": "நோயைக் கண்டறி", "Get started": "தொடங்குங்கள்",
    "1. Upload": "1. பதிவேற்று", "Select your crop and upload a clear leaf photo.": "உங்கள் பயிரைத் தேர்ந்தெடுத்து தெளிவான இலைப் புகைப்படத்தைப் பதிவேற்றுங்கள்.",
    "2. Detect": "2. கண்டறி", "The AI model shows the possible disease and confidence.": "செயற்கை நுண்ணறிவு மாதிரி சாத்தியமான நோயையும் நம்பகத்தன்மையையும் காட்டும்.",
    "3. Learn": "3. அறிந்துகொள்", "Read symptoms, prevention and guidance. Records are saved in your history.":
        "அறிகுறிகள், தடுப்பு முறைகள், வழிகாட்டுதலைப் படியுங்கள். பதிவுகள் உங்கள் வரலாற்றில் சேமிக்கப்படும்.",
    # register / login
    "Farmer Registration": "விவசாயி பதிவு", "Name": "பெயர்", "Mobile number": "கைபேசி எண்", "Email": "மின்னஞ்சல்",
    "Password (min 6 characters)": "கடவுச்சொல் (குறைந்தது 6 எழுத்துகள்)", "Password": "கடவுச்சொல்",
    "Village": "கிராமம்", "District": "மாவட்டம்", "Preferred language": "விருப்ப மொழி",
    "Already registered?": "ஏற்கனவே பதிவு செய்துவிட்டீர்களா?", "New farmer?": "புதிய விவசாயியா?",
    "Password must have at least 6 characters.": "கடவுச்சொல் குறைந்தது 6 எழுத்துகள் இருக்க வேண்டும்.",
    "Enter a 10-digit mobile number.": "10 இலக்க கைபேசி எண்ணை உள்ளிடுங்கள்.",
    "This email is already registered.": "இந்த மின்னஞ்சல் ஏற்கனவே பதிவு செய்யப்பட்டுள்ளது.",
    "Wrong email or password.": "மின்னஞ்சல் அல்லது கடவுச்சொல் தவறு.",
    # dashboard
    "Welcome,": "வணக்கம்,", "Detect Crop Disease": "பயிர் நோயைக் கண்டறி", "Upload a leaf photo.": "இலைப் புகைப்படத்தைப் பதிவேற்றுங்கள்.",
    "Start": "தொடங்கு", "Crop Health History": "பயிர் நல வரலாறு", "record(s) saved.": "பதிவு(கள்) சேமிக்கப்பட்டுள்ளன.",
    "View": "பார்", "Forecast and crop guidance.": "வானிலை முன்னறிவிப்பு மற்றும் பயிர் வழிகாட்டுதல்.", "Check": "பார்",
    "Recent results": "சமீபத்திய முடிவுகள்", "No results yet. Try your first detection.": "இன்னும் முடிவுகள் இல்லை. முதல் கண்டறிதலை முயற்சிக்கவும்.",
    "Inconclusive": "உறுதியாகக் கூற இயலவில்லை",
    # detect
    "Crop": "பயிர்", "Tomato": "தக்காளி (Tomato)", "Leaf photo (JPG or PNG)": "இலைப் புகைப்படம் (JPG அல்லது PNG)",
    "The AI model is not added yet. See README, step \"AI model\".": "செயற்கை நுண்ணறிவு மாதிரி இன்னும் சேர்க்கப்படவில்லை.",
    "The AI model is not added yet. Train it first (see README, step 'AI model').": "செயற்கை நுண்ணறிவு மாதிரி இன்னும் சேர்க்கப்படவில்லை.",
    "Please select a crop from the list.": "பட்டியலில் இருந்து ஒரு பயிரைத் தேர்ந்தெடுங்கள்.",
    "The image is larger than 8 MB.": "படம் 8 MB-ஐ விடப் பெரியது.",
    "The file could not be read as an image. Please upload a JPG or PNG photo.": "கோப்பைப் படமாகப் படிக்க முடியவில்லை. JPG அல்லது PNG புகைப்படத்தைப் பதிவேற்றுங்கள்.",
    "Only JPG and PNG images are supported.": "JPG மற்றும் PNG படங்கள் மட்டுமே ஏற்கப்படும்.",
    "The image is too small. Please upload a clearer, larger photo.": "படம் மிகச் சிறியது. தெளிவான, பெரிய புகைப்படத்தைப் பதிவேற்றுங்கள்.",
    "The photo looks blurry. Please take a sharper photo in good light.": "புகைப்படம் மங்கலாக உள்ளது. நல்ல வெளிச்சத்தில் தெளிவான புகைப்படம் எடுங்கள்.",
    "This does not look like a leaf photo. Please upload a close photo of a leaf.": "இது இலைப் புகைப்படம் போலத் தெரியவில்லை. இலையின் அருகிலிருந்து எடுத்த புகைப்படத்தைப் பதிவேற்றுங்கள்.",
    # result
    "Prediction": "கணிப்பு", "Confidence": "நம்பகத்தன்மை", "Status": "நிலை", "Healthy": "ஆரோக்கியம்",
    "Potential disease detected": "நோய் இருக்க வாய்ப்பு", "Symptoms": "அறிகுறிகள்", "Possible causes": "சாத்தியமான காரணங்கள்",
    "Prevention": "தடுப்பு முறைகள்", "Guidance": "வழிகாட்டுதல்", "New detection": "புதிய கண்டறிதல்",
    "The model is not sure about this photo (closest match: {name}). Please take another clear photo of one leaf in good light, or ask an agriculture officer.":
        "இந்தப் புகைப்படம் பற்றி மாதிரிக்கு உறுதியில்லை (நெருங்கிய பொருத்தம்: {name}). நல்ல வெளிச்சத்தில் ஒரு இலையை மீண்டும் தெளிவாகப் படம் எடுங்கள், அல்லது வேளாண் அலுவலரிடம் கேளுங்கள்.",
    "This is AI guidance, not a final diagnosis. Please confirm with your agriculture officer or TNAU before using any treatment.":
        "இது செயற்கை நுண்ணறிவு வழிகாட்டுதல், இறுதி நோயறிதல் அல்ல. எந்த சிகிச்சையையும் பயன்படுத்தும் முன் உங்கள் வேளாண் அலுவலர் அல்லது TNAU-விடம் உறுதிசெய்யுங்கள்.",
    # history
    "Photo": "புகைப்படம்", "Date": "தேதி", "Result": "முடிவு", "No records yet.": "இன்னும் பதிவுகள் இல்லை.",
    # weather
    "Show weather": "வானிலையைக் காட்டு", "Temperature": "வெப்பநிலை", "Humidity": "ஈரப்பதம்", "Rain now": "தற்போதைய மழை",
    "5-day forecast": "5 நாள் முன்னறிவிப்பு", "Max": "அதிகபட்சம்", "Min": "குறைந்தபட்சம்", "Rain": "மழை", "Rain chance": "மழை வாய்ப்பு",
    "Guidance for Tomato": "தக்காளிக்கான வழிகாட்டுதல்",
    "These are simple guidance rules, not official warnings. For official weather warnings, check the India Meteorological Department (IMD).":
        "இவை எளிய வழிகாட்டுதல் விதிகள் மட்டுமே, அதிகாரப்பூர்வ எச்சரிக்கைகள் அல்ல. அதிகாரப்பூர்வ எச்சரிக்கைகளுக்கு இந்திய வானிலை ஆய்வு மையத்தை (IMD) பாருங்கள்.",
    "Type your district or town to see the weather.": "வானிலை பார்க்க உங்கள் மாவட்டம் அல்லது ஊரின் பெயரை உள்ளிடுங்கள்.",
    "Could not find '{place}'. Try the district name in English.": "'{place}' கிடைக்கவில்லை. மாவட்டப் பெயரை ஆங்கிலத்தில் முயற்சிக்கவும்.",
    "Weather service is not reachable now. Check your internet and try again.": "வானிலை சேவையை இப்போது அணுக முடியவில்லை. இணையத்தைச் சரிபார்த்து மீண்டும் முயற்சிக்கவும்.",
    "Heavy rain is possible in the next 5 days.": "அடுத்த 5 நாட்களில் கனமழை பெய்ய வாய்ப்புள்ளது.",
    "Very hot weather (38 °C or more) is expected.": "மிக அதிக வெப்பம் (38 °C அல்லது அதற்கு மேல்) எதிர்பார்க்கப்படுகிறது.",
    "Rain is likely in the next 2 days. Delay irrigation and spraying, and check that water drains out of the field.":
        "அடுத்த 2 நாட்களில் மழை வர வாய்ப்புள்ளது. நீர்ப்பாசனம் மற்றும் மருந்து தெளிப்பைத் தள்ளிவையுங்கள்; வயலில் தண்ணீர் தேங்காமல் வடிகிறதா என்று பாருங்கள்.",
    "Humidity is high. Fungal diseases such as late blight and leaf mold spread easily in humid, cool weather. Check your leaves every day.":
        "ஈரப்பதம் அதிகம். தாமதக் கருகல், இலை பூஞ்சை போன்ற பூஞ்சை நோய்கள் குளிர்ந்த, ஈரமான வானிலையில் எளிதில் பரவும். தினமும் இலைகளைப் பாருங்கள்.",
    "Hot days ahead. Irrigate early morning or evening, and watch for spider mites on the underside of leaves.":
        "வெப்பமான நாட்கள் வருகின்றன. அதிகாலை அல்லது மாலையில் நீர்ப்பாசனம் செய்யுங்கள்; இலைகளின் அடியில் சிலந்திப் பேன் உள்ளதா என்று பாருங்கள்.",
    "No rain is expected for 5 days. Check soil moisture and irrigate if the top soil is dry.":
        "5 நாட்களுக்கு மழை எதிர்பார்க்கப்படவில்லை. மண் ஈரப்பதத்தைப் பார்த்து, மேல் மண் உலர்ந்திருந்தால் நீர் பாய்ச்சுங்கள்.",
    "Weather looks normal. Continue regular crop care and field checks.": "வானிலை சாதாரணமாக உள்ளது. வழக்கமான பயிர் பராமரிப்பையும் வயல் பார்வையையும் தொடருங்கள்.",
}


def translate(text, lang):
    return TAMIL.get(text, text) if lang == "ta" else text
