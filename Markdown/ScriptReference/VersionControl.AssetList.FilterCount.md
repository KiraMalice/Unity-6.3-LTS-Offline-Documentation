---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.AssetList.FilterCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.AssetList.FilterCount.html"
source_sha256: dc51a7e88d32a595a9ab108920f08ebfc9983c53ff449849b0ffb74f5dbcce3c
---

# [AssetList](VersionControl.AssetList.md).FilterCount

## Declaration

```csharp
public int FilterCount(bool includeFolder,
params States[] states);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includeFolder | Whether or not to include folders. |
| states | Which states to include in the count. |

### Description

Count the list of assets by given a set of states.
