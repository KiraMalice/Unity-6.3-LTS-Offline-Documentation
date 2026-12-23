---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DynamicGI.SetEmissive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DynamicGI.SetEmissive.html"
source_sha256: 4a6113943bc897e7d9feffde8fe2705fbbf0340b00eb2f8ddb0a47be96e42510
---

# [DynamicGI](DynamicGI.md).SetEmissive

## Declaration

```csharp
public static void SetEmissive(Renderer renderer,
Color color);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderer | The [Renderer](Renderer.md) that should get a new color. |
| color | The emissive [Color](Color.md). |

### Description

Allows to set an emissive color for a given renderer quickly, without the need to render the emissive input for the entire system.

Note that a subsequent [DynamicGI.UpdateMaterials](DynamicGI.UpdateMaterials.md) call on *any* renderer within the system will clear the effects of DynamicGI.SetEmissive.  
  
 Additional resources: [UpdateMaterials](DynamicGI.UpdateMaterials.md).
