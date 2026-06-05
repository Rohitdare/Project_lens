import os
from typing import List, Set

class FrameworkDetector:
    FRAMEWORK_INDICATORS = {
        'FastAPI': ['main.py', 'fastapi', 'app = FastAPI('],
        'Django': ['manage.py', 'settings.py', 'wsgi.py'],
        'Flask': ['flask', 'app = Flask('],
        'React': ['package.json', 'react', 'react-dom'],
        'Vue': ['package.json', 'vue', 'vue-router'],
        'Next.js': ['next.config.js', 'next.config.mjs', 'next'],
        'Angular': ['angular.json', '@angular/core'],
        'Express': ['package.json', 'express'],
        'Svelte': ['svelte.config.js', 'svelte']
    }

    def detect_frameworks(self, file_paths: List[str], file_contents: List[str] = None) -> List[str]:
        """Detect framework presence based on filenames and contents."""
        detected = set()
        file_basenames = {os.path.basename(p) for p in file_paths}

        for framework, indicators in self.FRAMEWORK_INDICATORS.items():
            for indicator in indicators:
                # Check for file matching
                if indicator in file_basenames:
                    detected.add(framework)
                    break
                
                # Check contents if content list is provided
                if file_contents:
                    for content in file_contents:
                        if indicator in content:
                            detected.add(framework)
                            break
                    if framework in detected:
                        break

        return list(detected)
