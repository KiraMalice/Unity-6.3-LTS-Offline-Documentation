---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsLayers.GetLayerOrdinal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsLayers.GetLayerOrdinal.html"
source_sha256: 4be1c0bef5dbbedeea5f1812509475e7bafff1465c02e590c0de35cfc14f4dee
---

# [PhysicsLayers](LowLevelPhysics2D.PhysicsLayers.md).GetLayerOrdinal

## Declaration

```csharp
public static int GetLayerOrdinal(string layerName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerName | The layer name (case sensitive) to find the layer ordinal for. |

### Returns

**int**
The layer ordinal associated with the specified layer name or, if not found, [PhysicsLayers.InvalidLayerOrdinal](LowLevelPhysics2D.PhysicsLayers.InvalidLayerOrdinal.md) will be returned in which case a console warning will also be produced.

### Description

Get a layer ordinal (index) for the specified layer name. This is not a 32-bit mask but simply the layer ordinal (index) associated with the specified layer name.

When the full layers are active and more than one layer has the same name, only the lowest-numbered layer with that name is found, so the ordinal of any other layer with that name is never returned.
