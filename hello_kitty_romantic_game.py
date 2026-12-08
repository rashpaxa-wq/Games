import sys
import math
import random
import pygame

# Initialize Pygame & Font Engine
pygame.init()
pygame.font.init()

# --- Display Settings ---
WIDTH, HEIGHT = 900, 650
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kaniakai Shako - Romantic 7 Doors")
CLOCK = pygame.time.Clock()

# --- Color Palette (Pink, White & Kitty Aesthetic) ---
DARK_PINK  = (230, 80, 140)
MID_PINK   = (255, 150, 190)
LIGHT_PINK = (255, 205, 225)
PASTEL_BG  = (255, 240, 246)
WHITE      = (255, 255, 255)
GOLD       = (255, 215, 0)
TEXT_COLOR = (120, 30, 70)
RED_BOW    = (240, 50, 90)

# --- Fonts ---
FONT_TITLE = pygame.font.SysFont("arial", 38, bold=True)
FONT_SUB   = pygame.font.SysFont("arial", 24, bold=True)
FONT_BODY  = pygame.font.SysFont("arial", 20)

# --- Game State Management ---
game_state = "INTRO"
selected_door_index = None

# --- Content for 7 Romantic Doors (Sorani Kurdish) ---
DOOR_CONTENTS = [
    {
        "title": "دەرگای ١: نامەی خۆشەویستی",
        "text": "تۆ جوانترین دیاری ژیانی منیت، هەموو ڕۆژێک زیاتر خۆشم دەوێیت!",
        "symbol": "💌"
    },
    {
        "title": "دەرگای ٢: گوڵێکی سوور",
        "text": "ئەم گوڵە بچووکەیە بۆ تەواوی جوانی و میهرەبانیت.",
        "symbol": "🌹"
    },
    {
        "title": "دەرگای ٣: بەڵێننامە",
        "text": "بەڵێن بێت هەمیشە لە تەنیشتت بم و بزە بخەمە سەر لێوەکانت.",
        "symbol": "💍"
    },
    {
        "title": "دەرگای ٤: ئەستێرەی ئاوات",
        "text": "گەورەترین ئاواتم ئەوەیە هەمیشە بە بەختەوەری لەگەڵت بژیم.",
        "symbol": "⭐"
    },
    {
        "title": "دەرگای ٥: ئاوازی دڵ",
        "text": "دەنگی پێکەنینەکانت ئارامبەخشترین موزیکی جیهانە بۆ من.",
        "symbol": "🎵"
    },
    {
        "title": "دەرگای ٦: شیرینی خۆشەویستی",
        "text": "ژین لەگەڵ تۆدا بەقەد شیرینترین شوکولاتەکان خۆشە!",
        "symbol": "🍬"
    },
    {
        "title": "دەرگای ٧: دڵی هەتاهەتایی",
        "text": "خۆشەویستیت تەواوی دڵمی داگیرکردووە، تا ئەبەد کانیەکەی شاکۆ!",
        "symbol": "💖"
    }
]

# --- Floating Background Hearts ---
bg_hearts = []
for _ in range(25):
    bg_hearts.append({
        "x": random.randint(0, WIDTH),
        "y": random.randint(0, HEIGHT),
        "speed": random.uniform(0.5, 1.5),
        "size": random.randint(8, 16)
    })

def update_and_draw_hearts(surface):
    for h in bg_hearts:
        h["y"] -= h["speed"]
        if h["y"] < -20:
            h["y"] = HEIGHT + 20
            h["x"] = random.randint(0, WIDTH)
        pygame.draw.circle(surface, LIGHT_PINK, (int(h["x"]), int(h["y"])), h["size"])

# --- Helper: Draw Hello Kitty Bow ---
def draw_kitty_bow(surface, center_x, center_y, scale=1.0):
    r = int(12 * scale)
    pygame.draw.circle(surface, RED_BOW, (center_x, center_y), r)
    pygame.draw.ellipse(surface, RED_BOW, (center_x - int(30*scale), center_y - int(15*scale), int(24*scale), int(30*scale)))
    pygame.draw.ellipse(surface, RED_BOW, (center_x + int(6*scale), center_y - int(15*scale), int(24*scale), int(30*scale)))
    pygame.draw.circle(surface, WHITE, (center_x, center_y), r, 2)

# --- Door Positions Calculation ---
def get_door_rects():
    rects = []
    door_w, door_h = 130, 180
    
    start_x1 = (WIDTH - (4 * door_w + 3 * 30)) // 2
    for i in range(4):
        x = start_x1 + i * (door_w + 30)
        y = 140
        rects.append(pygame.Rect(x, y, door_w, door_h))
        
    start_x2 = (WIDTH - (3 * door_w + 2 * 30)) // 2
    for i in range(3):
        x = start_x2 + i * (door_w + 30)
        y = 360
        rects.append(pygame.Rect(x, y, door_w, door_h))
        
    return rects

DOOR_RECTS = get_door_rects()
opened_doors = [False] * 7

