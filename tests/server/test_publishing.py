"""Phase 12: what Amvera gets to know about the container (ADR-012)."""

import re

import pytest

from support import PROJECT

pytestmark = pytest.mark.phase(12)


def test_nfr_7_amvera_knows_the_port_and_the_folder_of_the_database():
    """docs/11, "The container". With a wrong port nobody can open the website. With a wrong folder
    the next deployment deletes the database.
    """
    text = (PROJECT / "amvera.yaml").read_text()
    settings = dict(re.findall(r"^  (\w+): (\S+)$", text, re.MULTILINE))
    port = re.search(r"--port (\d+)", (PROJECT / "start.sh").read_text())[1]
    assert settings["containerPort"] == port
    assert settings["persistenceMount"] == "/data"
