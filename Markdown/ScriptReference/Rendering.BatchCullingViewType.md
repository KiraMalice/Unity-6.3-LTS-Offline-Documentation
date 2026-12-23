---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingViewType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingViewType.html"
source_sha256: 2839917d655e724ac6d6e56240ad67210c5eabc4145a31da75131910f6d30579
---

# BatchCullingViewType

enumeration

## Declaration

```csharp

```

### Description

The type of an object that is requesting culling.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](Rendering.BatchCullingViewType.Unknown.md) | The type of the object that is requesting culling is unknown. |
| [Camera](Rendering.BatchCullingViewType.Camera.md) | A Camera is requesting culling. |
| [Light](Rendering.BatchCullingViewType.Light.md) | A shadow-casting Light is requesting culling. |
| [Picking](Rendering.BatchCullingViewType.Picking.md) | The Scene view is requesting culling so that it can render object picking data. Unity calls the OnPerformCulling() with this enum value when a user clicks in the Scene view. |
| [SelectionOutline](Rendering.BatchCullingViewType.SelectionOutline.md) | The Scene view is requesting culling so that it can render the selection outline of the objects currently picked. Unity calls the OnPerformCulling() with this enum value when rendering the selection outline. |
| [Filtering](Rendering.BatchCullingViewType.Filtering.md) | The Scene view is requesting culling so that it can render filtered objects. Unity calls the OnPerformCulling() with this enum value when a user writes a search query in the Hierarchy window. |
