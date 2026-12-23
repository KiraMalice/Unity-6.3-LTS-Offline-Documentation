---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-gameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-gameObjects.html"
source_sha256: 4c487c1a606852ab683a0c2e5e1c32c289bf52b159d7c3931a0025fffb7a7358
---

# [Selection](Selection.md).gameObjects

## Declaration

```csharp
public static GameObject[] gameObjects;
```

### Description

Returns the actual game object selection. Includes Prefabs, non-modifiable objects.

When working with objects that are primarily in a Scene, it is strongly recommended to use [Selection.transforms](Selection-transforms.md) instead.
