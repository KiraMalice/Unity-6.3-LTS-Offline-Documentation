---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-motionVectorMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-motionVectorMode.html"
source_sha256: b896b1a8fdc097f309ef5b4e74e8a3a6d86da0c3dc1d8880bcfaaffc3d696aec
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).motionVectorMode

## Declaration

```csharp
public MotionVectorGenerationMode motionVectorMode;
```

### Description

Motion vector mode.

Unity configures the `unity_MotionVectorsParams` built-in shader uniform to calculate motion vectors in HLSL code.  
  
For ray tracing instances, `unity_MotionVectorsParams` is a vector uniform. Its component values are as follows:

- the x and z components are 0.
- the y component is 0 if the motion vector mode is [MotionVectorGenerationMode.ForceNoMotion](MotionVectorGenerationMode.ForceNoMotion.md). Otherwise it is 1.
- the w component is 0 if the motion vector mode is [MotionVectorGenerationMode.Camera](MotionVectorGenerationMode.Camera.md). Otherwise it is 1.

To access the ray tracing instance matrix in closest hit, any hit, and intersection shaders, use the `ObjectToWorld` or `WorldToObject` HLSL functions.  
  
Additional resources: [MotionVectorGenerationMode](MotionVectorGenerationMode.md).
