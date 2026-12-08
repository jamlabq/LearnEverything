import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


class CourseExportTest(unittest.TestCase):
    def test_manifest_boundary_links_and_source_downloads(self):
        builder = Path(__file__).resolve().parents[1] / 'build_courses.py'
        self.assertTrue(builder.exists(), '课程发布器尚未实现')
        spec = importlib.util.spec_from_file_location('build_courses', builder)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'courses'
            material = source / 'materials'
            material.mkdir(parents=True)
            (material / 'README.md').write_text('# 起点\n\n[下一课](next.md#练习)\n')
            (material / 'next.md').write_text('# 练习\n\n完整正文。\n')
            (material / 'result.txt').write_text('5, -2\n')
            (material / 'private.md').write_text('不在发布清单中的内容')
            (source / 'manifest.json').write_text(json.dumps({'files': ['README.md', 'next.md', 'result.txt']}))
            output = root / 'site' / 'courses'
            module.build(source, output)
            html = (output / 'materials/README.html').read_text()
            self.assertIn('next.html#练习', html)
            self.assertIn('README.md', html)
            self.assertIn('完整正文', (output / 'materials/next.html').read_text())
            self.assertTrue((output / 'materials/result.txt').exists())
            self.assertFalse((output / 'materials/private.md').exists())
            (source / 'manifest.json').write_text(json.dumps({'files': ['../private.md']}))
            with self.assertRaises(ValueError):
                module.build(source, output)

            # A permitted-looking name cannot pull an unrelated local file in.
            (material / 'linked.md').symlink_to(material / 'private.md')
            (source / 'manifest.json').write_text(json.dumps({'files': ['linked.md']}))
            with self.assertRaises(ValueError):
                module.build(source, output)

            # Rebuilding removes stale published content removed from the manifest.
            (source / 'manifest.json').write_text(json.dumps({'files': ['README.md']}))
            module.build(source, output)
            self.assertFalse((output / 'materials/next.html').exists())


if __name__ == '__main__':
    unittest.main()
