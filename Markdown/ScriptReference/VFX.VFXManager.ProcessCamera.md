---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager.ProcessCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager.ProcessCamera.html"
source_sha256: d7fa166b52cc34abd1055f58f202603a90d093a03f801a8f89d868381ac095f2
---

**Method group is Obsolete**

# [VFXManager](VFX.VFXManager.md).ProcessCamera

## Declaration

```csharp
Obsolete 


public static void ProcessCamera(Camera cam);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The Camera to prepare for processing VFX commands. |

### Description

Use this method to prepare and process per-Camera VFX commands for this frame.

Scriptable Render Pipelines (SRP) are responsible for calling this function. The High Definition and Universal Render Pipelines implement this call but you must do it manually if you create your own SRP.
This function is equivalent to [VFXManager.PrepareCamera](VFX.VFXManager.PrepareCamera.md)(cam) followed by [VFXManager.ProcessCameraCommand](VFX.VFXManager.ProcessCameraCommand.md)(cam, null).
