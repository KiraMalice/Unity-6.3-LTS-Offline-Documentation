---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelInputConfiguration-interactionLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelInputConfiguration-interactionLayers.html"
source_sha256: ffad69d86a6adff68b2d50a3dc48e3b85ddc4923d24a68eb44cd3bf7efa5c15f
---

# [PanelInputConfiguration](UIElements.PanelInputConfiguration.md).interactionLayers

## Declaration

```csharp
public LayerMask interactionLayers;
```

### Description

The Physics layers considered when casting world-space rays to determine the target of pointer events.
Any UnityEngine.UIElements.UIDocument with one or more Collider on the Interaction Layers,
or with GameObject children with colliders on the Interaction Layers,
sends pointer events corresponding to the input rays to its panel.
Other Colliders on those layers block panel events.

All layers except the Ignore Raycasts layer are enabled by default.  
  
If World Space input is disabled, this property has no effect.
