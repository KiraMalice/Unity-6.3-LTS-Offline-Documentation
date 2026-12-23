---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RuntimePanelUtils.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RuntimePanelUtils.html"
source_sha256: f5377b49adc3058b6041bd31455047a19aa7088631b81372577f32a7dc75f627
---

# RuntimePanelUtils

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

A collection of static methods that provide simple World, Screen, and Panel coordinate transformations.

### Static Methods

| Method | Description |
| --- | --- |
| [CameraTransformWorldToPanel](UIElements.RuntimePanelUtils.CameraTransformWorldToPanel.md) | Transforms a world absolute position to its equivalent local coordinate on given panel, using provided camera for internal WorldToScreen transformation. |
| [CameraTransformWorldToPanelRect](UIElements.RuntimePanelUtils.CameraTransformWorldToPanelRect.md) | Transforms a world position and size (in world units) to their equivalent local position and size on given panel, using provided camera for internal WorldToScreen transformation. |
| [ResetDynamicAtlas](UIElements.RuntimePanelUtils.ResetDynamicAtlas.md) | Resets the dynamic atlas of the panel. |
| [ResetRenderer](UIElements.RuntimePanelUtils.ResetRenderer.md) | Resets the renderer of the panel. Releases all meshes, rendering commands, and pools owned by the renderer. |
| [ScreenToPanel](UIElements.RuntimePanelUtils.ScreenToPanel.md) | Transforms a screen absolute position to its equivalent local coordinate on given panel. |
| [SetTextureDirty](UIElements.RuntimePanelUtils.SetTextureDirty.md) | Notifies the dynamic atlas of the panel that the content of the provided texture has changed. If the dynamic atlas contains the texture, it will update it. |
