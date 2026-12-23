---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetTreeInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetTreeInstance.html"
source_sha256: bd4aab1a05ae823abd233ab913d1865b6d65d7357317a9ebade944c1652c79a6
---

# [TerrainData](TerrainData.md).GetTreeInstance

## Declaration

```csharp
public TreeInstance GetTreeInstance(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the tree instance. |

### Description

Gets the tree instance at the specified index. It is used as a faster version of [treeInstances](TerrainData-treeInstances.md)[index] as this function doesn't create the entire tree instances array.
