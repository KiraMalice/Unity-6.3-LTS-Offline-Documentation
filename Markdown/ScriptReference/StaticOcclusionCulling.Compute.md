---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticOcclusionCulling.Compute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticOcclusionCulling.Compute.html"
source_sha256: f01c71b7316f0fb390fc97dd31f0698e467031af340f90721959f3d4293f31a3
---

# [StaticOcclusionCulling](StaticOcclusionCulling.md).Compute

## Declaration

```csharp
public static bool Compute();
```

### Description

Used to generate static occlusion culling data.

This function will run asynchronously until the data is generated but you can check the status of the computation using the [isRunning](StaticOcclusionCulling-isRunning.md) property.  
  
The memory limit (specified in bytes) is a hint to the PVS baking system about the likely memory requirements.  
  
Additional resources: [GenerateInBackground](StaticOcclusionCulling.GenerateInBackground.md), [isRunning](StaticOcclusionCulling-isRunning.md).
