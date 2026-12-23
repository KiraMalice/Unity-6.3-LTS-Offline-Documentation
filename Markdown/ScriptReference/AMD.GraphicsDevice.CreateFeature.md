---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.GraphicsDevice.CreateFeature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.GraphicsDevice.CreateFeature.html"
source_sha256: 9bbc15b47a05755315412a27b847a6aa8df442f0a9a6806e035e13e5bc6ee598
---

# [GraphicsDevice](AMD.GraphicsDevice.md).CreateFeature

## Declaration

```csharp
public AMD.FSR2Context CreateFeature(Rendering.CommandBuffer cmd,
ref AMD.FSR2CommandInitializationData initSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The rendering command buffer to record commands into. This call does not execute the command buffer. You must execute the command buffer yourself at any time after this call. |
| initSettings | Initial settings structure for the FSR2 feature. |

### Returns

**FSR2Context**
Returns a Fidelity FX Super Resolution 2.0 context object.

### Description

Creates an FSR2Context object.
