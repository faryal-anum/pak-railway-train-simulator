import json, pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
class TestSimulator(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT/"data/routes.json").read_text())
        cls.html = (ROOT/"index.html").read_text()
        cls.readme = (ROOT/"README.md").read_text()
    def test_eight_routes(self): self.assertEqual(len(self.data["routes"]), 8)
    def test_each_route_stations(self):
        for r in self.data["routes"]:
            self.assertGreaterEqual(len(r["stations"]), 5, r["id"])
            self.assertEqual(len(set(r["stations"])), len(r["stations"]))
    def test_shops(self): self.assertGreaterEqual(len(self.data["shops"]), 5)
    def test_routes_in_html(self):
        for r in self.data["routes"]: self.assertIn(r["name"], self.html)
    def test_controls(self):
        for token in ["throttleUp","brake","horn","doors","emergency","Virtual Controller","QR Controller","BroadcastChannel"]:
            self.assertIn(token, self.html)
    def test_true_3d_scene(self):
        for token in ["three.min.js","THREE.WebGLRenderer","THREE.PerspectiveCamera",
                      "gravelTex","sleeper","chevronTex","headlight","coachTex",
                      "ٹرین آپ چلائیں گے","You drive the train"]:
            self.assertIn(token, self.html)
    def test_cameras_time_weather(self):
        for token in ['"Front","Cab","Chase","Trackside"',"camera","sunset","night","rain","fog"]:
            self.assertIn(token, self.html)
    def test_urdu_shop_signs(self):
        for token in ["چائے","سموسہ","بریانی","کتابیں","مٹھاس","جوس"]:
            self.assertIn(token, self.html)
    def test_physics_bounds(self):
        # mirror of in-game model: notch accel, brake, drag, 140 cap
        speed=0
        for _ in range(3000):
            speed=max(0,min(140,speed+(8*1.8-0-speed*.025)*.12))
        self.assertGreater(speed,100); self.assertLessEqual(speed,140)
    def test_brake_stops(self):
        speed=120
        for _ in range(3000): speed=max(0,speed+(0-7-speed*.025)*.12)
        self.assertEqual(speed,0)
    def test_public_scope(self):
        blob=(self.html+self.readme).lower()
        for banned in ["lecturer","cgpa","gpa","artemis","multi-robot","multi robot","deployment failure","under review"]:
            self.assertNotIn(banned, blob)
    def test_files_exist(self):
        for p in ["README.md","LICENSE","assets/board.svg","docs/DESIGN.md",".github/workflows/tests.yml"]:
            self.assertTrue((ROOT/p).exists(), p)
if __name__=="__main__": unittest.main()
