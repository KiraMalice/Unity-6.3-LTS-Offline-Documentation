---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingMaterialTest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingMaterialTest.html"
source_sha256: da62df0d23cfdca7e9fee655f1cbbd3269b9b40611ef26d306aa7326540dff42
---

# RayTracingInstanceCullingMaterialTest

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This structure is used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) function to avoid adding Renderers to the acceleration structure or to ignore individual sub-meshes in a Mesh based on Shaders used by Materials when building the acceleration structure.

The Shader Tags and Shader Pass names defined in the Shader used by a Material are part of the test. The test passes if the following conditions are met:

- If deniedShaderPasses array is empty or the Shader used by a Material doesn’t contain Shader Passes from the array.
- If requiredShaderTags array is empty or the Shader used by a Material contains one of the Shader Tags from the array.

Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

### Properties

| Property | Description |
| --- | --- |
| [deniedShaderPasses](Rendering.RayTracingInstanceCullingMaterialTest-deniedShaderPasses.md) | An array of Shader Pass names used by RayTracingAccelerationStructure.CullInstances to ignore Renderers or individual sub-meshes. |
| [requiredShaderTags](Rendering.RayTracingInstanceCullingMaterialTest-requiredShaderTags.md) | An array of Shader Tags used by RayTracingAccelerationStructure.CullInstances to ignore Renderers or individual sub-meshes. |
