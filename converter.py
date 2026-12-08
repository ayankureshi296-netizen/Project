import csv
import json
import os
import xml.etree.ElementTree as ET


# 1. JSON to CSV
def json_to_csv(json_file, csv_file):
  try:
    with open(json_file, "r", encoding="utf-8") as f:
      data = json.load(f)
    if not data:
      print("❌ JSON file khali hai!")
      return

    headers = data[0].keys()
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
      writer = csv.DictWriter(f, fieldnames=headers)
      writer.writeheader()
      writer.writerows(data)
    print(f"✔ Success! {csv_file} ban gayi.")
  except Exception as e:
    print(f"❌ Error: {e}")


# 2. CSV to JSON
def csv_to_json(csv_file, json_file):
  try:
    with open(csv_file, "r", encoding="utf-8") as f:
      reader = csv.DictReader(f)
      data = list(reader)

    with open(json_file, "w", encoding="utf-8") as f:
      json.dump(data, f, indent=2)
    print(f"✔ Success! {json_file} ban gayi.")
  except Exception as e:
    print(f"❌ Error: {e}")


# 3. JSON to XML
def json_to_xml(json_file, xml_file):
  try:
    with open(json_file, "r", encoding="utf-8") as f:
      data = json.load(f)

    root = ET.Element("records")
    for item in data:
      record = ET.SubElement(root, "record")
      for key, value in item.items():
        child = ET.SubElement(record, str(key))
        child.text = str(value)

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(xml_file, encoding="utf-8", xml_declaration=True)
    print(f"✔ Success! {xml_file} ban gayi.")
  except Exception as e:
    print(f"❌ Error: {e}")


# Main Interactive Menu
def main():
  while True:
    print("\n=====================================")
    print(" 🔄 CSV ⇄ JSON ⇄ XML FILE CONVERTER ")
    print("=====================================")
    print("1. JSON ko CSV mein badlein")
    print("2. CSV ko JSON mein badlein")
    print("3. JSON ko XML mein badlein")
    print("4. Exit (Bahar niklein)")
    print("=====================================")

    choice = input("Apna option chunein (1-4): ").strip()

    if choice == "1":
      infile = input("Input JSON file ka naam (e.g. data.json): ").strip()
      outfile = input("Output CSV file ka naam (e.g. output.csv): ").strip()
      if os.path.exists(infile):
        json_to_csv(infile, outfile)
      else:
        print("❌ File nahi mili! Naam check karein.")

    elif choice == "2":
      infile = input("Input CSV file ka naam (e.g. output.csv): ").strip()
      outfile = input("Output JSON file ka naam (e.g. from_csv.json): ").strip()
      if os.path.exists(infile):
        csv_to_json(infile, outfile)
      else:
        print("❌ File nahi mili! Naam check karein.")

    elif choice == "3":
      infile = input("Input JSON file ka naam (e.g. data.json): ").strip()
      outfile = input("Output XML file ka naam (e.g. output.xml): ").strip()
      if os.path.exists(infile):
        json_to_xml(infile, outfile)
      else:
        print("❌ File nahi mili! Naam check karein.")

    elif choice == "4":
      print("\nShukriya! Converter band ho raha hai. 👋")
      break

    else:
      print("❌ Galat choice! Kripya 1 se 4 ke beech chunein.")


if __name__ == "__main__":
  main()