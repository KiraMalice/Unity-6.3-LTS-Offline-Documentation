---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetSinglePassStereo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetSinglePassStereo.html"
source_sha256: 0345c9f63dc8c324676dfdf3eaeb5c884501e2cb67fb2082fb7433e78db9b631
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetSinglePassStereo

## Declaration

```csharp
public void SetSinglePassStereo(floatPassStereoMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mode | Single-pass stereo mode for the camera. |

### Description

Add a command to set single-pass stereo mode for the camera.

This property is only used when Virtual Reality is enabled. The values passed to mode are found in the [SinglePassStereoMode](Rendering.SinglePassStereoMode.md) enum. This can be paired with set shader keyword (i.e. UNITY\_SINGLE\_PASS\_STEREO) to temporarily disable stereo rendering for fullscreen effects. Note: changing single-pass stereo mode can cause rendering artifacts when stereo is enabled.
