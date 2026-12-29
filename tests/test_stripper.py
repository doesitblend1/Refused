import copy
import unittest

from refused.stripper import strip_json


class StripTests(unittest.TestCase):
    def test_preserves_subtitle_codec_and_delivery(self):
        streams = [
            {"Type": "Video", "Codec": "hevc", "Width": 3840},
            {"Type": "Audio", "Codec": "aac"},
            {"Type": "Subtitle", "Codec": "srt", "DeliveryMethod": "External",
             "DeliveryUrl": "/example.vtt", "IsExternal": True},
            {"type": "subtitle", "codec": "ass", "IsExternal": False},
        ]
        subtitles = copy.deepcopy(streams[2:])
        body = {"MediaSources": [{"MediaStreams": streams}]}
        result = strip_json(body, frozenset({"codec", "width", "deliveryurl"}))
        self.assertEqual(streams[2:], subtitles)
        self.assertEqual(streams[:2], [{"Type": "Video"}, {"Type": "Audio"}])
        self.assertEqual(result, (2, 3))

    def test_missing_type_keeps_existing_behavior(self):
        body = {"mediastreams": [None, {"Codec": "aac"}, {"Type": None}]}
        self.assertEqual(strip_json(body, frozenset({"codec"})), (2, 1))
        self.assertEqual(body["mediastreams"], [None, {}, {"Type": None}])
