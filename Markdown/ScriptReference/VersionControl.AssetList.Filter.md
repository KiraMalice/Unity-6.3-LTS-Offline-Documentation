---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.AssetList.Filter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.AssetList.Filter.html"
source_sha256: 9b15ffb80432bd75cdb8da6d2a967a42df7cad9167cad53b8405b1d6a1753f78
---

# [AssetList](VersionControl.AssetList.md).Filter

## Declaration

```csharp
public VersionControl.AssetList Filter(bool includeFolder,
params States[] states);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includeFolder | Whether or not folders should be included. |
| states | Which states to filter by. |

### Description

Based on the current list and the states a new list is returned which only contains the assets with the requested states.
