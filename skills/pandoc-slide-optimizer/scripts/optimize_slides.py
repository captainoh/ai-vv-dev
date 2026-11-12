import argparse
import sys
import re
import os

def extract_title(lines, default_name="optimized_slides"):
    in_yaml = False
    for line in lines:
        stripped = line.strip()
        if stripped == '---':
            in_yaml = not in_yaml
            continue
        if in_yaml and (stripped.startswith('title:') or stripped.startswith('"title":')):
            parts = stripped.split(':', 1)
            if len(parts) > 1:
                title_val = parts[1].strip().strip('"').strip("'")
                if title_val:
                    return title_val
    for line in lines:
        if line.startswith('# '):
            title_val = line[2:].strip()
            if title_val:
                return title_val
    return default_name

def sanitize_filename(title):
    cleaned = re.sub(r'[\s]+', '_', title)
    cleaned = re.sub(r'[\\/*?:"<>|]', '', cleaned)
    return cleaned

def generate_pptx(md_path, reference_doc=None, slide_level=2):
    base, _ = os.path.splitext(md_path)
    pptx_path = base + ".pptx"
    
    if not reference_doc:
        input_dir = os.path.dirname(os.path.abspath(md_path))
        potential_tpl = os.path.join(input_dir, 'template_pandoc.pptx')
        if os.path.exists(potential_tpl):
            reference_doc = potential_tpl
            
    import subprocess
    cmd = ['pandoc', '-s', '-t', 'pptx', f'--slide-level={slide_level}']
    if reference_doc:
        cmd.append(f"--reference-doc={reference_doc}")
    cmd.extend(['-o', pptx_path, md_path])
    
    print(f"Generating PPTX file: {pptx_path} ...")
    try:
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        print(f"Success! PPTX file saved to: {pptx_path}")
        
        # python-pptx를 사용해 단락 레벨 하향 및 헤더/빈줄의 고정 여백(space_before/space_after)을 0pt로 설정
        try:
            from pptx import Presentation
            from pptx.util import Pt
            from pptx.oxml.xmlchemy import OxmlElement
            
            p = Presentation(pptx_path)
            fixed_headers = 0
            fixed_blanks = 0
            moved_levels = 0
            
            for slide in p.slides:
                for sh in slide.shapes:
                    if not sh.has_text_frame:
                        continue
                    # 슬라이드 대제목(idx==0)은 제외
                    if sh.is_placeholder and sh.placeholder_format.idx == 0:
                        continue
                        
                    # 1. 이 텍스트 프레임 내의 리스트 단락(글머리가 활성화된 단락)들의 최소 레벨을 조사
                    list_items = []
                    for para in sh.text_frame.paragraphs:
                        text = para.text.strip()
                        if not text or text == '\xa0':
                            continue
                        pPr = para._p.get_or_add_pPr()
                        has_buNone = any(child.tag.endswith('buNone') for child in pPr)
                        if not has_buNone:
                            list_items.append(para)
                            
                    min_list_level = min(para.level for para in list_items) if list_items else 0
                    
                    # 2. 각 단락 처리
                    for para in sh.text_frame.paragraphs:
                        text = para.text.strip()
                        
                        # 빈 줄 처리
                        if not text or text == '\xa0':
                            para.text = ' '
                            para.space_before = Pt(0)
                            para.space_after = Pt(0)
                            pPr = para._p.get_or_add_pPr()
                            for child in list(pPr):
                                if any(x in child.tag for x in ['buSzPct', 'buChar', 'buFont', 'buNone', 'buAutoNum', 'buBlip']):
                                    pPr.remove(child)
                            pPr.append(OxmlElement('a:buNone'))
                            fixed_blanks += 1
                        else:
                            # 헤더 여백 조정
                            if re.match(r'^\d+\.\s', text) or '🛠️' in text:
                                para.space_before = Pt(0)
                                para.space_after = Pt(0)
                                fixed_headers += 1
                                
                            # 리스트 단락의 레벨 시프트 (최상위 리스트가 level 1로 시작할 때만 level 0으로 낮춤)
                            if min_list_level > 0:
                                pPr = para._p.get_or_add_pPr()
                                has_buNone = any(child.tag.endswith('buNone') for child in pPr)
                                if not has_buNone and para.level > 0:
                                    para.level = max(0, para.level - min_list_level)
                                    moved_levels += 1
                                    
            p.save(pptx_path)
            print(f"[post-process] Fixed {fixed_headers} headers, {fixed_blanks} blank lines. Shifted levels of {moved_levels} list items.")
        except ImportError:
            print("Notice: 'python-pptx' is not installed. Skipping spacing adjustment post-processing.")
        except Exception as ex:
            print(f"Warning during spacing adjustment: {ex}")
            
    except subprocess.CalledProcessError as e:
        print(f"Error compiling PPTX via pandoc: {e.stderr}", file=sys.stderr)
    except Exception as e:
        print(f"Failed to generate PPTX: {e}", file=sys.stderr)

