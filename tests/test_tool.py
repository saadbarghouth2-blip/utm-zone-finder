# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
import json,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
from utm_zone_finder import core
ROOT=Path(__file__).resolve().parents[1]

class CoreTests(unittest.TestCase):
    def test_boundaries_and_hemisphere(self):
        self.assertEqual(core.zone(-180,0)['zone'],1);self.assertEqual(core.zone(180,0)['zone'],60);self.assertEqual(core.zone(3,-1)['epsg'],32731)
    def test_special_zones_and_polar_rejection(self):
        self.assertEqual(core.zone(6,60)['zone'],32);self.assertEqual(core.zone(15,76)['zone'],33)
        with self.assertRaises(ValueError):core.zone(0,89)

class CLITests(unittest.TestCase):
    def test_help(self):
        result=subprocess.run([sys.executable,"-m",'utm_zone_finder',"--help"],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn("--output",result.stdout)

    def test_documented_example(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory=Path(temporary)
            for item in (ROOT/"examples").iterdir():
                if item.is_file():shutil.copy2(item,directory/item.name)
                else:shutil.copytree(item,directory/item.name)
            arguments=['coordinates.json', '--output', 'zones.json']
            result=subprocess.run([sys.executable,"-m",'utm_zone_finder',*arguments],cwd=directory,capture_output=True,text=True,env={**__import__("os").environ,"PYTHONPATH":str(ROOT)})
            self.assertEqual(result.returncode,0,result.stderr)
            output=directory/arguments[arguments.index("--output")+1]
            self.assertTrue(output.exists())
