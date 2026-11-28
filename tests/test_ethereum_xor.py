import json
import unittest
from pathlib import Path


CATALOGS = Path(__file__).resolve().parents[1] / "chains"
# Ethereum Hashi bridge _sidechainTokens for the native SORA v2 XOR asset.
XOR_CONTRACT = "0x1D03EbBd6bE00B805702dDe42313dcF44aC1a6Eb"


class EthereumXorTests(unittest.TestCase):
    def test_production_catalogs(self):
        catalogs = sorted(CATALOGS.glob("v[0-9]*/chains.json"))
        self.assertTrue(catalogs, "No production catalogs found")
        for catalog in catalogs:
            with self.subTest(catalog=catalog.parent.name):
                chains = json.loads(catalog.read_text(encoding="utf-8"))
                xor_assets = [
                    asset
                    for chain in chains if str(chain.get("chainId")) == "1"
                    for asset in chain["assets"] if asset["symbol"].upper() == "XOR"
                ]
                # v4 was the first catalog to include Ethereum XOR.
                if not xor_assets and int(catalog.parent.name[1:]) < 4:
                    continue
                self.assertEqual(
                    [(a["id"], a["ethereumType"], a["precision"]) for a in xor_assets],
                    [(XOR_CONTRACT, "erc20", 18)],
                )


if __name__ == "__main__":
    unittest.main()
