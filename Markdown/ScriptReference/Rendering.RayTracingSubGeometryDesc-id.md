---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubGeometryDesc-id.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubGeometryDesc-id.html"
source_sha256: 3c2cadcd0d2ee896e7c8cc08c3862a7050b16d56a8daa8936facd361d6c8fb49
---

# [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md).id

## Declaration

```csharp
public int id;
```

### Description

An optional identifier for the ray tracing geometry.

You can use a non-zero value for id to uniquely identify the geometry used for ray tracing, no matter the location of the geometry data inside a vertex and index buffer. This can be used in scenarios where the geometry can be streamed in and out in different locations into a vertex and index buffer pool in GPU-driven rendering pipelines. If the value is 0 then Unity uses all the fields in [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md) to generate a geometry identifier.
