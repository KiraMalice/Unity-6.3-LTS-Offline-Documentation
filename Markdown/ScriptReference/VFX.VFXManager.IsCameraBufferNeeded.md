---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager.IsCameraBufferNeeded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager.IsCameraBufferNeeded.html"
source_sha256: 742b363fe479815ee8ecba3a5c9ced8ba8631012eb4feeae8c8b36fde593f4f1
---

# [VFXManager](VFX.VFXManager.md).IsCameraBufferNeeded

## Declaration

```csharp
public static VFX.VFXCameraBufferTypes IsCameraBufferNeeded(Camera cam);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The Camera for which to query needed buffers. |

### Returns

**VFXCameraBufferTypes**
A list of all needed buffer flags.

### Description

Queries which buffers the VFX Manager needs for the given Camera.

Use this call to make your custom SRP support screen space effects in VFX Graph.