def insert_header_spacing(lines, slide_level):
    spaced_lines = []
    in_yaml = False
    yaml_boundary_count = 0
    has_yaml = len(lines) > 0 and lines[0].strip() == '---'
    
    # slide_level + 1 레벨의 헤더(예: slide_level이 2이면 ### ) 앞에 빈 줄 삽입
    target_prefix = (slide_level + 1) * "#" + " "
    
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped == '---':
            if has_yaml and yaml_boundary_count < 2:
                yaml_boundary_count += 1
                in_yaml = (yaml_boundary_count == 1)
        
        is_header = not in_yaml and line.startswith(target_prefix)
        
        if is_header and idx > 0:
            # 헤더 위에 이미 &nbsp;가 삽입되어 있는지 체크
            has_nbsp_above = False
            non_empty_above = None
            for sl in reversed(spaced_lines):
                if sl.strip() != "":
                    non_empty_above = sl.strip()
                    break
            if non_empty_above == '&nbsp;':
                has_nbsp_above = True
                
            if not has_nbsp_above:
                if spaced_lines and spaced_lines[-1].strip() != "":
                    spaced_lines.append("\n")
                spaced_lines.append("&nbsp;\n")
                spaced_lines.append("\n")
        spaced_lines.append(line)
    return spaced_lines

def remove_slide_breaks(lines):
    cleaned_lines = []
    yaml_boundary_count = 0
    has_yaml = len(lines) > 0 and lines[0].strip() == '---'
    
    for line in lines:
        if line.strip() == '---':
            if has_yaml and yaml_boundary_count < 2:
                cleaned_lines.append(line)
                yaml_boundary_count += 1
                continue
            else:
                continue
        cleaned_lines.append(line)
    return cleaned_lines

def parse_markdown(lines, slide_level):
    blocks = []
    current_section = None
    current_slide = None
    
    # slide_level 미만의 헤더는 Section으로, slide_level과 같은 헤더는 Slide로 처리
    section_prefix = (slide_level - 1) * "#" + " " if slide_level > 1 else None
    slide_prefix = slide_level * "#" + " "
    
    for line in lines:
        is_section = section_prefix and line.startswith(section_prefix)
        is_slide = line.startswith(slide_prefix)
        
        if is_section:
            if current_section:
                if current_slide:
                    current_section['content'].append(current_slide)
                    current_slide = None
                blocks.append(current_section)
            elif current_slide:
                blocks.append(current_slide)
                current_slide = None
            current_section = {'type': 'section', 'title': line, 'content': []}
        elif is_slide:
            if current_section:
                if current_slide:
                    current_section['content'].append(current_slide)
                current_slide = {'type': 'slide', 'title': line, 'lines': [line]}
            else:
                if current_slide:
                    blocks.append(current_slide)
                current_slide = {'type': 'slide', 'title': line, 'lines': [line]}
        else:
            if current_slide:
                current_slide['lines'].append(line)
            elif current_section:
                current_section['content'].append({'type': 'text', 'lines': [line]})
            else:
                if blocks and blocks[-1]['type'] == 'text':
                    blocks[-1]['lines'].append(line)
                else:
                    blocks.append({'type': 'text', 'lines': [line]})
                    
    if current_section:
        if current_slide:
            current_section['content'].append(current_slide)
        blocks.append(current_section)
    elif current_slide:
        blocks.append(current_slide)
        
    return blocks

def get_slide_lines_count(group):
    if len(group) == 1:
        return len(group[0]['lines'])
    total = 2  # 통합 헤더 + 빈 줄 하나
    for i, sec in enumerate(group):
        total += 1  # 강등된 헤더
        total += len(sec['lines']) - 1 # 본문 라인들
        if i < len(group) - 1:
            total += 1  # 섹션 간 빈 줄
    return total

def optimize_grouping(slide_list, min_lines, max_lines):
    n = len(slide_list)
    if n == 0:
        return []
    
    dp = [float('inf')] * (n + 1)
    dp[0] = 0
    parent = [-1] * (n + 1)
    
    for i in range(1, n + 1):
        for j in range(i):
            group = slide_list[j:i]
            lines_count = get_slide_lines_count(group)
            
            if len(group) == 1:
                if lines_count > max_lines:
                    cost = 0
                elif lines_count < min_lines:
                    cost = (min_lines - lines_count) ** 2
                else:
                    cost = 0
            else:
                if lines_count < min_lines:
                    cost = (min_lines - lines_count) ** 2
                elif lines_count > max_lines:
                    cost = (lines_count - max_lines) ** 2 * 1000
                else:
                    cost = 0
            
            if dp[j] + cost < dp[i]:
                dp[i] = dp[j] + cost
                parent[i] = j
                
    # Backtrack
    groups = []
    curr = n
    while curr > 0:
        prev = parent[curr]
        groups.append(slide_list[prev:curr])
        curr = prev
    groups.reverse()
    return groups

