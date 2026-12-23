---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-motionVectorMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-motionVectorMode.html"
source_sha256: e778a84d45f12cd7c32d15daeccc6e2e00d5b4c7c7cdd30797ca5c1510a239d0
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).motionVectorMode

## Declaration

```csharp
public MotionVectorGenerationMode motionVectorMode;
```

### Description

Motion vector mode.

Unity configures the following built-in shader uniforms to calculate motion vectors in HLSL code: `unity_MotionVectorsParams`, `unity_MatrixPreviousM` and `unity_MatrixPreviousMI`.  
  
For ray tracing instances, `unity_MotionVectorsParams` is a vector uniform. Its component values are as follows:

- the x and z components are 0
- the y component is 0 if the motion vector mode is [MotionVectorGenerationMode.ForceNoMotion](MotionVectorGenerationMode.ForceNoMotion.md). Otherwise it is 1.
- the w component is 0 if the motion vector mode is [MotionVectorGenerationMode.Camera](MotionVectorGenerationMode.Camera.md). Otherwise it is 1.

`unity_MatrixPreviousM` and `unity_MatrixPreviousMI` are the instance matrix and its inverse respectively used in the previous frame. Note that Unity only updates these matrices only when there's a [Camera](Camera.md) in the Scene that's using the [DepthTextureMode.MotionVectors](DepthTextureMode.MotionVectors.md) flag in [Camera.depthTextureMode](Camera-depthTextureMode.md).  
  
To access the ray tracing instance matrix in closest hit, any hit, and intersection shaders, use the `ObjectToWorld` or `WorldToObject` HLSL functions.  
  
Additional resources: [MotionVectorGenerationMode](MotionVectorGenerationMode.md).
