#!/usr/bin/env python3
"""
Lesson content extraction utility for lesson-snapshot skill.

This script identifies and separates lesson content from user input
using heuristics and patterns common to lesson delivery chats.
"""

import re
import json
from typing import List, Dict, Tuple

class LessonContentExtractor:
    """Extract lesson content while filtering user input."""
    
    # Patterns that indicate user input
    USER_INDICATORS = [
        r'^(pergunta|dúvida|duvida|questão|questao)[\s:]*',  # Question patterns in Portuguese
        r'^(você pode|pode me|me explica|explica)',           # Request patterns
        r'^(obrigad|valeu|entendi|certo|ok)',                 # Acknowledgments
        r'^(qual é|qual eh|o que é|o que eh|por que|por que)', # Questions
        r'^(e se|e quanto a)',                                 # Follow-up questions
    ]
    
    # Patterns that indicate lesson/agent content
    AGENT_INDICATORS = [
        r'^#{1,6}\s',                                          # Markdown headings
        r'^```[\w-]*$',                                         # Code blocks
        r'^```mermaid',                                         # Mermaid diagrams
        r'^\|.*\|',                                             # Tables
        r'^\d+\.|^-|^\*',                                       # Lists
        r'^\*\*|^__',                                           # Bold/emphasis
        r'> ',                                                  # Blockquotes
        r'This is|In this lesson|We will|Let\'s explore',     # Typical lesson openers
    ]
    
    def __init__(self):
        """Initialize the extractor."""
        self.user_patterns = [re.compile(p, re.IGNORECASE) for p in self.USER_INDICATORS]
        self.agent_patterns = [re.compile(p, re.IGNORECASE) for p in self.AGENT_INDICATORS]
    
    def is_likely_user_input(self, text: str) -> bool:
        """
        Heuristic to detect if a message is user input.
        
        Returns True if message matches user input patterns.
        """
        first_line = text.split('\n')[0].strip()
        
        # User input tends to be shorter and question-like
        if len(text) < 20 and any(p.search(first_line) for p in self.user_patterns):
            return True
        
        # Check for question words at start
        question_words = ['pergunta', 'dúvida', 'duvida', 'qual', 'por que', 'como', 'quando', 'o que']
        if any(first_line.lower().startswith(q) for q in question_words):
            return True
        
        return False
    
    def is_likely_agent_output(self, text: str) -> bool:
        """
        Heuristic to detect if a message is agent/lesson content.
        
        Returns True if message contains educational content markers.
        """
        return any(p.search(text) for p in self.agent_patterns)
    
    def extract_lesson_content(self, messages: List[Dict]) -> Tuple[str, Dict]:
        """
        Filter chat messages to extract only lesson content.
        
        Args:
            messages: List of message dicts with 'role' and 'content' keys
        
        Returns:
            Tuple of (extracted_content_str, metadata_dict)
        """
        lesson_parts = []
        metadata = {
            'total_messages': len(messages),
            'agent_messages': 0,
            'user_messages': 0,
            'filtered_messages': 0,
        }
        
        for msg in messages:
            role = msg.get('role', '').lower()
            content = msg.get('content', '').strip()
            
            if not content:
                continue
            
            # Agent/assistant messages are kept
            if role in ['assistant', 'agent', 'system']:
                lesson_parts.append(content)
                metadata['agent_messages'] += 1
            
            # User messages: apply heuristics
            elif role == 'user':
                # Short acknowledgments are filtered
                if len(content) < 20 and self.is_likely_user_input(content):
                    metadata['user_messages'] += 1
                    metadata['filtered_messages'] += 1
                    continue
                
                # Longer user messages: check if they contain substantive input
                # vs. just questions about the lesson
                if self.is_likely_user_input(content) and not self.is_likely_agent_output(content):
                    metadata['user_messages'] += 1
                    metadata['filtered_messages'] += 1
                    continue
                
                # If user message contains code/diagrams/formatted content,
                # it might be collaborative; include if it looks like lesson content
                if self.is_likely_agent_output(content):
                    lesson_parts.append(content)
                    metadata['user_messages'] += 1
                else:
                    metadata['user_messages'] += 1
                    metadata['filtered_messages'] += 1
        
        extracted = '\n\n'.join(lesson_parts)
        return extracted, metadata


def validate_extraction_quality(content: str) -> Dict:
    """
    Quick quality check on extracted content.
    
    Returns dict with element counts.
    """
    return {
        'total_words': len(content.split()),
        'headings': len(re.findall(r'^#+\s', content, re.MULTILINE)),
        'code_blocks': len(re.findall(r'^```', content, re.MULTILINE)),
        'diagrams': len(re.findall(r'^```mermaid', content, re.MULTILINE)),
        'tables': len(re.findall(r'^\|', content, re.MULTILINE)),
        'lists': len(re.findall(r'^(\d+\.|[-*])\s', content, re.MULTILINE)),
    }


if __name__ == '__main__':
    # Example usage
    test_messages = [
        {'role': 'assistant', 'content': '# Introduction to DDD\n\n## What is Domain-Driven Design?'},
        {'role': 'user', 'content': 'Got it'},
        {'role': 'assistant', 'content': 'DDD is a software approach...'},
        {'role': 'user', 'content': 'pergunta: qual é a diferença entre bounded context e aggregate?'},
    ]
    
    extractor = LessonContentExtractor()
    content, meta = extractor.extract_lesson_content(test_messages)
    quality = validate_extraction_quality(content)
    
    print("Extraction Metadata:", json.dumps(meta, indent=2))
    print("Quality Metrics:", json.dumps(quality, indent=2))
    print("\nExtracted Content Preview:", content[:500])
