---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-referencedClips.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-referencedClips.html"
source_sha256: 1ede6f3dd11e90ddc2532e52364a71f0b8459a6c3240f3cf588519d6afce467d
---

# [ModelImporter](ModelImporter.md).referencedClips

## Declaration

```csharp
public string[] referencedClips;
```

### Description

Returns the matching referenced clip assets for this model.

Note: The returned array will only contain referenced clip assets for models being set to use legacy animation rigs, otherwise an empty array will be returned.
