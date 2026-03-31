import math

# -----------------------------
# YOUR ICON LINKS (WORKING)
# -----------------------------
RAIN_ICON = "https://i.imgur.com/iv0VM6q.png"
LOW_ICON = "https://i.imgur.com/GkfrySi.png"


# -----------------------------
# 1. Bezier Curve
# -----------------------------
def bezier_curve(start, control, end, steps=30):
    points = []
    for i in range(steps + 1):
        t = i / steps
        lon = (1 - t)**2 * start[0] + 2*(1 - t)*t * control[0] + t**2 * end[0]
        lat = (1 - t)**2 * start[1] + 2*(1 - t)*t * control[1] + t**2 * end[1]
        points.append((lon, lat))
    return points


# -----------------------------
# 2. Arrow Line
# -----------------------------
def create_linestring(points, color, width=6):
    coords = " ".join([f"{lon},{lat},0" for lon, lat in points])

    return f"""
    <Placemark>
        <Style>
            <LineStyle>
                <color>{color}</color>
                <width>{width}</width>
            </LineStyle>
        </Style>
        <LineString>
            <tessellate>1</tessellate>
            <coordinates>{coords}</coordinates>
        </LineString>
    </Placemark>
    """


# -----------------------------
# 3. Arrowhead (no outline)
# -----------------------------
def create_arrowhead(p1, p2, color, size=2.5):
    angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])

    left = (
        p2[0] - size * math.cos(angle - math.pi / 6),
        p2[1] - size * math.sin(angle - math.pi / 6)
    )
    right = (
        p2[0] - size * math.cos(angle + math.pi / 6),
        p2[1] - size * math.sin(angle + math.pi / 6)
    )

    return f"""
    <Placemark>
        <Style>
            <LineStyle><width>0</width></LineStyle>
            <PolyStyle>
                <color>{color}</color>
                <outline>0</outline>
            </PolyStyle>
        </Style>
        <Polygon>
            <outerBoundaryIs>
                <LinearRing>
                    <coordinates>
                        {p2[0]},{p2[1]},0
                        {left[0]},{left[1]},0
                        {right[0]},{right[1]},0
                        {p2[0]},{p2[1]},0
                    </coordinates>
                </LinearRing>
            </outerBoundaryIs>
        </Polygon>
    </Placemark>
    """


# -----------------------------
# 4. Arrow Segment
# -----------------------------
def generate_arrow(start, end, curvature, color):
    cx = (start[0] + end[0]) / 2
    cy = (start[1] + end[1]) / 2 + curvature

    curve = bezier_curve(start, (cx, cy), end)

    return create_linestring(curve, color) + create_arrowhead(curve[-2], curve[-1], color)


# -----------------------------
# 5. ICON FUNCTION
# -----------------------------
def create_icon(lon, lat, icon, scale=2.0):
    return f"""
    <Placemark>
        <Style>
            <IconStyle>
                <scale>{scale}</scale>
                <Icon>
                    <href>{icon}</href>
                </Icon>
            </IconStyle>
        </Style>
        <Point>
            <coordinates>{lon},{lat},0</coordinates>
        </Point>
    </Placemark>
    """


# -----------------------------
# 6. MONSOON SYSTEM
# -----------------------------
def monsoon():
    kml = ""

    # Arabian Sea branch
    kml += generate_arrow((60, 10), (75, 20), 5, "ff00a5ff")
    kml += generate_arrow((65, 5), (78, 18), 4, "ff0000ff")

    # Bay of Bengal branch
    kml += generate_arrow((95, 10), (80, 20), 5, "ffff0000")

    # SE Asia flow
    kml += generate_arrow((100, 5), (85, 18), 3, "ffffff00")

    # Low pressure over India
    kml += create_icon(80, 25, LOW_ICON, scale=2.5)

    # Rain clouds
    rain_points = [
        (78,20), (80,22), (77,18),
        (75,23), (82,19), (79,25)
    ]

    for lon, lat in rain_points:
        kml += create_icon(lon, lat, RAIN_ICON, scale=1.5)

    return kml


# -----------------------------
# 7. Wrap KML
# -----------------------------
def wrap_kml(content):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
<Document>
<name>Indian Monsoon Visualization</name>
{content}
</Document>
</kml>
"""


# -----------------------------
# 8. Main
# -----------------------------
def main():
    kml = monsoon()
    final = wrap_kml(kml)

    with open("monsoon_final.kml", "w") as f:
        f.write(final)

    print("monsoon_final.kml generated successfully!")


if __name__ == "__main__":
    main()