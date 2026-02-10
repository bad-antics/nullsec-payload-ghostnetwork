import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_ghostnetwork.core import GhostNetworkFinder

class TestGhost(unittest.TestCase):
    def test_find_hidden(self):
        g=GhostNetworkFinder()
        r=g.analyze_probe_responses([{"ssid":"","bssid":"AA:BB:CC:DD:EE:FF","channel":6}])
        self.assertEqual(r["count"],1)
    def test_reveal(self):
        g=GhostNetworkFinder()
        r=g.reveal_ssid([{"bssid":"AA:BB:CC:DD:EE:FF","ssid":"SecretNet"}],"AA:BB:CC:DD:EE:FF")
        self.assertEqual(r["revealed_ssid"],"SecretNet")

if __name__=="__main__": unittest.main()
