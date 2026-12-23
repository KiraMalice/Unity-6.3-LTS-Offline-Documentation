---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager.PrepareCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager.PrepareCamera.html"
source_sha256: 7d163ec9561ea7133e0e8eab7af7b7809d713e3d4f36d760a0c10428d3d69576
---

# [VFXManager](VFX.VFXManager.md).PrepareCamera

## Declaration

```csharp
public static void PrepareCamera(Camera cam);
```

## Declaration

```csharp
public static void PrepareCamera(Camera cam,
VFX.VFXCameraXRSettings camXRSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The Camera to prepare for processing VFX commands. |
| camXRSettings | The XR settings that the Visual Effect Graph uses to prepare the Camera. |

### Description

Use this method to prepare per-Camera VFX commands for this frame.

This function updates Materials that the VisualEffect uses internally, but does not execute any rendering commands. To execute rendering commands, call VFXManager.ProcessCamera.  
  
Scriptable Render Pipelines (SRP) are responsible for calling this function. The High Definition and Universal Render Pipelines implement this call.  
  
If you create your own SRP, you should typically call this function before culling.
