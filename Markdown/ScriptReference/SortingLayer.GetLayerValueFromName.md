---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SortingLayer.GetLayerValueFromName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SortingLayer.GetLayerValueFromName.html"
source_sha256: 37b52b9e99f69fede30ecc55e36a6ab56f9011214e5e51a931c2518fd2d32132
---

# [SortingLayer](SortingLayer.md).GetLayerValueFromName

## Declaration

```csharp
public static int GetLayerValueFromName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The unique value of the sorting layer as returned by any renderer's sortingLayerID property. |

### Returns

**int**
The final sorting value of the layer relative to other layers.

### Description

Returns the final sorting layer value. Additional resources: [GetLayerValueFromID](SortingLayer.GetLayerValueFromID.md).