def format_grouped_slide(group, slide_level):
    if len(group) == 1:
        return group[0]['lines']
        
    # 통합 헤더 제목 생성
    titles = []
    slide_prefix = slide_level * "#" + " "
    demoted_prefix = (slide_level + 1) * "#" + " "
    
    for sec in group:
        t = sec['title'].strip()
        t = re.sub(r'^' + re.escape(slide_prefix) + r'*(?:\d+\.\s*)?', '', t)
        titles.append(t)
    
    unified_title = " & ".join(titles)
    
    formatted_lines = []
    formatted_lines.append(f"{slide_prefix}{unified_title}\n")
    formatted_lines.append("\n")
    
    for i, sec in enumerate(group):
        orig_header = sec['title']
        demoted = orig_header.replace(slide_prefix, demoted_prefix, 1)
        
        sec_content_lines = sec['lines'][1:]
        while sec_content_lines and sec_content_lines[-1].strip() == "":
            sec_content_lines.pop()
            
        formatted_lines.append(demoted)
        for line in sec_content_lines:
            formatted_lines.append(line)
            
        if i < len(group) - 1:
            if formatted_lines and not formatted_lines[-1].endswith("\n"):
                formatted_lines[-1] += "\n"
            formatted_lines.append("\n")
                
    return formatted_lines

def process_block(block, min_lines, max_lines, slide_level):
    if block['type'] == 'text':
        return block['lines']
    elif block['type'] == 'section':
        result_lines = [block['title']]
        
        current_slide_run = []
        for item in block['content']:
            if item['type'] == 'text':
                if current_slide_run:
                    grouped = optimize_grouping(current_slide_run, min_lines, max_lines)
                    for g in grouped:
                        result_lines.extend(format_grouped_slide(g, slide_level))
                    current_slide_run = []
                result_lines.extend(item['lines'])
            elif item['type'] == 'slide':
                current_slide_run.append(item)
                
        if current_slide_run:
            grouped = optimize_grouping(current_slide_run, min_lines, max_lines)
            for g in grouped:
                result_lines.extend(format_grouped_slide(g, slide_level))
                
        return result_lines
    elif block['type'] == 'slide':
        return block['lines']

def fix_markdown_tables(lines):
    fixed_lines = []
    in_table = False
    table_buffer = []
    
    for line in lines:
        stripped = line.strip()
        is_table_line = stripped.startswith('|') and stripped.count('|') >= 2
        
        if is_table_line:
            in_table = True
            table_buffer.append(stripped + "\n")
        else:
            if in_table:
                if fixed_lines:
                    if fixed_lines[-1].strip() != "":
                        fixed_lines.append("\n")
                fixed_lines.extend(table_buffer)
                if stripped != "":
                    fixed_lines.append("\n")
                table_buffer = []
                in_table = False
            fixed_lines.append(line)
            
    if in_table:
        if fixed_lines and fixed_lines[-1].strip() != "":
            fixed_lines.append("\n")
        fixed_lines.extend(table_buffer)
        
    return fixed_lines

def main():
    parser = argparse.ArgumentParser(description="Optimize Pandoc Markdown slide layouts.")
    parser.add_argument("--input", required=True, help="Input markdown file path")
    parser.add_argument("--output", required=False, help="Output markdown file path")
    parser.add_argument("--min-lines", type=int, required=True, help="Minimum lines per slide")
    parser.add_argument("--max-lines", type=int, required=True, help="Maximum lines per slide")
    parser.add_argument("--reference-doc", help="Reference PPTX file path")
    parser.add_argument("--slide-level", type=int, default=2, help="Pandoc slide level (default: 2)")
    
    args = parser.parse_args()
    
    try:
        with open(args.input, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error reading input file: {e}", file=sys.stderr)
        sys.exit(1)
        
    if not args.output:
        title = extract_title(lines, os.path.splitext(os.path.basename(args.input))[0])
        safe_title = sanitize_filename(title)
        input_dir = os.path.dirname(os.path.abspath(args.input))
        args.output = os.path.join(input_dir, f"{safe_title}.md")
        print(f"No output path specified. Suggesting and generating markdown file: {args.output}")
        
    lines = remove_slide_breaks(lines)
    lines = fix_markdown_tables(lines)
    blocks = parse_markdown(lines, args.slide_level)
    
    output_lines = []
    
    current_slide_run = []
    for block in blocks:
        if block['type'] == 'slide':
            current_slide_run.append(block)
        else:
            if current_slide_run:
                grouped = optimize_grouping(current_slide_run, args.min_lines, args.max_lines)
                for g in grouped:
                    output_lines.extend(format_grouped_slide(g, args.slide_level))
                current_slide_run = []
            
            output_lines.extend(process_block(block, args.min_lines, args.max_lines, args.slide_level))
            
    if current_slide_run:
        grouped = optimize_grouping(current_slide_run, args.min_lines, args.max_lines)
        for g in grouped:
            output_lines.extend(format_grouped_slide(g, args.slide_level))
            
    try:
        output_lines = insert_header_spacing(output_lines, args.slide_level)
        with open(args.output, "w", encoding="utf-8", newline="") as f:   # 줄끝을 바꾸지 않는다(SR-18)
            f.writelines(output_lines)
        print(f"Success! Optimized slides saved to: {args.output}")
        generate_pptx(args.output, args.reference_doc, args.slide_level)
    except Exception as e:
        print(f"Error writing output file: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
