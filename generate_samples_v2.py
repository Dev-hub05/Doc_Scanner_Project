import cv2
import numpy as np
import os

INPUT_DIR = "inputs"
OUTPUT_DIR = "outputs"
os.makedirs(INPUT_DIR, exist_ok=True)

def cleanup_old_files():
    old_files = ["doc1_text.jpg", "doc2_form.jpg", "doc3_gradient.jpg"]
    for f in old_files:
        path = os.path.join(INPUT_DIR, f)
        if os.path.exists(path):
            os.remove(path)
            print(f"Removed old sample: {f}")
    
    # Also clean outputs to avoid confusion
    if os.path.exists(OUTPUT_DIR):
        for f in os.listdir(OUTPUT_DIR):
            if f != ".gitkeep":
                os.remove(os.path.join(OUTPUT_DIR, f))
        print("Cleaned old output files.")

def create_printed_textbook():
    """Simulates a printed textbook page with two columns and a diagram."""
    img = np.ones((1000, 800, 3), dtype=np.uint8) * 255
    # Add subtle paper texture
    noise = np.random.randint(0, 5, (1000, 800, 3), dtype=np.uint8)
    img = cv2.subtract(img, noise)
    
    font = cv2.FONT_HERSHEY_COMPLEX
    # Header
    cv2.putText(img, "CHAPTER 4: IMAGE SENSING", (50, 80), font, 1.2, (50, 50, 50), 2)
    
    # Left Column Text
    for i in range(150, 900, 30):
        cv2.putText(img, "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod.", 
                    (50, i), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (20, 20, 20), 1)
        
    # Right Column Text
    for i in range(150, 600, 30):
        cv2.putText(img, "Ut enim ad minim veniam, quis nostrud exercitation.", 
                    (450, i), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (20, 20, 20), 1)
    
    # Diagram box
    cv2.rectangle(img, (450, 650), (750, 900), (80, 80, 80), 2)
    cv2.putText(img, "Fig 4.1: Sensor Array", (470, 890), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.circle(img, (600, 770), 50, (100, 100, 100), 2)
    
    path = os.path.join(INPUT_DIR, "doc1_printed.jpg")
    cv2.imwrite(path, img)
    print(f"Created {path}")

def create_scanned_pdf():
    """Simulates a clean PDF scan with a logo and formal text."""
    img = np.ones((1100, 850, 3), dtype=np.uint8) * 253 # Slightly off-white
    
    # Logo Mockup
    cv2.rectangle(img, (50, 50), (150, 150), (0, 0, 150), -1)
    cv2.putText(img, "CORP", (60, 110), cv2.FONT_HERSHEY_TRIPLEX, 0.8, (255, 255, 255), 2)
    
    cv2.putText(img, "OFFICIAL SCAN - INVOICE #9921", (200, 100), cv2.FONT_HERSHEY_HELVETICA if hasattr(cv2, 'FONT_HERSHEY_HELVETICA') else cv2.FONT_HERSHEY_DUPLEX, 1, (0, 0, 0), 2)
    cv2.line(img, (50, 180), (800, 180), (0, 0, 0), 2)
    
    # Table data
    rows = ["ID", "Description", "Quantity", "Price", "Total"]
    x_pos = [60, 200, 500, 600, 750]
    for i, head in enumerate(rows):
        cv2.putText(img, head, (x_pos[i], 220), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
        
    for y in range(260, 600, 40):
        cv2.line(img, (50, y), (800, y), (200, 200, 200), 1)
        
    path = os.path.join(INPUT_DIR, "doc2_scanned.png")
    cv2.imwrite(path, img)
    print(f"Created {path}")

def create_camera_mobile():
    """Simulates a mobile photo with lighting gradient and perspective."""
    # Start with a document
    doc = np.ones((1200, 1000, 3), dtype=np.uint8) * 255
    cv2.putText(doc, "MOBILE CAMERA CAPTURE", (100, 150), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 0, 0), 3)
    for i in range(250, 1100, 50):
        cv2.putText(doc, "Handwritten-style note simulation. Test for sampling...", 
                    (100, i), cv2.FONT_HERSHEY_SCRIPT_SIMPLEX if hasattr(cv2, 'FONT_HERSHEY_SCRIPT_SIMPLEX') else cv2.FONT_HERSHEY_SIMPLEX, 0.8, (50, 0, 0), 1)

    # Apply perspective transform
    rows, cols, ch = doc.shape
    pts1 = np.float32([[0,0], [cols,0], [0,rows], [cols,rows]])
    pts2 = np.float32([[100,50], [cols-50,150], [50,rows-50], [cols-100,rows-150]])
    M = cv2.getPerspectiveTransform(pts1, pts2)
    doc_warped = cv2.warpPerspective(doc, M, (cols, rows), borderMode=cv2.BORDER_CONSTANT, borderValue=(150, 150, 150))
    
    # Lighting Gradient (Simulate natural light from top-left)
    gradient = np.zeros((rows, cols), dtype=np.float32)
    for i in range(rows):
        for j in range(cols):
            # Distance from top-left
            dist = np.sqrt(i**2 + j**2)
            gradient[i, j] = max(0, 1.2 - (dist / (rows + cols)))
            
    gradient = cv2.merge([gradient, gradient, gradient])
    doc_final = (doc_warped * gradient).astype(np.uint8)
    
    # Add digital grain/noise
    noise = np.random.normal(0, 8, doc_final.shape).astype(np.uint8)
    doc_final = cv2.add(doc_final, noise)
    
    path = os.path.join(INPUT_DIR, "doc3_camera.jpg")
    cv2.imwrite(path, doc_final)
    print(f"Created {path}")

if __name__ == "__main__":
    cleanup_old_files()
    create_printed_textbook()
    create_scanned_pdf()
    create_camera_mobile()
