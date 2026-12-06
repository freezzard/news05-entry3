import os as zeta_os

from PIL import Image, ImageDraw, ImageFont

import data
import render_map

ZETA_W = 1024
ZETA_H = 1024
ZETA_PAPER = (246, 241, 229)
ZETA_INK = (22, 19, 14)
ZETA_NAVY = (15, 34, 66)
ZETA_RED = (168, 30, 20)
ZETA_GOLD = (201, 162, 39)
ZETA_GOLD_LT = (217, 165, 33)
ZETA_MUTED = (91, 83, 68)
ZETA_TEAL = (14, 107, 98)
ZETA_CARD = (255, 253, 247)
ZETA_LINE = (203, 192, 172)
ZETA_FONT_DIR = "/usr/share/fonts/truetype/liberation"
ZETA_PIN_OFF = {1: (0, 16), 8: (0, -16), 26: (26, 10), 6: (8, -14), 11: (-24, 14), 5: (18, -8), 7: (24, 2), 4: (14, 12)}


def zeta_font(zeta_name, zeta_size):
    zeta_path = zeta_os.path.join(ZETA_FONT_DIR, zeta_name)
    zeta_loaded = ImageFont.truetype(zeta_path, zeta_size)
    return zeta_loaded


def zeta_wrap(zeta_draw, zeta_text, zeta_font_obj, zeta_maxw):
    zeta_words = zeta_text.split(" ")
    zeta_lines = []
    zeta_cur = ""
    zeta_i = 0
    while zeta_i < len(zeta_words):
        zeta_word = zeta_words[zeta_i]
        zeta_trial = zeta_word if zeta_cur == "" else zeta_cur + " " + zeta_word
        zeta_wide = zeta_draw.textlength(zeta_trial, font=zeta_font_obj)
        zeta_fits = zeta_wide <= zeta_maxw
        if zeta_fits:
            zeta_cur = zeta_trial
        if zeta_fits is False:
            zeta_lines.append(zeta_cur)
            zeta_cur = zeta_word
        zeta_i += 1
    zeta_has_tail = zeta_cur != ""
    if zeta_has_tail:
        zeta_lines.append(zeta_cur)
    return zeta_lines


def zeta_shorten(zeta_draw, zeta_text, zeta_font_obj, zeta_maxw):
    zeta_out = zeta_text
    zeta_wide = zeta_draw.textlength(zeta_out, font=zeta_font_obj)
    zeta_too_wide = zeta_wide > zeta_maxw
    while zeta_too_wide:
        zeta_words = zeta_out.split(" ")
        zeta_words = zeta_words[:-1]
        zeta_out = " ".join(zeta_words) + "..."
        zeta_wide = zeta_draw.textlength(zeta_out, font=zeta_font_obj)
        zeta_too_wide = zeta_wide > zeta_maxw
    return zeta_out


def zeta_badge(zeta_draw, zeta_x, zeta_y, zeta_text, zeta_fill):
    zeta_bf = zeta_font("LiberationSans-Bold.ttf", 11)
    zeta_tw = zeta_draw.textlength(zeta_text, font=zeta_bf)
    zeta_w = int(zeta_tw) + 16
    zeta_draw.rounded_rectangle([zeta_x, zeta_y, zeta_x + zeta_w, zeta_y + 20], radius=10, fill=zeta_fill)
    zeta_draw.text((zeta_x + 8, zeta_y + 4), zeta_text, fill=(255, 255, 255), font=zeta_bf)
    return zeta_w


def zeta_kicker(zeta_draw, zeta_x, zeta_y, zeta_text, zeta_color):
    zeta_kf = zeta_font("LiberationSans-Bold.ttf", 12)
    zeta_draw.text((zeta_x, zeta_y), zeta_text, fill=zeta_color, font=zeta_kf)
    return zeta_kf


