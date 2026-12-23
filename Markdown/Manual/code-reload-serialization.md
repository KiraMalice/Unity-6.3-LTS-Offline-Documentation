---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/code-reload-serialization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/code-reload-serialization.html"
source_sha256: 13024a673f64cad46f7f95d693997a98d06a7abce97636f65862403a7625bcf4
---

# Code reload and serialization

Understand when Unity reloads compiled code, and how it preserves the state of objects across a reload.

When you change a script, the Unity Editor reloads compiled code and rebuilds the state of the objects. Unity writes object states to a serialized form and restores it afterward. The same serialization rules determine which fields appear in the Inspector window and which values persist in assets and scenes.

| **Topic** | **Description** |
| --- | --- |
| **[Code and scene reload on entering Play mode](code-reloading-editor.md)** | Understand what Unity reloads on entering Play mode and how you can configure this behavior for faster development iteration times. |
| **[Script serialization](script-serialization.md)** | Details of how Unity transforms scripted data structures and object states into a serialized format for storage or reconstruction later on, and how this affects application performance. |

## Additional resources

- [Script compilation](script-compilation.md)
- [ScriptableObject data assets](class-ScriptableObject.md)
- [Text-based scene files](TextSceneFormat.md)
