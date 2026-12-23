---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SetDetailResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SetDetailResolution.html"
source_sha256: 446f9f83cc41cc43aa14fea0c9b48b395e6a0554637af13ca604b3274a5d2a3f
---

# [TerrainData](TerrainData.md).SetDetailResolution

## Declaration

```csharp
public void SetDetailResolution(int detailResolution,
int resolutionPerPatch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| detailResolution | Specifies the number of pixels in the detail resolution map. A larger detailResolution, leads to more accurate detail object painting. |
| resolutionPerPatch | Specifies the size in pixels of each individually rendered detail patch. A larger number reduces draw calls, but might increase triangle count since detail patches are culled on a per batch basis. A recommended value is 16. If you use a very large detail object distance and your grass is very sparse, it makes sense to increase the value. |

### Description

Sets the resolution of the detail map.
