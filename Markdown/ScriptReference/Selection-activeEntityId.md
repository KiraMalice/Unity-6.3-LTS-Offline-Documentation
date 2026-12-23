---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-activeEntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-activeEntityId.html"
source_sha256: 53d1bff80e82f340300d4c277d15ea9d38550bcee5ab9d451a1b6f9e1bc8478b
---

# [Selection](Selection.md).activeEntityId

## Declaration

```csharp
public static EntityId activeEntityId;
```

### Description

Returns the entityId of the actual object selection. Includes Prefabs, non-modifiable objects.

When working with objects that are primarily in a Scene, it is strongly recommended to use [Selection.activeTransform](Selection-activeTransform.md) instead.