def zeta_hero_chart(zeta_draw, zeta_x, zeta_y, zeta_w):
    zeta_bf = zeta_font("LiberationSans-Bold.ttf", 13)
    zeta_rf = zeta_font("LiberationSans-Regular.ttf", 12)
    zeta_bars = [("DRONES", 123, ZETA_RED), ("MISSILES", 25, ZETA_NAVY), ("KILLED", 12, ZETA_GOLD)]
    zeta_row = 0
    while zeta_row < len(zeta_bars):
        zeta_label, zeta_val, zeta_col = zeta_bars[zeta_row]
        zeta_yy = zeta_y + zeta_row * 34
        zeta_draw.text((zeta_x, zeta_yy), zeta_label, fill=ZETA_INK, font=zeta_bf)
        zeta_bw = int(zeta_val / 123.0 * (zeta_w - 90))
        zeta_draw.rectangle([zeta_x + 82, zeta_yy + 2, zeta_x + 82 + zeta_bw, zeta_yy + 16], fill=zeta_col)
        zeta_draw.text((zeta_x + 88 + zeta_bw, zeta_yy), str(zeta_val), fill=ZETA_INK, font=zeta_bf)
        zeta_row += 1
    zeta_draw.text((zeta_x, zeta_y + 106), "Kyiv barrage, 5 Dec - Reuters tally", fill=ZETA_MUTED, font=zeta_rf)
    return zeta_y + 122


def zeta_draw_hero1(zeta_draw, zeta_story):
    zeta_x = 12
    zeta_y = 84
    zeta_w = 1000
    zeta_h = 202
    zeta_draw.rectangle([zeta_x, zeta_y, zeta_x + zeta_w, zeta_y + zeta_h], fill=ZETA_CARD, outline=ZETA_LINE, width=1)
    zeta_draw.rectangle([zeta_x, zeta_y, zeta_x + 8, zeta_y + zeta_h], fill=ZETA_RED)
    zeta_num, zeta_region, zeta_kick, zeta_head, zeta_deck, zeta_src, zeta_lat, zeta_lon = zeta_story
    zeta_kicker(zeta_draw, zeta_x + 22, zeta_y + 10, "1  -  EUROPE  -  KYIV UNDER FIRE", ZETA_RED)
    zeta_badge(zeta_draw, zeta_x + zeta_w - 118, zeta_y + 8, "CONFIRMED", ZETA_RED)
    zeta_hf = zeta_font("LiberationSerif-Bold.ttf", 40)
    zeta_lines = zeta_wrap(zeta_draw, zeta_head, zeta_hf, 600)
    zeta_ly = zeta_y + 32
    zeta_i = 0
    while zeta_i < len(zeta_lines):
        zeta_draw.text((zeta_x + 22, zeta_ly), zeta_lines[zeta_i], fill=ZETA_INK, font=zeta_hf)
        zeta_ly += 44
        zeta_i += 1
    zeta_df = zeta_font("LiberationSerif-Regular.ttf", 16)
    zeta_dlines = zeta_wrap(zeta_draw, zeta_deck, zeta_df, 600)
    zeta_dy = zeta_ly + 2
    zeta_j = 0
    while zeta_j < len(zeta_dlines):
        zeta_draw.text((zeta_x + 22, zeta_dy), zeta_dlines[zeta_j], fill=ZETA_INK, font=zeta_df)
        zeta_dy += 20
        zeta_j += 1
    zeta_sf = zeta_font("LiberationSans-Regular.ttf", 11)
    zeta_draw.text((zeta_x + 22, zeta_y + zeta_h - 42), zeta_src, fill=ZETA_MUTED, font=zeta_sf)
    zeta_hero_chart(zeta_draw, zeta_x + 660, zeta_y + 36, 320)
    zeta_why = data.ZETA_HERO_WHY[1]
    zeta_wf = zeta_font("LiberationSerif-Italic.ttf", 13)
    zeta_wlines = zeta_wrap(zeta_draw, zeta_why, zeta_wf, zeta_w - 44)
    zeta_wy = zeta_y + zeta_h - 22
    zeta_draw.rectangle([zeta_x, zeta_wy - 4, zeta_x + zeta_w, zeta_y + zeta_h], fill=(247, 232, 205))
    zeta_draw.rectangle([zeta_x, zeta_wy - 4, zeta_x + 6, zeta_y + zeta_h], fill=ZETA_GOLD)
    zeta_k = 0
    while zeta_k < len(zeta_wlines):
        zeta_draw.text((zeta_x + 16, zeta_wy + zeta_k * 15), zeta_wlines[zeta_k], fill=ZETA_INK, font=zeta_wf)
        zeta_k += 1
    return zeta_y + zeta_h


