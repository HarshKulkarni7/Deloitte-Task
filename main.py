import json
import unittest
from datetime import datetime, timezone

with open("data-1.json", "r") as f:
    jsonData1 = json.load(f)

with open("data-2.json", "r") as f:
    jsonData2 = json.load(f)

with open("data-result.json", "r") as f:
    jsonExpectedResult = json.load(f)


def convertFromFormat1(jsonObject):
    # IMPLEMENT: Conversion From Type 1
    return {
        "deviceID": jsonObject["DeviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": int(jsonObject["timestamp"]),
        "location" : jsonObject["location"],
        "operationStatus":jsonObject["operationStatus"],
        "temp":jsonObject["temp"]
    }

def convertFromFormat2(jsonObject):
    # IMPLEMENT: Conversion From Type 2
    iso_time = jsonObject["timestamp"]
    dt = datetime.fromisoformat(iso_time.replace("Z","+00:00"))
    millis = int(dt.timestamp() * 1000)

    location = "/".join([
        jsonObject["country"],
        jsonObject["city"],
        jsonObject["area"],
        jsonObject["factory"],
        jsonObject["section"]
    ])

    return {
        "deviceID":jsonObject["device"]["id"],
        "deviceType":jsonObject["device"]["type"],
        "timestamp":millis,
        "location":location,
        "operationStatus":jsonObject["data"]["status"],
        "temp":jsonObject["data"]["temperature"]
    }

def main(jsonObject):
    if jsonObject.get("device") is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)


class TestSolution(unittest.TestCase):

    def test_dataType1(self):
        self.assertEqual(main(jsonData1), jsonExpectedResult)

    def test_dataType2(self):
        self.assertEqual(main(jsonData2), jsonExpectedResult)


if __name__ == "__main__":
    unittest.main()