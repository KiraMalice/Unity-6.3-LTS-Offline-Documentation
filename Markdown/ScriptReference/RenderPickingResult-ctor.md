---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingResult-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingResult-ctor.html"
source_sha256: 607897b78374534f9946500bd372ddae853f46f3d7f6ee5497b92d2d54492952
---

# RenderPickingResult Constructor

## Declaration

```csharp
public RenderPickingResult(int renderedPickingIndexCount,
HandleUtility.ResolvePickingCallback resolver);
```

## Declaration

```csharp
public RenderPickingResult(int renderedPickingIndexCount,
HandleUtility.ResolvePickingWithWorldPositionCallback resolver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderedPickingIndexCount | The number of picking indices used. |
| resolver | The callback to invoke for resolving a picking index to a GameObject reference. This callback can be provided either as a [ResolvePickingCallback](HandleUtility.ResolvePickingCallback.md) or a [ResolvePickingWithWorldPositionCallback](HandleUtility.ResolvePickingWithWorldPositionCallback.md) based on whether you need the information of the world space position or the depth value for where the picking occurred. |

### Description

Constructs a `RenderPickingResult` value.

Additional resources: [RenderPickingResult](RenderPickingResult.md).