def zeta_draw_hero_small(zeta_draw, zeta_story, zeta_x, zeta_y, zeta_w, zeta_h):
    zeta_num, zeta_region, zeta_kick, zeta_head, zeta_deck, zeta_src, zeta_lat, zeta_lon = zeta_story
    zeta_draw.rectangle([zeta_x, zeta_y, zeta_x + zeta_w, zeta_y + zeta_h], fill=ZETA_CARD, outline=ZETA_LINE, width=1)
    zeta_draw.rectangle([zeta_x, zeta_y, zeta_x + zeta_w, zeta_y + 5], fill=ZETA_NAVY)
    zeta_kicker(zeta_draw, zeta_x + 14, zeta_y + 12, "%d  -  %s  -  %s" % (zeta_num, zeta_region, zeta_kick), ZETA_RED)
    zeta_badge_text = "OFFICIAL" if zeta_num == 2 else "CONFIRMED"
    zeta_badge(zeta_draw, zeta_x + zeta_w - 108, zeta_y + 10, zeta_badge_text, ZETA_NAVY)
    zeta_hf = zeta_font("LiberationSerif-Bold.ttf", 21)
    zeta_lines = zeta_wrap(zeta_draw, zeta_head, zeta_hf, zeta_w - 28)
    zeta_ly = zeta_y + 36
    zeta_i = 0
    while zeta_i < len(zeta_lines):
        zeta_draw.text((zeta_x + 14, zeta_ly), zeta_lines[zeta_i], fill=ZETA_INK, font=zeta_hf)
        zeta_ly += 24
        zeta_i += 1
    zeta_df = zeta_font("LiberationSans-Regular.ttf", 12)
    zeta_dlines = zeta_wrap(zeta_draw, zeta_deck, zeta_df, zeta_w - 28)
    zeta_dy = zeta_ly + 2
    zeta_j = 0
    while zeta_j < len(zeta_dlines):
        zeta_draw.text((zeta_x + 14, zeta_dy), zeta_dlines[zeta_j], fill=ZETA_INK, font=zeta_df)
        zeta_dy += 15
        zeta_j += 1
    zeta_sf = zeta_font("LiberationSans-Regular.ttf", 10)
    zeta_draw.text((zeta_x + 14, zeta_y + zeta_h - 16), zeta_src, fill=ZETA_MUTED, font=zeta_sf)
    return zeta_y + zeta_h


def zeta_draw_mid(zeta_draw, zeta_story, zeta_x, zeta_y, zeta_w, zeta_h):
    zeta_num, zeta_region, zeta_kick, zeta_head, zeta_deck, zeta_src, zeta_lat, zeta_lon = zeta_story
    zeta_draw.rectangle([zeta_x, zeta_y, zeta_x + zeta_w, zeta_y + zeta_h], fill=ZETA_CARD, outline=ZETA_LINE, width=1)
    zeta_draw.ellipse([zeta_x + 10, zeta_y + 8, zeta_x + 30, zeta_y + 28], fill=ZETA_NAVY)
    zeta_nf = zeta_font("LiberationSans-Bold.ttf", 12)
    zeta_nt = str(zeta_num)
    zeta_ntw = zeta_draw.textlength(zeta_nt, font=zeta_nf)
    zeta_draw.text((zeta_x + 20 - zeta_ntw / 2, zeta_y + 11), zeta_nt, fill=(255, 255, 255), font=zeta_nf)
    zeta_kicker(zeta_draw, zeta_x + 38, zeta_y + 11, zeta_kick, ZETA_RED)
    zeta_hf = zeta_font("LiberationSerif-Bold.ttf", 15)
    zeta_lines = zeta_wrap(zeta_draw, zeta_head, zeta_hf, zeta_w - 20)
    zeta_ly = zeta_y + 32
    zeta_i = 0
    while zeta_i < len(zeta_lines):
        zeta_draw.text((zeta_x + 10, zeta_ly), zeta_lines[zeta_i], fill=ZETA_INK, font=zeta_hf)
        zeta_ly += 18
        zeta_i += 1
    zeta_df = zeta_font("LiberationSans-Regular.ttf", 11)
    zeta_dlines = zeta_wrap(zeta_draw, zeta_deck, zeta_df, zeta_w - 20)
    zeta_dy = zeta_ly + 2
    zeta_j = 0
    while zeta_j < len(zeta_dlines):
        zeta_draw.text((zeta_x + 10, zeta_dy), zeta_dlines[zeta_j], fill=ZETA_MUTED, font=zeta_df)
        zeta_dy += 14
        zeta_j += 1
    return zeta_y + zeta_h


