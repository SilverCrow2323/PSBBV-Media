import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "psbbv-node.json"
DOMAIN = "media"
NODE_ID = "factory.spdw.psbbv.media"
CROSS_DOMAIN_CAPABILITIES = ["network.source.connect"]
ALLOWED_PERMISSIONS = ["media.read","network.client","storage.private"]


def test_node_identity_and_vita_builtin_target():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["id"] == NODE_ID
    assert manifest["category"] == DOMAIN
    assert manifest["platforms"] == ["psvita"]
    assert manifest["runtime"]["kind"] == "builtin"


def test_capabilities_stay_inside_owned_domain():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    capabilities = manifest["capabilities"]
    assert len(capabilities) == len(set(capabilities))
    assert all(
        capability.startswith(DOMAIN + ".") or capability in CROSS_DOMAIN_CAPABILITIES
        for capability in capabilities
    )


def test_permissions_remain_within_the_reviewed_allowlist():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    permissions = manifest["permissions"]
    assert len(permissions) == len(set(permissions))
    assert set(permissions) <= set(ALLOWED_PERMISSIONS)
