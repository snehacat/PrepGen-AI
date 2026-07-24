import csv
import os
from datetime import datetime

class FeedbackManager:
    def __init__(self, feedback_file='feedback.csv'):
        self.feedback_file = feedback_file
        self._initialize_file()
    
    def _initialize_file(self):
        """Create feedback CSV file if it doesn't exist"""
        if not os.path.exists(self.feedback_file):
            with open(self.feedback_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Timestamp', 'Question Type', 'Difficulty', 'Rating', 'Accurate', 'Helpful', 'Needs Improvement'])
    
    def save_feedback(self, question_type, difficulty, rating, accurate, helpful, needs_improvement):
        """Save user feedback to CSV file"""
        try:
            with open(self.feedback_file, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                writer.writerow([
                    timestamp, 
                    question_type, 
                    difficulty, 
                    rating, 
                    "Yes" if accurate else "No", 
                    "Yes" if helpful else "No", 
                    "Yes" if needs_improvement else "No"
                ])
            
            return True
        
        except Exception as e:
            print(f"Error saving feedback: {str(e)}")
            return False
    
    def get_feedback_stats(self):
        """Get feedback statistics"""
        try:
            stats = {
                'total': 0,
                'helpful': 0,
                'not_helpful': 0,
                'avg_rating': 0.0,
                'accurate_count': 0,
                'needs_improvement_count': 0
            }
            
            if not os.path.exists(self.feedback_file):
                return stats
            
            total_rating = 0
            count_rating = 0
            
            with open(self.feedback_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    stats['total'] += 1
                    
                    # Support legacy and new format
                    is_helpful = False
                    if 'Helpful' in row:
                        is_helpful = row['Helpful'].lower() == 'yes'
                    
                    if is_helpful:
                        stats['helpful'] += 1
                    else:
                        stats['not_helpful'] += 1
                        
                    if 'Rating' in row and row['Rating']:
                        try:
                            total_rating += float(row['Rating'])
                            count_rating += 1
                        except ValueError:
                            pass
                    
                    if 'Accurate' in row and row['Accurate'].lower() == 'yes':
                        stats['accurate_count'] += 1
                    if 'Needs Improvement' in row and row['Needs Improvement'].lower() == 'yes':
                        stats['needs_improvement_count'] += 1
            
            if count_rating > 0:
                stats['avg_rating'] = round(total_rating / count_rating, 2)
            
            return stats
        
        except Exception as e:
            print(f"Error reading feedback: {str(e)}")
            return None
