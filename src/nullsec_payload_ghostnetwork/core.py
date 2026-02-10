"""GhostNetwork Engine"""
import json

class GhostNetworkFinder:
    def analyze_probe_responses(self,probe_responses):
        """Find hidden networks from probe responses"""
        hidden=[]
        for resp in probe_responses:
            if not resp.get("ssid") or resp["ssid"]=="":
                hidden.append({"bssid":resp.get("bssid","Unknown"),"channel":resp.get("channel",0),
                               "signal":resp.get("signal",0),"encryption":resp.get("encryption","Unknown")})
        return {"hidden_networks":hidden,"count":len(hidden)}
    
    def reveal_ssid(self,probe_requests,bssid):
        """Match probe requests to reveal hidden SSID"""
        for req in probe_requests:
            if req.get("bssid")==bssid and req.get("ssid"):
                return {"bssid":bssid,"revealed_ssid":req["ssid"],"method":"probe_request_match"}
        return {"bssid":bssid,"revealed_ssid":None,"method":"no_match_found"}
    
    def assess_hidden_network(self):
        return {"security":"Hiding SSID provides minimal security","reason":"SSIDs are revealed in probe requests",
                "recommendation":"Use strong WPA2/WPA3 encryption instead of relying on SSID hiding"}
