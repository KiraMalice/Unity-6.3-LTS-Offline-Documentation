---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsLayers.GetLayerName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsLayers.GetLayerName.html"
source_sha256: e78e94e28cafdd7ac99c9165c2b0d9e282e47f34a54fc34a446a39d3b6227e45
---

# [PhysicsLayers](LowLevelPhysics2D.PhysicsLayers.md).GetLayerName

## Declaration

```csharp
public static string GetLayerName(int layerOrdinal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerOrdinal | The layer ordinal (index). When using the full layers this should be within the range [0, 63] however if not then the range must be [0, 31]. |

### Returns

**string**
The layer name. If no layer name is present then String.Empty is returned.

### Description

Get a layer name for the specified layer ordinal (index).
