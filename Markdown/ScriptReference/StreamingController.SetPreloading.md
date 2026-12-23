---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StreamingController.SetPreloading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StreamingController.SetPreloading.html"
source_sha256: 89cef620f0f8cd710df0abae91d861d804390c788bef44b0b3d845f584f642f3
---

# [StreamingController](StreamingController.md).SetPreloading

## Declaration

```csharp
public void SetPreloading(float timeoutSeconds,
bool activateCameraOnTimeout,
Camera disableCameraCuttingFrom);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeoutSeconds | Optional timeout before stopping preloading. Set to 0.0f when no timeout is required. |
| activateCameraOnTimeout | Set to True to activate the connected [Camera](Camera.md) component when timeout expires. |
| disableCameraCuttingFrom | [Camera](Camera.md) to deactivate on timeout (if Camera.activateCameraOnTime is True). This parameter can be null. |

### Description

Initiate preloading of streaming data for this camera.

Activate texture streaming at this camera location. This is for preloading texture mipmaps prior to a [Camera](Camera.md) being activated a short time later.
When the Camera component on the same GameObject becomes enabled, preloading will be disabled.
Preloading can be manually disabled with [StreamingController.CancelPreloading](StreamingController.CancelPreloading.md)  
  
The function will do nothing if called when the associated Camera is already enabled.
