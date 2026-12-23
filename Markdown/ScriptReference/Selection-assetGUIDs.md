---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-assetGUIDs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-assetGUIDs.html"
source_sha256: b50ecaf72d9b0789b3df24a9f2c4532c885274fe2dec280b1b752d3f94c1431f
---

# [Selection](Selection.md).assetGUIDs

## Declaration

```csharp
public static string[] assetGUIDs;
```

### Description

Returns the guids of the selected assets.

When working with asset selection it is recommended to use this property since it also handles if folders were selected in the first column in the Project Browser (in Two Column Mode).