# --- Render Screens ---
def draw_intro_screen():
    SCREEN.fill(PASTEL_BG)
    update_and_draw_hearts(SCREEN)

    card = pygame.Rect(WIDTH//2 - 250, HEIGHT//2 - 180, 500, 360)
    pygame.draw.rect(SCREEN, WHITE, card, border_radius=25)
    pygame.draw.rect(SCREEN, MID_PINK, card, width=6, border_radius=25)

    title_surface = FONT_TITLE.render("Kaniakai Shako", True, DARK_PINK)
    SCREEN.blit(title_surface, title_surface.get_rect(center=(WIDTH//2, HEIGHT//2 - 100)))

    sub_surface = FONT_SUB.render("بەخێربێیت بۆ جیهانی ٧ دەرگا ڕومانسیەکەم", True, TEXT_COLOR)
    SCREEN.blit(sub_surface, sub_surface.get_rect(center=(WIDTH//2, HEIGHT//2 - 30)))

    draw_kitty_bow(SCREEN, WIDTH//2, HEIGHT//2 - 145, scale=1.2)

    btn_rect = pygame.Rect(WIDTH//2 - 110, HEIGHT//2 + 50, 220, 55)
    pygame.draw.rect(SCREEN, DARK_PINK, btn_rect, border_radius=30)
    pygame.draw.rect(SCREEN, WHITE, btn_rect, width=3, border_radius=30)
    
    btn_text = FONT_SUB.render("دەرگاکان بکەرەوە", True, WHITE)
    SCREEN.blit(btn_text, btn_text.get_rect(center=btn_rect.center))

    return btn_rect

def draw_doors_screen():
    SCREEN.fill(PASTEL_BG)
    update_and_draw_hearts(SCREEN)

    banner = FONT_TITLE.render("کانیەکەی شاکۆ - ٧ دەرگا شاره‌زاکه‌", True, DARK_PINK)
    SCREEN.blit(banner, banner.get_rect(center=(WIDTH//2, 60)))

    for i, rect in enumerate(DOOR_RECTS):
        is_opened = opened_doors[i]
        color = LIGHT_PINK if is_opened else MID_PINK
        pygame.draw.rect(SCREEN, color, rect, border_radius=15)
        pygame.draw.rect(SCREEN, WHITE if not is_opened else DARK_PINK, rect, width=4, border_radius=15)

        knob_x = rect.x + 20 if not is_opened else rect.x + rect.width - 20
        pygame.draw.circle(SCREEN, GOLD, (knob_x, rect.centery), 8)

        num_surf = FONT_SUB.render(f"دەرگای {i+1}", True, TEXT_COLOR if is_opened else WHITE)
        SCREEN.blit(num_surf, num_surf.get_rect(center=(rect.centerx, rect.centery - 20)))

        status_text = "کراوەتەوە" if is_opened else "دایبخە/بیکەرەوە"
        stat_surf = FONT_BODY.render(status_text, True, DARK_PINK if is_opened else WHITE)
        SCREEN.blit(stat_surf, stat_surf.get_rect(center=(rect.centerx, rect.centery + 30)))

        draw_kitty_bow(SCREEN, rect.centerx, rect.y + 10, scale=0.6)

def draw_door_content_popup(index):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 100))
    SCREEN.blit(overlay, (0, 0))

    modal = pygame.Rect(WIDTH//2 - 260, HEIGHT//2 - 180, 520, 360)
    pygame.draw.rect(SCREEN, WHITE, modal, border_radius=20)
    pygame.draw.rect(SCREEN, DARK_PINK, modal, width=6, border_radius=20)

    item = DOOR_CONTENTS[index]

    t_surf = FONT_TITLE.render(item["title"], True, DARK_PINK)
    SCREEN.blit(t_surf, t_surf.get_rect(center=(WIDTH//2, HEIGHT//2 - 110)))

    draw_kitty_bow(SCREEN, WIDTH//2, HEIGHT//2 - 150, scale=1.0)

    m_surf = FONT_SUB.render(item["text"], True, TEXT_COLOR)
    SCREEN.blit(m_surf, m_surf.get_rect(center=(WIDTH//2, HEIGHT//2 - 10)))

    close_btn = pygame.Rect(WIDTH//2 - 80, HEIGHT//2 + 90, 160, 45)
    pygame.draw.rect(SCREEN, MID_PINK, close_btn, border_radius=20)
    pygame.draw.rect(SCREEN, WHITE, close_btn, width=2, border_radius=20)

    c_text = FONT_SUB.render("گەڕانەوە", True, WHITE)
    SCREEN.blit(c_text, c_text.get_rect(center=close_btn.center))

    return close_btn

# --- Main Game Loop ---
def main():
    global game_state, selected_door_index

    start_button_rect = None
    close_button_rect = None

    running = True
    while running:
        CLOCK.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = event.pos

                if game_state == "INTRO":
                    if start_button_rect and start_button_rect.collidepoint(mouse_pos):
                        game_state = "DOORS"

                elif game_state == "DOORS":
                    for i, rect in enumerate(DOOR_RECTS):
                        if rect.collidepoint(mouse_pos):
                            selected_door_index = i
                            opened_doors[i] = True
                            game_state = "DOOR_OPEN"
                            break

                elif game_state == "DOOR_OPEN":
                    if close_button_rect and close_button_rect.collidepoint(mouse_pos):
                        game_state = "DOORS"

        if game_state == "INTRO":
            start_button_rect = draw_intro_screen()
        elif game_state == "DOORS":
            draw_doors_screen()
        elif game_state == "DOOR_OPEN":
            draw_doors_screen()
            close_button_rect = draw_door_content_popup(selected_door_index)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
