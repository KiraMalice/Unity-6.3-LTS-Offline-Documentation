---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager.ProcessCameraCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager.ProcessCameraCommand.html"
source_sha256: ae88a50e6d099fff6dd0a55adcd81052547df80e864fb4ae5e9b5a841ca7a44d
---

# [VFXManager](VFX.VFXManager.md).ProcessCameraCommand

## Declaration

```csharp
Obsolete 


public static void ProcessCameraCommand(Camera cam,
Rendering.CommandBuffer cmd);
```

## Declaration

```csharp
Obsolete 


public static void ProcessCameraCommand(Camera cam,
Rendering.CommandBuffer cmd,
VFX.VFXCameraXRSettings camXRSettings);
```

## Declaration

```csharp
public static void ProcessCameraCommand(Camera cam,
Rendering.CommandBuffer cmd,
VFX.VFXCameraXRSettings camXRSettings,
Rendering.CullingResults results);
```

## Declaration

```csharp
public static void ProcessCameraCommand(Camera cam,
Rendering.CommandBuffer cmd,
VFX.VFXCameraXRSettings camXRSettings,
Rendering.CullingResults results,
Rendering.CullingResults customPassResults);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The Camera to process the VFX commands for. |
| cmd | The CommandBuffer to push commands to (can be null). |
| camXRSettings | The XR settings that the Visual Effect Graph uses to process the Camera commands. |
| results | The CullingResults for the current camera, used to cull per-camera VFX commands. |
| customPassResults | Additional CullingResults coming from custom passes, if any. |

### Description

Use this method to process per-Camera VFX commands for the current frame.

The current Scriptable Render Pipeline implementation is responsible for calling this function. The High Definition and Universal Render Pipelines implement this call but you must do it manually if you create your own Scriptable Render Pipeline.  
  
Additional resources: [VFXManager.PrepareCamera](VFX.VFXManager.PrepareCamera.md).
