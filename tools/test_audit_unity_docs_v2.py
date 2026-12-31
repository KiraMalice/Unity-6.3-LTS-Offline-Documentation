import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit_unity_docs_v2 import document,canonical,compare

def diff(html,md):
    return compare(canonical(document(html)),canonical(document(md,markdown=True)))

class AuditV2Tests(unittest.TestCase):
    def test_identical(self):
        self.assertFalse(diff('<main><p>Hello world.</p></main>','Hello world.'))
    def test_markdown_list_marker(self):
        self.assertFalse(diff('<main><ul><li>Skybox: Disabled.</li></ul></main>','- Skybox: Disabled.'))
    def test_navigation_excluded(self):
        self.assertFalse(diff('<main><nav>Navigation</nav><p>Actual text</p></main>','Actual text'))
    def test_missing_paragraph(self):
        self.assertIn('prose',diff('<main><p>First.</p><p>Second.</p></main>','First.'))
    def test_generic_signature_preserved(self):
        self.assertIn('prose',diff('<main><p>QueryEngine&lt;T0&gt;.AddFilter</p></main>','QueryEngine.AddFilter'))
    def test_code_change(self):
        self.assertIn('code',diff('<main><pre>int x = 1;</pre></main>','```csharp\nint x = 2;\n```'))
    def test_table_cell_change(self):
        self.assertIn('tables',diff('<main><table><tr><td>value</td></tr></table></main>','| value2 |\n| --- |'))
    def test_missing_root_is_uncertain(self):
        with self.assertRaises(ValueError):
            document('<html><body><nav>Only nav</nav></body></html>')
if __name__=='__main__':
    unittest.main()
