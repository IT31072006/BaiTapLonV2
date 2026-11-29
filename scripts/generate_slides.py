#!/usr/bin/env python3
import os
import io
import re
import pptx
from pptx.util import Pt
from PIL import Image

TEMPLATE_PATH = '/home/quan/.gemini/antigravity/brain/eb4ac895-87c7-4dd3-b0f1-a142ebeea400/.user_uploaded/media_1795066958979_1c3cd5d9.pptx'
OUTPUT_PATH = 'Bao_Cao_Thuyet_Trinh_LTHT_BaiTapLonV2.pptx'
ARTIFACT_OUTPUT = '/home/quan/.gemini/antigravity/brain/eb4ac895-87c7-4dd3-b0f1-a142ebeea400/Bao_Cao_Thuyet_Trinh_LTHT_BaiTapLonV2.pptx'

def set_text_preserve_style(p, new_text, font_override=None, size_override=None):
    if not p.runs:
        p.text = new_text
        return
    font_name = p.runs[0].font.name
    font_size = p.runs[0].font.size
    font_bold = p.runs[0].font.bold
    font_italic = p.runs[0].font.italic
    try:
        font_color = p.runs[0].font.color.rgb
    except Exception:
        font_color = None
    
    # Fix python-pptx font lookup bug: Arial Bold is not a valid font family
    if font_name and "Bold" in font_name:
        font_name = font_name.replace("Bold", "").strip()
        font_bold = True
    
    # Consolas and other non-unicode fonts lack Vietnamese glyphs (Đ, đ, ệ, ồ) -> fallback to Arial
    if font_override:
        font_name = font_override
    elif not font_name or 'Consolas' in font_name or font_name in ['Arial', 'Arial Bold']:
        font_name = 'Arial'
    
    if size_override:
        font_size = Pt(size_override)
    
    p.runs[0].text = new_text
    p.runs[0].font.name = font_name
    p.runs[0].font.size = font_size
    p.runs[0].font.bold = font_bold
    p.runs[0].font.italic = font_italic
    if font_color:
        p.runs[0].font.color.rgb = font_color
    
    for run in p.runs[1:]:
        run.text = ''

def update_subshape_text(shape, new_text, font_override=None, size_override=None):
    if shape.has_text_frame:
        for i, p in enumerate(shape.text_frame.paragraphs):
            if i == 0:
                set_text_preserve_style(p, new_text, font_override, size_override)
            else:
                p.text = ''

def replace_shape_image(slide, shape, image_path):
    if not os.path.exists(image_path):
        print(f"Warning: Image file not found: {image_path}")
        return
    xml = shape._element.xml
    m = re.search(r'embed=\"([^\"]+)\"', xml)
    if not m:
        print(f"No embed blip found in shape {shape.name}")
        return
    rId = m.group(1)
    part = slide.part.related_part(rId)
    
    buf = io.BytesIO()
    with Image.open(image_path) as im:
        im.convert('RGB').save(buf, format='PNG')
    part._blob = buf.getvalue()
    print(f"Replaced image in {shape.name} with {image_path}")