def zeta_draw_briefs(zeta_draw, zeta_y):
    zeta_bf = zeta_font("LiberationSans-Bold.ttf", 12)
    zeta_draw.text((12, zeta_y), "THE DAY IN BRIEF  -  17 MORE STORIES, ALL 5 DECEMBER", fill=ZETA_NAVY, font=zeta_bf)
    zeta_draw.line([12, zeta_y + 18, 1012, zeta_y + 18], fill=ZETA_NAVY, width=2)
    zeta_rf = zeta_font("LiberationSans-Regular.ttf", 12)
    zeta_hf = zeta_font("LiberationSans-Bold.ttf", 12)
    zeta_row = 0
    while zeta_row < 9:
        zeta_col = 0
        while zeta_col < 2:
            zeta_idx = 11 + zeta_row * 2 + zeta_col
            zeta_in_range = zeta_idx < len(data.ZETA_STORIES)
            if zeta_in_range:
                zeta_story = data.ZETA_STORIES[zeta_idx]
                zeta_num, zeta_region, zeta_kick, zeta_head, zeta_deck, zeta_src, zeta_lat, zeta_lon = zeta_story
                zeta_bx = 12 + zeta_col * 506
                zeta_by = zeta_y + 26 + zeta_row * 22
                zeta_num_txt = "%d. " % zeta_num
                zeta_draw.text((zeta_bx, zeta_by), zeta_num_txt, fill=ZETA_RED, font=zeta_hf)
                zeta_nw = zeta_draw.textlength(zeta_num_txt, font=zeta_hf)
                zeta_src_short = zeta_src.split(" - ")[0]
                zeta_src_txt = "  " + zeta_src_short
                zeta_sw = zeta_draw.textlength(zeta_src_txt, font=zeta_rf)
                zeta_head_fit = zeta_shorten(zeta_draw, zeta_head, zeta_hf, 494 - zeta_nw - zeta_sw)
                zeta_hw = zeta_draw.textlength(zeta_head_fit, font=zeta_hf)
                zeta_draw.text((zeta_bx + zeta_nw, zeta_by), zeta_head_fit, fill=ZETA_INK, font=zeta_hf)
                zeta_draw.text((zeta_bx + zeta_nw + zeta_hw, zeta_by), zeta_src_txt, fill=ZETA_MUTED, font=zeta_rf)
            zeta_col += 1
        zeta_row += 1
    return zeta_y + 26 + 9 * 22


