---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SetTreeInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SetTreeInstance.html"
source_sha256: bec317dd047cabc4d1322fb12eba586e7966e2b23d00a32c26b6c8d8a4829811
---

# [TerrainData](TerrainData.md).SetTreeInstance

## Declaration

```csharp
public void SetTreeInstance(int index,
TreeInstance instance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the tree instance. |
| instance | The new TreeInstance value. |

### Description

Sets the tree instance with new parameters at the specified index. However, you cannot change [TreeInstance.prototypeIndex](TreeInstance-prototypeIndex.md) and [TreeInstance.position](TreeInstance-position.md). If you change them, the method throws an ArgumentException.
