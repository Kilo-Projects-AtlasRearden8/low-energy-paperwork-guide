#!/usr/bin/env python3
"""
Test suite for Low-Energy Paperwork Guide.
Validates HTML structure, checks for required sections, and verifies accessibility basics.
Run with: python3 tests/test_html.py
"""

import sys
import os
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

try:
    from html.parser import HTMLParser
except ImportError:
    print("FAIL: html.parser not available")
    sys.exit(1)


class HTMLValidator(HTMLParser):
    """Validates HTML structure and checks for required elements."""
    
    # HTML5 void elements (no closing tag)
    VOID_ELEMENTS = {
        'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
        'link', 'meta', 'param', 'source', 'track', 'wbr'
    }
    
    def __init__(self):
        super().__init__()
        self.tags = []
        self.errors = []
        self.warnings = []
        self.tag_stack = []
        self.current_attrs = {}
        self.has_skip_link = False
        self.has_main = False
        self.has_nav = False
        self.has_header = False
        self.has_footer = False
        self.headings = []
        self.images = []
        self.links = []
        self.ids = set()
        self.id_counts = {}
    
    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        self.current_attrs = dict(attrs)
        
        # Only push to stack if not a void element
        if tag not in self.VOID_ELEMENTS:
            self.tag_stack.append(tag)
        
        # Track IDs for duplicate detection
        for attr_name, attr_value in attrs:
            if attr_name == 'id':
                if attr_value in self.ids:
                    self.id_counts[attr_value] = self.id_counts.get(attr_value, 0) + 1
                    self.errors.append(f"Duplicate ID: '{attr_value}'")
                else:
                    self.ids.add(attr_value)
            
            # Check for skip link
            if tag == 'a' and attr_name == 'href' and attr_value == '#main':
                self.has_skip_link = True
            
            # Track images for alt text
            if tag == 'img':
                alt = dict(attrs).get('alt', '')
                if not alt:
                    self.warnings.append(f"Image missing alt text: {attr_value if attr_name == 'src' else 'unknown'}")
                self.images.append({'src': dict(attrs).get('src', ''), 'alt': alt})
            
            # Track links
            if tag == 'a' and attr_name == 'href':
                self.links.append(dict(attrs).get('href', ''))
        
        # Track semantic elements
        if tag == 'main':
            self.has_main = True
        elif tag == 'nav':
            self.has_nav = True
        elif tag == 'header':
            self.has_header = True
        elif tag == 'footer':
            self.has_footer = True
        elif tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.headings.append(tag)
    
    def handle_endtag(self, tag):
        if self.tag_stack and self.tag_stack[-1] == tag:
            self.tag_stack.pop()
        else:
            self.errors.append(f"Tag mismatch: expected {self.tag_stack[-1] if self.tag_stack else 'none'}, got {tag}")
    
    def handle_data(self, data):
        pass


def test_html_file(html_path):
    """Run all validation tests on the HTML file."""
    print(f"Testing: {html_path}")
    
    with open(html_path, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    validator = HTMLValidator()
    validator.feed(html_content)
    
    results = {
        'passed': 0,
        'failed': 0,
        'warnings': 0,
        'details': []
    }
    
    def check(condition, message, is_warning=False):
        if condition:
            results['passed'] += 1
            results['details'].append(f"  ✓ {message}")
        else:
            if is_warning:
                results['warnings'] += 1
                results['details'].append(f"  ⚠ {message}")
            else:
                results['failed'] += 1
                results['details'].append(f"  ✗ {message}")
    
    # Structural checks
    check(validator.has_skip_link, "Skip link present (#main)")
    check(validator.has_main, "Main landmark present")
    check(validator.has_nav, "Nav landmark present")
    check(validator.has_header, "Header landmark present")
    check(validator.has_footer, "Footer landmark present")
    
    # Heading hierarchy
    h1_count = validator.headings.count('h1')
    check(h1_count == 1, f"Exactly one H1 (found {h1_count})")
    check(len(validator.headings) >= 10, f"Sufficient heading structure ({len(validator.headings)} headings)")
    
    # Check heading order (no skipping levels)
    heading_levels = [int(h[1]) for h in validator.headings if h[1].isdigit()]
    prev_level = 0
    for level in heading_levels:
        if prev_level > 0 and level > prev_level + 1:
            check(False, f"Heading level skip: h{prev_level} → h{level}")
        prev_level = level
    if all(level <= prev_level + 1 for prev_level, level in zip(heading_levels, heading_levels[1:])):
        check(True, "Heading hierarchy logical (no level skips)")
    
    # ID uniqueness
    dup_ids = [id_ for id_, count in validator.id_counts.items() if count > 0]
    check(len(dup_ids) == 0, f"No duplicate IDs (found: {dup_ids})")
    
    # Required sections (by ID)
    required_sections = ['philosophy', 'setup', 'sorting', 'daily', 'weekly', 'paper-types', 'labels', 'troubleshooting', 'longterm']
    for section in required_sections:
        check(section in validator.ids, f"Required section present: #{section}")
    
    # TOC links match sections
    toc_links = [link for link in validator.links if link.startswith('#')]
    for link in toc_links:
        section_id = link[1:]
        check(section_id in validator.ids, f"TOC link targets existing section: {link}")
    
    # Content checks
    check('Asdale Dynamics, LLC' in html_content, "Credit attribution present")
    check('MIT' in html_content, "License reference present")
    check('5 minute' in html_content.lower() or '5-min' in html_content.lower(), "Core concept (5-minute sessions) mentioned")
    check('zero shame' in html_content.lower() or 'no shame' in html_content.lower(), "Shame-free language present")
    
    # Accessibility: images have alt (if any)
    for img in validator.images:
        check(img['alt'] != '', f"Image has alt text: {img['src'][:50]}", is_warning=True)
    
    # Parser errors
    for error in validator.errors:
        check(False, f"HTML parser error: {error}")
    
    for warning in validator.warnings:
        results['warnings'] += 1
        results['details'].append(f"  ⚠ {warning}")
    
    return results


def main():
    html_path = PROJECT_ROOT / 'site' / 'index.html'
    
    if not html_path.exists():
        print(f"FAIL: HTML file not found at {html_path}")
        sys.exit(1)
    
    results = test_html_file(html_path)
    
    print("\n" + "=" * 60)
    print("TEST RESULTS")
    print("=" * 60)
    
    for detail in results['details']:
        print(detail)
    
    print("\n" + "-" * 60)
    print(f"Passed:  {results['passed']}")
    print(f"Failed:  {results['failed']}")
    print(f"Warnings: {results['warnings']}")
    print("-" * 60)
    
    if results['failed'] > 0:
        print("\n❌ TESTS FAILED")
        sys.exit(1)
    else:
        print("\n✅ ALL TESTS PASSED")
        if results['warnings'] > 0:
            print(f"   ({results['warnings']} warnings)")
        sys.exit(0)


if __name__ == '__main__':
    main()