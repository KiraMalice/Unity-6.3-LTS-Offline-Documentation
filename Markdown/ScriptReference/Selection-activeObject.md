---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-activeObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-activeObject.html"
source_sha256: 6f51b7c1df9a0839301299d8791d5c849dd903f11bbea695d6f7ce6fdb99b82b
---

# [Selection](Selection.md).activeObject

## Declaration

```csharp
public static Object activeObject;
```

### Description

Returns the actual object selection. Includes Prefabs, non-modifiable objects.

When working with objects that are primarily in a Scene, it is strongly recommended to use [Selection.activeTransform](Selection-activeTransform.md) instead.
