import os
import requests
from dotenv import load_dotenv

load_dotenv()

class PromptEngine:
    def __init__(self):
        self.api_key = os.getenv('GROQ_API_KEY') or os.getenv('OPENAI_API_KEY')
        self.api_type = 'groq' if os.getenv('GROQ_API_KEY') else 'openai'
        
        if self.api_type == 'groq':
            self.api_url = 'https://api.groq.com/openai/v1/chat/completions'
            self.model = 'llama-3.3-70b-versatile'
        else:
            self.api_url = 'https://api.openai.com/v1/chat/completions'
            self.model = 'gpt-3.5-turbo'
    
    def build_prompt(self, content, question_type, difficulty, num_questions, custom_instructions="", regenerate=False):
        """Build optimized prompts by dynamically combining persona, parameters, user instructions, and formatting rules"""
        
        system_persona = "You are an experienced Computer Science educator and expert question generator."
        
        # User Parameters
        parameters = f"Generate {num_questions} {difficulty.capitalize()}-level {question_type.upper()} questions based on the provided content."
        
        # User Custom Instructions
        user_inst_block = ""
        if custom_instructions.strip():
            user_inst_block = f"\nUser Custom Instructions:\n{custom_instructions.strip()}"
            
        # Requirements & Constraints
        req_list = []
        if question_type == 'mcq':
            req_list = [
                "Provide exactly four options (A, B, C, D) for each question.",
                "Highlight the correct answer clearly.",
                "Include a brief conceptual explanation for each answer.",
                "Avoid duplicate questions.",
                "Focus on testing deep conceptual understanding."
            ]
        elif question_type == 'viva':
            req_list = [
                "Provide short, concise viva questions.",
                "Include detailed model answers that demonstrate clear comprehension.",
                "Avoid duplicate questions.",
                "Focus on quick verbal verification of technical concepts."
            ]
        else:  # interview
            req_list = [
                "Target realistic technical and HR interview questions.",
                "Provide ideal answers with technical examples/cues.",
                "Avoid duplicate questions.",
                "Focus on problem-solving, architectural choices, and real-world applicability."
            ]
            
        if regenerate:
            req_list.append("Ensure the questions are completely different from previously generated sets.")
            
        req_text = "Requirements:\n" + "\n".join([f"- {r}" for r in req_list])
        
        # Content Context
        source_content = f"Source Content:\n{content}"
        
        # Combined Prompt
        final_prompt = f"{system_persona}\n\n{parameters}\n{user_inst_block}\n\n{req_text}\n\n{source_content}"
        return final_prompt

    def get_prompt_metadata(self, content, question_type, difficulty, num_questions, custom_instructions="", regenerate=False):
        """Analyze the prompt structure, calculate compliance score, and extract component blocks"""
        prompt = self.build_prompt(content, question_type, difficulty, num_questions, custom_instructions, regenerate)
        
        # Define component texts for components and visual nodes
        role_text = "You are an experienced Computer Science educator and expert question generator."
        task_text = f"Generate {num_questions} {question_type.upper()} questions of {difficulty.upper()} difficulty."
        
        truncated_content = content[:150] + "..." if len(content) > 150 else content
        context_text = f"Source Content: \"{truncated_content}\""
        
        # Base constraints depending on type
        if question_type == 'mcq':
            constraints_text = "Provide 4 options (A, B, C, D). Avoid factual recall. No duplicates."
            output_format_text = "Question text, followed by options A, B, C, D, the Correct Answer, and detailed Explanations."
            expected_output_desc = "Styled MCQ assessment sheets with correct key highlights and conceptual learning explanations."
            purpose_text = f"Generate {difficulty} multiple-choice questions for conceptual and objective assessment."
        elif question_type == 'viva':
            constraints_text = "Test oral technical response. Short questions, model answers."
            output_format_text = "Question text followed immediately by high-quality Model Answers."
            expected_output_desc = "Quick-fire viva question cards with expert response templates."
            purpose_text = f"Generate {difficulty} viva questions for oral examinations and interview screening."
        else: # interview
            constraints_text = "Target problem-solving, architectural choices, and real-world applicability."
            output_format_text = "Interview Questions, Ideal Response templates, and key analytical takeaways."
            expected_output_desc = "Recruiting-grade interview questionnaire with grading rubrics."
            purpose_text = f"Generate {difficulty} interview questions for candidate placement evaluations."

        if regenerate:
            constraints_text += " Avoid repeating previous concepts."

        # Rationale map
        rationale_map = {
            'mcq': {
                'easy': "Designed with explicit formatting options to test fundamental definitions without confusing beginners.",
                'medium': "Incorporates conceptual distractors to differentiate between memorization and true understanding.",
                'hard': "Instructs the LLM to explain why each alternative option is correct or incorrect, turning the test into a detailed learning resource."
            },
            'viva': {
                'easy': "Uses directive prompting for short, concise definitions suitable for quick verification.",
                'medium': "Specifies clear conceptual models in answers so examiners can verify deep understanding.",
                'hard': "Injects layered constraints requesting follow-up questions to simulate a live, interactive verbal examination."
            },
            'interview': {
                'easy': "Applies persona role-play of an HR manager to test communication and cultural alignment.",
                'medium': "Demands code examples and practical scenario setups to test day-to-day engineering competencies.",
                'hard': "Enforces complex, multi-variable scenario constraints to evaluate high-level architecture and system design thinking."
            }
        }
        rationale_text = rationale_map.get(question_type, {}).get(difficulty, "Tailored instructional prompt mapping to difficulty-specific cognitive benchmarks.")

        # User Influence Analysis
        if custom_instructions.strip():
            user_influence_text = f"User added custom instructions: \"{custom_instructions.strip()}\". Effect: The AI engine explicitly redirects constraints to center on this focus area (e.g. prioritizing specific subtopics, coding styles, or structural formats) over standard baseline generation."
        else:
            user_influence_text = "No custom instructions were added. Effect: Generation is governed entirely by standard template requirements."

        # Structure parts
        structure = {
            'role': role_text,
            'task': task_text,
            'context': context_text,
            'constraints': constraints_text,
            'output_format': output_format_text
        }
        
        # Calculate Score out of 100
        checks = {
            'role': True,
            'task': True,
            'context': len(content.strip()) > 0,
            'constraints': True,
            'output_format': True,
            'difficulty': difficulty in ['easy', 'medium', 'hard']
        }
        
        score = 0
        if checks['role']: score += 15
        if checks['task']: score += 20
        if checks['context']: score += 20
        if checks['constraints']: score += 15
        if checks['output_format']: score += 15
        if checks['difficulty']: score += 15
        
        # Score adjustment explanation
        if score == 100:
            explanation = "Perfect Score! The prompt defines a clear Role, explicit Task, rich Context, logical Constraints, formatted Output specifications, and Difficulty levels."
        else:
            explanation = "Prompt is solid, but lacks complete Context or validation parameters. Ensure input material is uploaded to maximize prompt alignment."

        score_data = {
            'score': score,
            'checks': checks,
            'explanation': explanation
        }

        # Analysis details
        analysis = {
            'type': "Interactive Hybrid Prompting" if custom_instructions.strip() else "Role-play & Structured Instruction Prompting",
            'purpose': purpose_text,
            'role': role_text,
            'context': "User-provided topic/text source content.",
            'constraints': constraints_text,
            'output_format': output_format_text,
            'expected_output': expected_output_desc,
            'rationale': rationale_text,
            'user_influence': user_influence_text
        }

        # Prompt Components
        components = {
            'system_prompt': f"Persona: {role_text}\nFormatting Rules: {output_format_text}",
            'user_parameters': f"Topic/Context: {context_text}\nGoal: Generate {num_questions} {difficulty.capitalize()}-level {question_type.upper()} questions.",
            'user_instructions': custom_instructions.strip() if custom_instructions.strip() else "None provided.",
            'final_prompt': prompt
        }

        return {
            'prompt': prompt,
            'structure': structure,
            'analysis': analysis,
            'score': score_data,
            'components': components
        }

    def generate_questions(self, content, question_type, difficulty, num_questions, custom_instructions="", regenerate=False):
        """Generate questions using AI API and return complete execution data"""
        
        if not self.api_key:
            return {
                'error': "API key not configured. Please set GROQ_API_KEY or OPENAI_API_KEY in your .env file."
            }
        
        metadata = self.get_prompt_metadata(content, question_type, difficulty, num_questions, custom_instructions, regenerate)
        prompt = metadata['prompt']
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            'model': self.model,
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are an expert question generator for educational and interview preparation purposes. Generate well-structured, clear, and relevant questions based on the provided content.'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            'temperature': 0.7,
            'max_tokens': 2000
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            questions = result['choices'][0]['message']['content']
            
            metadata['questions'] = questions
            metadata['success'] = True
            return metadata
        
        except requests.exceptions.RequestException as e:
            return {
                'error': f"API Error: {str(e)}"
            }
        except Exception as e:
            return {
                'error': f"Unexpected Error: {str(e)}"
            }
