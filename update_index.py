import re

with open('index.html', 'r') as f:
    content = f.read()

# 1. Swap graphic and text in Section 2, and update text
# Find the neural-ad-system block
graphic_match = re.search(r'(<div class="neural-ad-system">.*?</div>\n                </div>)', content, re.DOTALL)
graphic_block = graphic_match.group(1)

text_block = """<div>
                    <h2 class="headline-lg mb-md" style="color: var(--color-bg-base);">
                        Growth Breaks Where Systems Disconnect.
                    </h2>
                    <div class="body-large" style="color: #4a4a4a;">
                        <p class="mb-sm">Surface-level marketing treats symptoms while operational friction slows growth underneath. The longer messaging, execution, and systems stay disconnected, the harder momentum is to regain.</p>
                        <p>Fix the flow before growth stalls completely.</p>
                    </div>
                </div>"""

# Find the whole grid-halves block inside section 2
grid_halves_pattern = r'<div class="grid-halves">.*?<h2 class="headline-lg mb-md">.*?</div>\n                </div>\n            </div>'
grid_halves_match = re.search(grid_halves_pattern, content, re.DOTALL)

new_grid_halves = f"""<div class="grid-halves" style="margin-bottom: 80px;">
                {text_block}
                <div>
                    {graphic_block}
            </div>"""
content = content.replace(grid_halves_match.group(0), new_grid_halves)

# 2. Merge Section 2 and 3
# Find end of section 2 and start of section 3
merge_pattern = r'        </div>\n    </section>\n\n    <!-- \[SECTION 3\] WHAT K2 WAVES DOES -->\n    <section class="reveal" id="what-we-do">\n        <div class="container">\n            <h2 class="headline-lg mb-sm">Strategy\. Systems\. Execution\.</h2>\n            <p class="body-large mb-lg">\n                Create stronger momentum by connecting messaging, systems, execution, and customer experience into one operational flow\.\n            </p>'
merge_replacement = r"""            <h2 class="headline-lg mb-sm" style="color: var(--color-bg-base);">Build Flow Across the Full Growth System.</h2>"""
content = re.sub(merge_pattern, merge_replacement, content, flags=re.DOTALL)

# 3. Change the 6 boxes background to white, keep hover, dark blue text
# We do this by adding class "light-card" to them, and changing stroke="var(--color-bg-base)"
# Find the 6 cards in grid-3x2
grid_3x2_pattern = r'<div class="grid-3x2" style="margin-top: 48px;">(.*?)</div>\n        </div>\n    </section>'
grid_3x2_match = re.search(grid_3x2_pattern, content, re.DOTALL)
grid_3x2_content = grid_3x2_match.group(1)

# Replace class="card" with class="card light-card"
grid_3x2_content = grid_3x2_content.replace('class="card"', 'class="card light-card"')
# Replace stroke="var(--color-accent)" with stroke="var(--color-bg-base)"
grid_3x2_content = grid_3x2_content.replace('stroke="var(--color-accent)"', 'stroke="var(--color-bg-base)"')

new_grid_3x2 = f'<div class="grid-3x2" style="margin-top: 48px;">{grid_3x2_content}</div>\n        </div>\n    </section>'
content = content.replace(grid_3x2_match.group(0), new_grid_3x2)

# 4. Alternate backgrounds
# Section 4 Process: remove bg-surface
content = content.replace('<section class="bg-surface reveal" id="process">', '<section class="reveal" id="process">')
# Change process copy
process_copy_pattern = r'Restore flow and build momentum naturally\. Streamline your systems, funnels, and execution—so you flow faster, operate smoothly, and expand further\.'
process_copy_replacement = r'Work together to identify what’s slowing growth down, then streamline systems, funnels, and execution to create cleaner flow and stronger momentum.'
content = content.replace(process_copy_pattern, process_copy_replacement)

# Section 5 Case Study: add bg-surface
content = content.replace('<section class="reveal" id="case-study">', '<section class="bg-surface reveal" id="case-study">')
# Remove (1776ing)
content = content.replace('<h2 class="headline-lg">Private Markets SaaS Platform (1776ing)</h2>', '<h2 class="headline-lg">Private Markets SaaS Platform</h2>')

# Section 6 Why This Works: remove bg-surface
content = content.replace('<section class="bg-surface reveal" id="why-it-works">', '<section class="reveal" id="why-it-works">')

# Section 7 Category Lock: remove entire section
cat_lock_pattern = r'    <!-- \[SECTION 7\] CATEGORY LOCK -->\n    <section class="bg-black reveal category-lock" id="category">\n.*?</section>\n\n'
content = re.sub(cat_lock_pattern, '', content, flags=re.DOTALL)

# Section 8 Final CTA: add bg-surface, change headline style
content = content.replace('<section class="reveal" id="contact" style="padding: 120px 0;">', '<section class="bg-surface reveal" id="contact" style="padding: 120px 0;">')
content = content.replace('<h2 class="headline-lg mb-sm">Better Systems Create Better Growth.</h2>', '<h2 class="headline-xl mb-sm">Better Systems Create Better Growth.</h2>')
cta_copy_old = 'When messaging, execution, and operations are aligned, growth stops feeling fragmented—and starts feeling predictable.'
cta_copy_new = 'When messaging, execution, and operations are aligned, growth stops feeling fragmented—and starts feeling operational—not theoretical.'
content = content.replace(cta_copy_old, cta_copy_new)

# Footer: change Marketing Tides to The Shift, link to #shift
content = content.replace('<li><a href="#shift">Marketing Tides</a></li>', '<li><a href="#shift">The Shift</a></li>')

with open('index.html', 'w') as f:
    f.write(content)

