---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.BuildReferenceMap.FilterToSubset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.BuildReferenceMap.FilterToSubset.html"
source_sha256: 758327dae648d7dc123051f631a567912bb2bdd050149376f79591f55521af2a
---

# [BuildReferenceMap](Build.Content.BuildReferenceMap.md).FilterToSubset

## Declaration

```csharp
public void FilterToSubset(ObjectIdentifier[] objectIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectIds | The set of desired objects. |

### Description

Filters this BuildReferenceMap instance to remove references to any objects that are not in the array of [ObjectIdentifier](Build.Content.ObjectIdentifier.md)s specified by `objectIds`.
