import xml.etree.ElementTree as ET

xml_string = """<?xml version='1.0' encoding='utf-8'?>
<data>
    <metadata>
        <data_id>sa_dataset</data_id>
        <parent />
        <version_major>2</version_major>
        <xml_sid />
        <description>Anotacny nastroj v1.4.1</description>
    </metadata>
</data>"""

tree = ET.fromstring(xml_string)
images = ET.SubElement(tree, "images")

def add_image(chunks: list[str]):
    image = ET.SubElement(images, "image")

    ET.SubElement(image, "src").text = chunks[0]

    BBs = ET.SubElement(image, "boundingboxes")
    BB = ET.SubElement(BBs, "boundingbox")
    ET.SubElement(BB, "x_left_top").text = str(int(float(chunks[1])))
    ET.SubElement(BB, "y_left_top").text = str(int(float(chunks[2])))
    ET.SubElement(BB, "width").text = str(int(float(chunks[3])))
    ET.SubElement(BB, "height").text = str(int(float(chunks[4])))

    cn = ET.SubElement(BB, "class_name")
    ET.SubElement(cn, "project_id").text = "ball"
    ET.SubElement(cn, "track_id").text = "1"
    return

with open("bbox.csv", encoding="utf-8") as file:
    dummy = file.readline()

    for line in file:
        chunks = line.strip().split(",")
        add_image(chunks)

ET.indent(tree, space="    ")
root = ET.ElementTree(tree)
root.write("output.xml", encoding="utf-8", xml_declaration=True)