---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BrokenPrefabAsset-isPrefabFileValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BrokenPrefabAsset-isPrefabFileValid.html"
source_sha256: 81fa29e3525144d47d1766bb6da12b11b8acc1f292f6504d433f3859d89b5e20
---

# [BrokenPrefabAsset](BrokenPrefabAsset.md).isPrefabFileValid

## Declaration

```csharp
public bool isPrefabFileValid;
```

### Description

Returns true if the content of the file is valid.

The content of a prefab file can be valid but still produce a BrokenPrefabAsset if it is a variant and the parent is missing or invalid.
