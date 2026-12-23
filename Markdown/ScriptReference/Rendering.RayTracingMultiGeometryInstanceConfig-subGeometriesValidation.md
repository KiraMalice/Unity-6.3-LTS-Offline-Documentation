---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-subGeometriesValidation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-subGeometriesValidation.html"
source_sha256: 3afe5ac37695f76ed939347746ee2025911d10b5ced7157f4ec9a300dfe78a80
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).subGeometriesValidation

## Declaration

```csharp
public bool subGeometriesValidation;
```

### Description

Whether to validate the entries in the `subGeometries` array relative to `vertexBuffer` and `indexBuffer` buffers.

Unity validates the ranges specified in the `RayTracingSubGeometryDesc` entries in the `subGeometries` array if the value is true. If the ranges are not valid, Unity throws an exception. You can disable this option before the release of your project for improved CPU performance.  
  
Additional resources: [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md).
