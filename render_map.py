import struct as zeta_struct
import zlib as zeta_zlib


def zeta_load_coast(zeta_path):
    zeta_blob = open(zeta_path, "rb").read()
    zeta_raw = zeta_zlib.decompress(zeta_blob)
    zeta_head = zeta_raw[:6]
    zeta_head_ok = zeta_head == b"COAST1"
    zeta_polys = []
    if zeta_head_ok:
        zeta_off = 6
        zeta_npoly = zeta_struct.unpack_from(">I", zeta_raw, zeta_off)[0]
        zeta_off += 4
        zeta_i = 0
        while zeta_i < zeta_npoly:
            zeta_npts = zeta_struct.unpack_from(">I", zeta_raw, zeta_off)[0]
            zeta_off += 4
            zeta_pts = []
            zeta_j = 0
            while zeta_j < zeta_npts:
                zeta_lon, zeta_lat = zeta_struct.unpack_from(">ff", zeta_raw, zeta_off)
                zeta_off += 8
                zeta_pts.append((zeta_lon, zeta_lat))
                zeta_j += 1
            zeta_polys.append(zeta_pts)
            zeta_i += 1
    return zeta_polys


def zeta_project(zeta_lon, zeta_lat, zeta_box):
    zeta_x0, zeta_y0, zeta_x1, zeta_y1 = zeta_box
    zeta_span_x = zeta_x1 - zeta_x0
    zeta_span_y = zeta_y1 - zeta_y0
    zeta_px = zeta_x0 + (zeta_lon + 180.0) / 360.0 * zeta_span_x
    zeta_py = zeta_y0 + (90.0 - zeta_lat) / 180.0 * zeta_span_y
    return (zeta_px, zeta_py)


def zeta_draw_coast(zeta_draw, zeta_polys, zeta_box, zeta_color):
    zeta_i = 0
    while zeta_i < len(zeta_polys):
        zeta_poly = zeta_polys[zeta_i]
        zeta_xy = [zeta_project(zeta_lon, zeta_lat, zeta_box) for zeta_lon, zeta_lat in zeta_poly]
        zeta_draw.line(zeta_xy, fill=zeta_color, width=1)
        zeta_i += 1
    return len(zeta_polys)


def zeta_draw_pin(zeta_draw, zeta_num, zeta_lon, zeta_lat, zeta_box, zeta_fill, zeta_dx, zeta_dy):
    zeta_tx, zeta_ty = zeta_project(zeta_lon, zeta_lat, zeta_box)
    zeta_cx = zeta_tx + zeta_dx
    zeta_cy = zeta_ty + zeta_dy
    zeta_moved = zeta_dx != 0 or zeta_dy != 0
    if zeta_moved:
        zeta_draw.line([zeta_tx, zeta_ty, zeta_cx, zeta_cy], fill=zeta_fill, width=1)
        zeta_draw.ellipse([zeta_tx - 3, zeta_ty - 3, zeta_tx + 3, zeta_ty + 3], fill=zeta_fill)
    zeta_pin_r = 11
    zeta_draw.ellipse([zeta_cx - zeta_pin_r, zeta_cy - zeta_pin_r, zeta_cx + zeta_pin_r, zeta_cy + zeta_pin_r],
                      fill=zeta_fill, outline=(255, 255, 255), width=2)
    zeta_text = str(zeta_num)
    zeta_tw = zeta_draw.textlength(zeta_text, font=zeta_pin_font)
    zeta_draw.text((zeta_cx - zeta_tw / 2, zeta_cy - 8), zeta_text,
                   fill=(255, 255, 255), font=zeta_pin_font)
    return (zeta_cx, zeta_cy)


zeta_pin_font = None


def zeta_set_pin_font(zeta_font):
    global zeta_pin_font
    zeta_pin_font = zeta_font
    return zeta_font
