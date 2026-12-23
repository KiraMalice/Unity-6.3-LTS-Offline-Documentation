---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderingLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderingLayerMask.html"
source_sha256: e45dcd2871946d71918728f1980ab6cf939b4f03b975e9376fe722c009d25d65
---

# RenderingLayerMask

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The Render Pipeline allows you to use Rendering Layers, which are LayerMasks to make Lights or effects only affect specific Renderers.

Rendering Layers are also supported on decal projectors, and can be sampled from the ShaderGraph to implement custom effects.  
  
 Rendering Layers are a Bitmask and it represents the 32 Layers and define them as `true` or `false`. Each bitmask describes whether the `RenderingLayer` is used. As an example, bit 5 can be set to 1 (`true`).  
  
 `Edit->Settings->Tags and Layers` option shows the use of the 32 bitmasks. Each `RenderingLayer` is shown with a string setting. As an example `Layer 0` is set as `Default`. There is always at least one defined RenderingLayer.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultRenderingLayerMask](RenderingLayerMask-defaultRenderingLayerMask.md) | Returns an instance of Default Rendering Layer Mask. |

### Properties

| Property | Description |
| --- | --- |
| [value](RenderingLayerMask-value.md) | Converts a layer mask value to an integer value. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetDefinedRenderingLayerCount](RenderingLayerMask.GetDefinedRenderingLayerCount.md) | Returns a number of Rendering Layers defined in the Tags and Layers manager. |
| [GetDefinedRenderingLayerNames](RenderingLayerMask.GetDefinedRenderingLayerNames.md) | Returns a names of the defined Rendering Layers in the Tags and Layers manager. |
| [GetDefinedRenderingLayersCombinedMaskValue](RenderingLayerMask.GetDefinedRenderingLayersCombinedMaskValue.md) | Returns value that represents all defined Rendering Layers in the Tags and Layers manager. |
| [GetDefinedRenderingLayerValues](RenderingLayerMask.GetDefinedRenderingLayerValues.md) | Returns a values of the defined Rendering Layers in the Tags and Layers manager. |
| [GetLastDefinedRenderingLayerIndex](RenderingLayerMask.GetLastDefinedRenderingLayerIndex.md) | Returns an index of the last defined Rendering Layer in the Tags and Layers manager. |
| [GetMask](RenderingLayerMask.GetMask.md) | Given a set of rendering layer names as defined in the Tags and Layers manager, returns the equivalent rendering layer mask for all of them. |
| [GetRenderingLayerCount](RenderingLayerMask.GetRenderingLayerCount.md) | Returns a number of Rendering Layers defined in the Tags and Layers manager including empty ones. |
| [NameToRenderingLayer](RenderingLayerMask.NameToRenderingLayer.md) | Given a rendering layer name, returns the rendering layer index as defined in the Tags and Layers manager. |
| [RenderingLayerToName](RenderingLayerMask.RenderingLayerToName.md) | Given a rendering layer index, returns the name of the layer as defined in the Tags and Layers manager. |

### Operators

| Operator | Description |
| --- | --- |
| [RenderingLayerMask](RenderingLayerMask-operator_uint.md) | Implicitly converts uint to a RenderingLayerMask. |
