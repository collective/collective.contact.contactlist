"""Robot suites of tests/robot, run with the layer of their file name."""

from ..testing import ACCEPTANCE
from ..testing import ADDONS_ACCEPTANCE
from plone.testing import layered

import os
import robotsuite
import unittest

# suites that need collective.contact.facetednav and collective.excelexport
SUITE_LAYERS = {
    "test_excelexport.robot": ADDONS_ACCEPTANCE,
    "test_facetednav.robot": ADDONS_ACCEPTANCE,
}


def test_suite():
    suite = unittest.TestSuite()
    robot_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot")
    for name in sorted(os.listdir(robot_dir)):
        if name.startswith("test_") and name.endswith(".robot"):
            tests = robotsuite.RobotTestSuite(os.path.join("robot", name))
            suite.addTests([layered(tests, layer=SUITE_LAYERS.get(name, ACCEPTANCE))])
    return suite
