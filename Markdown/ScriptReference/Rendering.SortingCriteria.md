---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SortingCriteria.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SortingCriteria.html"
source_sha256: 096d52320130b31a84a7a27ff99de2ef9dedf147275887fe40aae45c83e991b5
---

# SortingCriteria

enumeration

## Declaration

```csharp

```

### Description

How to sort objects during rendering.

Control the way Unity sorts objects before drawing them by using and combining these flags.  
  
The basic flags are:

- [SortingLayer](Rendering.SortingCriteria.SortingLayer.md),
- [RenderQueue](Rendering.SortingCriteria.RenderQueue.md),
- [BackToFront](Rendering.SortingCriteria.BackToFront.md),
- [QuantizedFrontToBack](Rendering.SortingCriteria.QuantizedFrontToBack.md),
- [OptimizeStateChanges](Rendering.SortingCriteria.OptimizeStateChanges.md),
- [CanvasOrder](Rendering.SortingCriteria.CanvasOrder.md).

Multiple flags, when combined, are applied in the above order.  
  
Some commonly-used sorting combinations are provided for convenience. Use [CommonOpaque](Rendering.SortingCriteria.CommonOpaque.md) for opaque objects. This combination of flags includes optimization for reducing draw state changes and draws roughly front-to-back to reduce drawing over the same pixels many times. Use [CommonTransparent](Rendering.SortingCriteria.CommonTransparent.md) for transparent objects, which need to be sorted from back to front before being drawn for them all to be visible.  
  
Additional resources: DrawingSettings.sorting, ScriptableRenderContext.DrawRenderers.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.SortingCriteria.None.md) | Do not sort objects. |
| [SortingLayer](Rendering.SortingCriteria.SortingLayer.md) | Sort by renderer sorting layer. |
| [RenderQueue](Rendering.SortingCriteria.RenderQueue.md) | Sort by material render queue. |
| [BackToFront](Rendering.SortingCriteria.BackToFront.md) | Sort objects back to front. |
| [QuantizedFrontToBack](Rendering.SortingCriteria.QuantizedFrontToBack.md) | Sort objects in rough front-to-back buckets. |
| [OptimizeStateChanges](Rendering.SortingCriteria.OptimizeStateChanges.md) | Sort objects to reduce draw state changes. |
| [CanvasOrder](Rendering.SortingCriteria.CanvasOrder.md) | Sort renderers taking canvas order into account. |
| [RendererPriority](Rendering.SortingCriteria.RendererPriority.md) | Sorts objects by renderer priority. |
| [CommonOpaque](Rendering.SortingCriteria.CommonOpaque.md) | Typical sorting for opaque objects. |
| [CommonTransparent](Rendering.SortingCriteria.CommonTransparent.md) | Typical sorting for transparencies. |
