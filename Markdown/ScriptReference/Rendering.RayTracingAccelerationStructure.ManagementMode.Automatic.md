---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.ManagementMode.Automatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.ManagementMode.Automatic.html"
source_sha256: e4cc7c839be1b3a04c798366de926e2a9690449640d198704733efbac1c40613
---

# [RayTracingAccelerationStructure.ManagementMode](Rendering.RayTracingAccelerationStructure.ManagementMode.md).Automatic

## Declaration

```csharp

```

### Description

Automatically populates and updates the RayTracingAccelerationStructure.

If ManagementMode is Automatic, then Unity adds all supported [Renderer](Renderer.md)s in the Scene to the RayTracingAccelerationStructure as you create them, and removes them as you delete them. Unity updates the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) and all transforms of instances within it at the beginning of rendering each frame.
