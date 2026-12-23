---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RasterState-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RasterState-ctor.html"
source_sha256: 19928b7910923e0bbcf9acaa2441af9649b9acb91d29780e13a08890916cf827
---

# RasterState Constructor

## Declaration

```csharp
public RasterState(Rendering.CullMode cullingMode,
int offsetUnits,
float offsetFactor,
bool depthClip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cullingMode | Controls which sides of polygons should be culled (not drawn). |
| offsetUnits | Scales the minimum resolvable depth buffer value in the GPU's depth bias setting. |
| offsetFactor | Scales the maximum Z slope in the GPU's depth bias setting. |

### Description

Creates a new raster state with the given values.