def main():
    print(f"Loading template: {TEMPLATE_PATH}")
    prs = pptx.Presentation(TEMPLATE_PATH)
    
    # -------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE (PRESENTER 1)
    # -------------------------------------------------------------
    s1 = prs.slides[0]
    update_subshape_text(s1.shapes[1].shapes[1], "LINUX SYSTEM PROGRAMMING FINAL PROJECT")
    update_subshape_text(s1.shapes[2].shapes[1], "MULTI-THREADED FILE DOWNLOADER", size_override=34)
    update_subshape_text(s1.shapes[3].shapes[1], "HTTP Range Requests, Bounded Buffer & POSIX Synchronization", size_override=21)
    update_subshape_text(s1.shapes[4].shapes[1], "GTK3 Memory Visualizer, SHA-256 Audit & Concurrency Benchmark Arena")
    update_subshape_text(s1.shapes[5].shapes[1], "Faculty of Information Technology // Group Presentation - 11/2026")
    
    # -------------------------------------------------------------
    # SLIDE 2: PRESENTATION AGENDA (PRESENTER 1)
    # -------------------------------------------------------------
    s2 = prs.slides[1]
    update_subshape_text(s2.shapes[1].shapes[1], "PRESENTATION AGENDA")
    # 01
    update_subshape_text(s2.shapes[3].shapes[1], "CONTEXT & OBJECTIVES")
    update_subshape_text(s2.shapes[4].shapes[1], "HTTP Range segmented downloading & resolving I/O bottlenecks on Linux.")
    # 02
    update_subshape_text(s2.shapes[6].shapes[1], "OS SYNCHRONIZATION")
    update_subshape_text(s2.shapes[7].shapes[1], "POSIX Threads, Semaphores, Mutex & the Bounded Buffer problem.")
    # 03
    update_subshape_text(s2.shapes[9].shapes[1], "ARCHITECTURE & CHUNKS")
    update_subshape_text(s2.shapes[10].shapes[1], "Multi-threaded Producer-Consumer model, 64KB chunk headers & pwrite64().")
    # 04
    update_subshape_text(s2.shapes[12].shapes[1], "GTK3 WORKSTATION UI")
    update_subshape_text(s2.shapes[13].shapes[1], "Modern Jira SaaS interface, real-time dual-channel chart & RAM tooltips.")
    # 05
    update_subshape_text(s2.shapes[15].shapes[1], "EXPERIMENTS & BENCHMARK")
    update_subshape_text(s2.shapes[16].shapes[1], "Head-to-head Benchmark Arena: Synchronized Mode vs. Race Condition.")
    # 06
    update_subshape_text(s2.shapes[18].shapes[1], "CONCLUSION & ROADMAP")
    update_subshape_text(s2.shapes[19].shapes[1], "SHA-256 integrity results, key takeaways & future improvements.")
    
    # -------------------------------------------------------------
    # SLIDE 3: CONTEXT & HTTP RANGE (PRESENTER 1)
    # -------------------------------------------------------------
    s3 = prs.slides[2]
    update_subshape_text(s3.shapes[1].shapes[1], "Project Context and Motivation")
    update_subshape_text(s3.shapes[2].shapes[1], "Maximizing network bandwidth and multi-core concurrency on Linux.")
    # Card 1
    update_subshape_text(s3.shapes[5].shapes[1], "Traditional Single-Thread Download")
    update_subshape_text(s3.shapes[6].shapes[1], "Suffers from network bottlenecks, underutilized multi-core CPUs, and fragile transfers.")
    # Card 2
    update_subshape_text(s3.shapes[9].shapes[1], "HTTP Range Request Solution")
    update_subshape_text(s3.shapes[10].shapes[1], "Splits files into independent byte ranges fetched across parallel connections.")
    # Card 3
    update_subshape_text(s3.shapes[13].shapes[1], "Bounded Buffer Sync Challenge")
    update_subshape_text(s3.shapes[14].shapes[1], "Concurrent writes require Semaphores and Mutexes to prevent data corruption.")
    # Caption & Image
    update_subshape_text(s3.shapes[17].shapes[1], "Figure 1.1. HTTP Range byte-range segmentation and parallel downloading")
    replace_shape_image(s3, s3.shapes[16], 'assets/presentation_images/fig_http_range.png')

    # -------------------------------------------------------------
    # SLIDE 4: OS SYNCHRONIZATION FOUNDATIONS (PRESENTER 1)
    # -------------------------------------------------------------
    s4 = prs.slides[3]
    update_subshape_text(s4.shapes[1].shapes[1], "OS Synchronization Foundations")
    update_subshape_text(s4.shapes[2].shapes[1], "Linux kernel manages POSIX threads and coordinates shared resources with Semaphores and Mutexes.")
    # Box 1
    update_subshape_text(s4.shapes[5].shapes[1], "pthread_create & Join")
    update_subshape_text(s4.shapes[6].shapes[1], "Creates and manages the lifecycle of network Producers and disk-writing Consumers.")
    # Box 2
    update_subshape_text(s4.shapes[9].shapes[1], "sem_empty & sem_full")
    update_subshape_text(s4.shapes[10].shapes[1], "Counting Semaphores coordinate the 32-slot Bounded Buffer, blocking Producers when full.")
    # Box 3
    update_subshape_text(s4.shapes[13].shapes[1], "pthread_mutex_t")
    update_subshape_text(s4.shapes[14].shapes[1], "Mutual exclusion lock protecting circular array head and tail pointers in the Critical Section.")
    # Box 4
    update_subshape_text(s4.shapes[17].shapes[1], "Direct I/O via pwrite64()")
    update_subshape_text(s4.shapes[18].shapes[1], "Writes each 64KB block directly at its absolute file offset without sequential concatenation.")

    # -------------------------------------------------------------
    # SLIDE 5: PRODUCER-CONSUMER ARCHITECTURE (PRESENTER 2)
    # -------------------------------------------------------------
    s5 = prs.slides[4]
    update_subshape_text(s5.shapes[1].shapes[1], "System Architecture & Modular Design")
    update_subshape_text(s5.shapes[2].shapes[1], "Synchronized Producer-Consumer pipeline bridging network I/O and local disk storage.")
    # Card 1
    update_subshape_text(s5.shapes[5].shapes[1], "Network Producers (Download Threads)")
    update_subshape_text(s5.shapes[6].shapes[1], "Concurrently fetch HTTP byte ranges via libcurl and push chunks into the RAM Bounded Buffer.")
    # Card 2
    update_subshape_text(s5.shapes[9].shapes[1], "Circular Bounded Buffer (2.0 MB RAM)")
    update_subshape_text(s5.shapes[10].shapes[1], "A 32-slot ring buffer (64KB/slot) acting as a Semaphore-guarded staging queue.")
    # Card 3
    update_subshape_text(s5.shapes[13].shapes[1], "Storage Consumers (Disk Writers)")
    update_subshape_text(s5.shapes[14].shapes[1], "Pop chunks from RAM and write directly to disk via pwrite64() preserving exact byte order.")
    # Caption & Image
    update_subshape_text(s5.shapes[17].shapes[1], "Figure 2.1. Multi-threaded Producer-Consumer architecture on Linux")
    replace_shape_image(s5, s5.shapes[16], 'assets/presentation_images/fig_architecture.png')

    # -------------------------------------------------------------
    # SLIDE 6: DATA STRUCTURES & CHUNK PROTOCOL (PRESENTER 2)
    # -------------------------------------------------------------
    s6 = prs.slides[5]
    update_subshape_text(s6.shapes[1].shapes[1], "Data Structures & Memory Block Protocol")
    update_subshape_text(s6.shapes[2].shapes[1], "Self-contained 64KB Chunk packet design and 32-slot RAM mapping.")
    # Field 1
    update_subshape_text(s6.shapes[4].shapes[1], "chunk_index")
    update_subshape_text(s6.shapes[5].shapes[1], "Sequential identifier of the data block (from 0 to N-1).")
    # Field 2
    update_subshape_text(s6.shapes[7].shapes[1], "byte_offset")
    update_subshape_text(s6.shapes[8].shapes[1], "Exact byte offset in the target file for direct pwrite64() placement.")
    # Field 3
    update_subshape_text(s6.shapes[10].shapes[1], "data_size")
    update_subshape_text(s6.shapes[11].shapes[1], "Actual payload byte count (up to 64 KB, or remaining bytes at EOF).")
    # Field 4
    update_subshape_text(s6.shapes[13].shapes[1], "payload")
    update_subshape_text(s6.shapes[14].shapes[1], "Raw binary byte array holding downloaded content from HTTP Range.")
    # Footer
    update_subshape_text(s6.shapes[15].shapes[1], "Each RAM slot carries full routing metadata, eliminating sequential file merging.")
    # Caption & Image
    update_subshape_text(s6.shapes[18].shapes[1], "Figure 2.2. Visualization of the 32-slot Bounded Buffer and 256 Disk Blocks matrix")
    replace_shape_image(s6, s6.shapes[17], 'assets/presentation_images/media_1794465971300_87eff79d.png')

    # -------------------------------------------------------------
    # SLIDE 7: THREAD LIFECYCLE & RACE CONDITION (PRESENTER 2)
    # -------------------------------------------------------------
    s7 = prs.slides[6]
    update_subshape_text(s7.shapes[1].shapes[1], "Thread Lifecycle & Conflict Visualization")
    update_subshape_text(s7.shapes[2].shapes[1], "Analyzing Semaphore protection versus memory contention and overwrite bugs.")
    # Card 1
    update_subshape_text(s7.shapes[5].shapes[1], "Pushing Data to Buffer (Produce)")
    update_subshape_text(s7.shapes[6].shapes[1], "Wait on sem_empty > 0, lock Mutex, write slot at head, unlock Mutex, post sem_full.")
    # Card 2
    update_subshape_text(s7.shapes[9].shapes[1], "Popping Data to Disk (Consume)")
    update_subshape_text(s7.shapes[10].shapes[1], "Wait on sem_full > 0, lock Mutex, read slot at tail, unlock Mutex, post sem_empty.")
    # Card 3
    update_subshape_text(s7.shapes[13].shapes[1], "Conflict Without Locks (Race Overwrite)")
    update_subshape_text(s7.shapes[14].shapes[1], "Bypassing locks lets multiple threads overwrite the same RAM slot, corrupting the file.")
    # Caption & Image
    update_subshape_text(s7.shapes[17].shapes[1], "Figure 2.3. Direct comparison: Safe Synchronized Mode vs. Race Condition Mode")
    replace_shape_image(s7, s7.shapes[16], 'assets/presentation_images/fig_race_condition.png')

    # -------------------------------------------------------------
    # SLIDE 8: TECHNICAL COMPARISON TABLE (PRESENTER 2)
    # -------------------------------------------------------------
    s8 = prs.slides[7]
    update_subshape_text(s8.shapes[1].shapes[1], "Technical Comparison: Two Execution Modes")
    update_subshape_text(s8.shapes[2].shapes[1], "Quantitative analysis between Synchronized Mode and Unsynchronized Mode (Race Condition).")
    # Table Headers
    update_subshape_text(s8.shapes[4].shapes[1], "CRITERIA")
    update_subshape_text(s8.shapes[5].shapes[1], "SYNCHRONIZED (SAFE SYNC)")
    update_subshape_text(s8.shapes[6].shapes[1], "UNSYNCHRONIZED (RACE)")
    update_subshape_text(s8.shapes[7].shapes[1], "SYSTEM SIGNIFICANCE")
    # Row 1: Sync Mechanism
    update_subshape_text(s8.shapes[9].shapes[1], "Sync Mechanism")
    update_subshape_text(s8.shapes[10].shapes[1], "Mutex + 2 Semaphores (empty/full)")
    update_subshape_text(s8.shapes[11].shapes[1], "Bypasses all locking primitives")
    update_subshape_text(s8.shapes[12].shapes[1], "Enforces exclusive Critical Section access")
    # Row 2: RAM Collisions
    update_subshape_text(s8.shapes[14].shapes[1], "RAM Collisions")
    update_subshape_text(s8.shapes[15].shapes[1], "0 events (100% thread-safe)")
    update_subshape_text(s8.shapes[16].shapes[1], "Dozens/hundreds of overwrite collisions")
    update_subshape_text(s8.shapes[17].shapes[1], "Visually demonstrates Race Condition")
    # Row 3: SHA-256 Integrity
    update_subshape_text(s8.shapes[19].shapes[1], "SHA-256 Integrity")
    update_subshape_text(s8.shapes[20].shapes[1], "100% match with original checksum")
    update_subshape_text(s8.shapes[21].shapes[1], "Complete mismatch (File corrupted)")
    update_subshape_text(s8.shapes[22].shapes[1], "Proves necessity of synchronization")
    # Row 4: Committed Blocks
    update_subshape_text(s8.shapes[24].shapes[1], "Committed Blocks")
    update_subshape_text(s8.shapes[25].shapes[1], "256/256 Blocks Committed")
    update_subshape_text(s8.shapes[26].shapes[1], "Multiple blocks lost or overwritten")
    update_subshape_text(s8.shapes[27].shapes[1], "Highlighted in red directly on Matrix")
    # Row 5: Bandwidth Usage
    update_subshape_text(s8.shapes[29].shapes[1], "Bandwidth Usage")
    update_subshape_text(s8.shapes[30].shapes[1], "Optimal, smooth without I/O stalls")
    update_subshape_text(s8.shapes[31].shapes[1], "Artificially fast due to skipped writes")
    update_subshape_text(s8.shapes[32].shapes[1], "Performance must never sacrifice safety")
    # Footer
    update_subshape_text(s8.shapes[33].shapes[1], "In Race Condition mode, the UI detects overwrites in real time and marks corrupted blocks in red.")

    # -------------------------------------------------------------
    # SLIDE 9: GTK3 GRAPHICAL WORKSTATION (PRESENTER 3)
    # -------------------------------------------------------------
    s9 = prs.slides[8]
    update_subshape_text(s9.shapes[1].shapes[1], "GTK3 Graphical Concurrency Workstation")
    update_subshape_text(s9.shapes[2].shapes[1], "Native C/GTK3 desktop workstation featuring a modern, vibrant Jira SaaS interface.")
    # Card 1
    update_subshape_text(s9.shapes[5].shapes[1], "Interactive Memory Inspector (Tooltips)")
    update_subshape_text(s9.shapes[6].shapes[1], "Hover over any RAM slot or Disk block to inspect owning threads, byte range, and status.")
    # Card 2
    update_subshape_text(s9.shapes[9].shapes[1], "Dual-Channel Real-Time Chart")
    update_subshape_text(s9.shapes[10].shapes[1], "Tracks two live waveforms: Network Ingress (Blue) vs. Disk Write Egress (Green).")
    # Card 3
    update_subshape_text(s9.shapes[13].shapes[1], "Light / Dark Theme Switcher")
    update_subshape_text(s9.shapes[14].shapes[1], "Instantly toggle between Jira White-Blue light theme and Dark Mode for dark lecture halls.")
    # Caption & Image (Crisp Cropped Workstation UI)
    update_subshape_text(s9.shapes[17].shapes[1], "Figure 3.1. GTK3 Workstation executing multi-threaded download on Ubuntu")
    replace_shape_image(s9, s9.shapes[16], 'assets/presentation_images/crop_concurrency_lab.png')

    # -------------------------------------------------------------
    # SLIDE 10: DOWNLOAD HISTORY & SHA-256 AUDIT (PRESENTER 3)
    # -------------------------------------------------------------
    s10 = prs.slides[9]
    update_subshape_text(s10.shapes[1].shapes[1], "Download History & Integrity Audit")
    update_subshape_text(s10.shapes[2].shapes[1], "Persistent transfer logs, throughput metrics, and automated SHA-256 verification.")
    # Fig 3.2 (Top left) - High-res English Test Datasets card
    update_subshape_text(s10.shapes[5].shapes[1], "Figure 3.2. Direct HTTP Range test datasets (Local & GitHub CDN)")
    replace_shape_image(s10, s10.shapes[4], 'assets/presentation_images/fig_test_datasets.png')
    # Card
    update_subshape_text(s10.shapes[8].shapes[1], "Cryptographic SHA-256 Audit")
    update_subshape_text(s10.shapes[9].shapes[1], "Computes the 64-character hex digest via OpenSSL EVP API and compares it against the source hash.")
    # Fig 3.3 (Right) - Cropped session history table
    update_subshape_text(s10.shapes[12].shapes[1], "Figure 3.3. Session History and File Integrity Audit Table (Dark Mode)")
    replace_shape_image(s10, s10.shapes[11], 'assets/presentation_images/crop_session_history.png')

    # -------------------------------------------------------------
    # SLIDE 11: EXPERIMENTAL RESULTS ON UBUNTU (PRESENTER 3)
    # -------------------------------------------------------------
    s11 = prs.slides[10]
    update_subshape_text(s11.shapes[1].shapes[1], "Experimental Results on Linux")
    update_subshape_text(s11.shapes[2].shapes[1], "Test environment: Ubuntu 24.04 LTS x86_64, GCC 13, POSIX pthreads & libcurl.")
    # Stat 1
    update_subshape_text(s11.shapes[4].shapes[1], "256/256")
    update_subshape_text(s11.shapes[5].shapes[1], "Valid Disk Blocks")
    update_subshape_text(s11.shapes[6].shapes[1], "100% committed safely under Safe Sync mode.")
    # Stat 2
    update_subshape_text(s11.shapes[8].shapes[1], "100%")
    update_subshape_text(s11.shapes[9].shapes[1], "SHA-256 Match")
    update_subshape_text(s11.shapes[10].shapes[1], "Verified bit-for-bit against official GitHub hashes.")
    # Stat 3
    update_subshape_text(s11.shapes[12].shapes[1], "3.8x")
    update_subshape_text(s11.shapes[13].shapes[1], "Speedup Factor")
    update_subshape_text(s11.shapes[14].shapes[1], "Nearly 4x faster than single-threaded downloading.")
    # Big Card
    update_subshape_text(s11.shapes[17].shapes[1], "Benchmark & Comparison Arena")
    update_subshape_text(s11.shapes[18].shapes[1], "Built-in 3rd workspace page running both modes (Safe Sync vs. Unsynchronized) on the same sample file to visualize execution time, collisions, and CPU load side by side.")
    update_subshape_text(s11.shapes[19].shapes[1], "Tested reliably across small (13 MB), medium (110–145 MB), and large (>1 GB) files.")

    # -------------------------------------------------------------
    # SLIDE 12: CONCLUSION & FUTURE WORK (PRESENTER 3)
    # -------------------------------------------------------------
    s12 = prs.slides[11]
    update_subshape_text(s12.shapes[1].shapes[1], "Conclusion & Future Roadmap")
    update_subshape_text(s12.shapes[2].shapes[1], "KEY ACHIEVEMENTS")
    # Results
    update_subshape_text(s12.shapes[5].shapes[1], "Built a complete POSIX-compliant multi-threaded file downloader in C.")
    update_subshape_text(s12.shapes[8].shapes[1], "Solved the Bounded Buffer problem using Semaphores and Mutexes with 100% data integrity.")
    update_subshape_text(s12.shapes[11].shapes[1], "Delivered a responsive GTK3 Jira SaaS UI with live RAM inspection, charts, and Benchmark Arena.")
    # Future work
    update_subshape_text(s12.shapes[12].shapes[1], "FUTURE IMPROVEMENTS")
    update_subshape_text(s12.shapes[15].shapes[1], "Add smart Pause / Resume support backed by the saved Disk Block Allocation Matrix.")
    update_subshape_text(s12.shapes[18].shapes[1], "Implement Dynamic Rate Limiting to auto-balance network ingress against disk write speed.")
    update_subshape_text(s12.shapes[21].shapes[1], "Package as a background systemd daemon exposing a Unix Domain Socket IPC API for web clients.")

    # -------------------------------------------------------------
    # SLIDE 13: THANK YOU & Q&A (PRESENTER 3)
    # -------------------------------------------------------------
    s13 = prs.slides[12]
    update_subshape_text(s13.shapes[1].shapes[1], "Thank You!")
    update_subshape_text(s13.shapes[2].shapes[1], "Thank you for your attention // Questions & Discussion (Q&A)")

    print(f"Saving generated presentation to: {OUTPUT_PATH}")
    prs.save(OUTPUT_PATH)
    prs.save(ARTIFACT_OUTPUT)
    print("Successfully built and saved presentation!")

if __name__ == '__main__':
    main()
