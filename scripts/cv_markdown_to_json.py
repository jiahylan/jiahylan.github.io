#!/usr/bin/env python3
"""
Script to convert markdown CV to JSON format
Author: Yuan Chen
"""

import os
import re
import json
import yaml
import argparse
from datetime import datetime, date
from pathlib import Path
import glob

# Custom JSON encoder to handle date objects
class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        return super().default(obj)

def parse_markdown_cv(md_file):
    """Read the front matter and sections of the Markdown CV."""
    with open(md_file, 'r', encoding='utf-8') as file:
        content = file.read()
    
    metadata = {}
    front_matter = re.match(
        r'\A---[ \t]*\n(.*?)^---[ \t]*(?:\n|$)', content, flags=re.DOTALL | re.MULTILINE
    )
    if front_matter:
        metadata = yaml.safe_load(front_matter.group(1)) or {}
        content = content[front_matter.end():]
    
    # Extract sections
    sections = {}
    current_section = None
    section_content = []
    
    for line in content.split('\n'):
        if re.match(r'^=+$', line):
            continue
        
        section_match = re.match(r'^([A-Za-z\s]+)$', line.strip())
        if section_match and len(line.strip()) > 0:
            if current_section:
                sections[current_section] = '\n'.join(section_content).strip()
                section_content = []
            current_section = section_match.group(1).strip()
        elif current_section:
            section_content.append(line)
    
    # Add the last section
    if current_section and section_content:
        sections[current_section] = '\n'.join(section_content).strip()
    
    return metadata, sections

def parse_education(education_text):
    """Parse education section from markdown."""
    education_entries = []
    
    # Extract education entries
    entries = re.findall(r'\* (.*?)(?=\n\*|\Z)', education_text, re.DOTALL)
    
    for entry in entries:
        # Parse degree, institution, and year
        match = re.match(r'([^,]+), ([^,]+), (\d{4})(.*)', entry.strip())
        if match:
            degree, institution, year, additional = match.groups()
            
            # Extract GPA if available
            gpa_match = re.search(r'GPA: ([\d\.]+)', additional)
            gpa = gpa_match.group(1) if gpa_match else None
            
            education_entries.append({
                "institution": institution.strip(),
                "area": degree.strip(),
                "studyType": "",
                "startDate": "",
                "endDate": year.strip(),
                "gpa": gpa,
                "courses": []
            })
    
    return education_entries

def parse_publications(pub_dir):
    """Parse publications from the _publications directory."""
    publications = []
    
    if not os.path.exists(pub_dir):
        return publications
    
    for pub_file in sorted(glob.glob(os.path.join(pub_dir, "*.md"))):
        with open(pub_file, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Extract front matter
        front_matter_match = re.match(r'^---\s*(.*?)\s*---', content, re.DOTALL)
        if front_matter_match:
            front_matter = yaml.safe_load(front_matter_match.group(1))
            
            # Extract publication details
            pub_entry = {
                "name": front_matter.get('title', ''),
                "publisher": front_matter.get('venue', ''),
                "releaseDate": front_matter.get('date', ''),
                "authors": front_matter.get('authors', []),
                "highlight_author": front_matter.get('highlight_author', ''),
                "website": front_matter.get('paperurl', ''),
                "summary": front_matter.get('excerpt', '')
            }
            
            publications.append(pub_entry)
    
    return publications

def create_cv_json(md_file, repo_root, output_file):
    """Write education and publications to the JSON CV."""
    metadata, sections = parse_markdown_cv(md_file)
    education = metadata.get("education")
    if education is None:
        education = parse_education(sections.get("Education", ""))

    cv_json = {
        "education": education,
        "publications": parse_publications(os.path.join(repo_root, "_publications")),
    }

    with open(output_file, 'w', encoding='utf-8') as file:
        json.dump(cv_json, file, indent=2, ensure_ascii=False, cls=DateTimeEncoder)
    
    print(f"Successfully converted {md_file} to {output_file}")

def main():
    """Main function to parse arguments and run the conversion."""
    parser = argparse.ArgumentParser(description='Convert markdown CV to JSON format')
    parser.add_argument('--input', '-i', required=True, help='Input markdown CV file')
    parser.add_argument('--output', '-o', required=True, help='Output JSON file')
    parser.add_argument('--config', '-c', help='Legacy option accepted for compatibility')
    
    args = parser.parse_args()
    
    # Get repository root (parent directory of the input file's directory)
    repo_root = str(Path(args.input).parent.parent)
    
    create_cv_json(args.input, repo_root, args.output)

if __name__ == '__main__':
    main()