def zeta_draw_bottom(zeta_draw, zeta_y, zeta_img):
    zeta_h = 134
    zeta_draw.rectangle([12, zeta_y, 512, zeta_y + zeta_h], fill=ZETA_CARD, outline=ZETA_LINE, width=1)
    zeta_tf = zeta_font("LiberationSans-Bold.ttf", 12)
    zeta_draw.text((22, zeta_y + 8), "PINNED 1-11  -  REAL ATLAS", fill=ZETA_NAVY, font=zeta_tf)
    zeta_box = (22, zeta_y + 28, 502, zeta_y + zeta_h - 6)
    zeta_here = zeta_os.path.dirname(zeta_os.path.abspath(__file__))
    zeta_coast = zeta_os.path.join(zeta_here, "coast.bin")
    zeta_polys = render_map.zeta_load_coast(zeta_coast)
    render_map.zeta_draw_coast(zeta_draw, zeta_polys, zeta_box, (120, 110, 95))
    render_map.zeta_set_pin_font(zeta_font("LiberationSans-Bold.ttf", 11))
    zeta_p = 0
    while zeta_p < len(data.ZETA_PINS):
        zeta_num = data.ZETA_PINS[zeta_p]
        zeta_story = data.ZETA_STORIES[zeta_num - 1]
        zeta_snum, zeta_sreg, zeta_skick, zeta_shead, zeta_sdeck, zeta_ssrc, zeta_slat, zeta_slon = zeta_story
        zeta_has_geo = zeta_slat is not None
        if zeta_has_geo:
            zeta_off = ZETA_PIN_OFF.get(zeta_num, (0, 0))
            render_map.zeta_draw_pin(zeta_draw, zeta_num, zeta_slon, zeta_slat, zeta_box, ZETA_RED, zeta_off[0], zeta_off[1])
        zeta_p += 1
    zeta_rx = 524
    zeta_rw = 488
    zeta_draw.rectangle([zeta_rx, zeta_y, zeta_rx + zeta_rw, zeta_y + zeta_h], fill=ZETA_CARD, outline=ZETA_LINE, width=1)
    zeta_draw.text((zeta_rx + 12, zeta_y + 8), "THE DAY IN NUMBERS", fill=ZETA_NAVY, font=zeta_tf)
    zeta_kf = zeta_font("LiberationSans-Bold.ttf", 16)
    zeta_lf = zeta_font("LiberationSans-Regular.ttf", 10)
    zeta_k = 0
    while zeta_k < len(data.ZETA_KPI):
        zeta_val, zeta_lab, zeta_ref = data.ZETA_KPI[zeta_k]
        zeta_kx = zeta_rx + 12 + (zeta_k % 3) * 158
        zeta_ky = zeta_y + 30 + (zeta_k // 3) * 34
        zeta_draw.text((zeta_kx, zeta_ky), zeta_val, fill=ZETA_RED, font=zeta_kf)
        zeta_draw.text((zeta_kx, zeta_ky + 18), zeta_lab, fill=ZETA_MUTED, font=zeta_lf)
        zeta_k += 1
    zeta_draw.text((zeta_rx + 12, zeta_y + 100), "REGIONS: Europe 9 - N. America 6 - Asia 5 - Mid East 5 - Africa 2 - Global 1",
                   fill=ZETA_INK, font=zeta_lf)
    zeta_draw.text((zeta_rx + 12, zeta_y + 116), "TIMELINE UTC: 10:43 Reko Diq - 11:57 Kyiv - 17:00 Gambia - 19:17 Fort Hood",
                   fill=ZETA_INK, font=zeta_lf)
    return zeta_y + zeta_h


def zeta_build():
    zeta_img = Image.new("RGB", (ZETA_W, ZETA_H), ZETA_PAPER)
    zeta_draw = ImageDraw.Draw(zeta_img)
    zeta_draw.rectangle([0, 0, ZETA_W, 76], fill=ZETA_NAVY)
    zeta_draw.rectangle([0, 76, ZETA_W, 80], fill=ZETA_GOLD)
    zeta_tf = zeta_font("LiberationSerif-Bold.ttf", 38)
    zeta_draw.text((24, 8), "THE WORLD IN ONE DAY", fill=(255, 255, 255), font=zeta_tf)
    zeta_df = zeta_font("LiberationSans-Bold.ttf", 14)
    zeta_draw.text((24, 52), "SATURDAY 5 DECEMBER 2026", fill=ZETA_GOLD_LT, font=zeta_df)
    zeta_rf = zeta_font("LiberationSans-Bold.ttf", 13)
    zeta_draw.text((760, 14), "28 DATED STORIES", fill=(255, 255, 255), font=zeta_rf)
    zeta_draw.text((760, 36), "6 CONTINENTS - ALL 5 DEC", fill=ZETA_GOLD_LT, font=zeta_rf)
    zeta_draw.text((760, 56), "SOURCES: REUTERS - AP - AFP", fill=(255, 255, 255), font=zeta_font("LiberationSans-Regular.ttf", 10))
    zeta_draw_hero1(zeta_draw, data.ZETA_STORIES[0])
    zeta_draw_hero_small(zeta_draw, data.ZETA_STORIES[1], 12, 292, 494, 128)
    zeta_draw_hero_small(zeta_draw, data.ZETA_STORIES[2], 518, 292, 494, 128)
    zeta_m = 0
    while zeta_m < 8:
        zeta_story = data.ZETA_STORIES[3 + zeta_m]
        zeta_mx = 12 + (zeta_m % 4) * 252
        zeta_my = 428 + (zeta_m // 4) * 102
        zeta_draw_mid(zeta_draw, zeta_story, zeta_mx, zeta_my, 244, 94)
        zeta_m += 1
    zeta_by = zeta_draw_briefs(zeta_draw, 636)
    zeta_draw_bottom(zeta_draw, 846, zeta_img)
    zeta_draw.rectangle([0, 986, ZETA_W, ZETA_H], fill=ZETA_NAVY)
    zeta_cf = zeta_font("LiberationSans-Bold.ttf", 12)
    zeta_ct = data.ZETA_DATE_CHECK
    zeta_cw = zeta_draw.textlength(zeta_ct, font=zeta_cf)
    zeta_draw.text(((ZETA_W - zeta_cw) / 2, 997), zeta_ct, fill=ZETA_GOLD_LT, font=zeta_cf)
    return zeta_img


def zeta_main():
    zeta_here = zeta_os.path.dirname(zeta_os.path.abspath(__file__))
    zeta_img = zeta_build()
    zeta_out = zeta_os.path.join(zeta_here, "entry.png")
    zeta_img.save(zeta_out, format="PNG")
    print("rendered %s" % zeta_out)
    zeta_done = 0
    return zeta_done


raise SystemExit(zeta_main())
