---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticOcclusionCulling.GenerateInBackground.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticOcclusionCulling.GenerateInBackground.html"
source_sha256: 89beab90f1e65fad98f3229afdcf09590461b4d3df8bd7ad592c52c17fd419ed
---

# [StaticOcclusionCulling](StaticOcclusionCulling.md).GenerateInBackground

## Declaration

```csharp
public static bool GenerateInBackground();
```

### Description

Used to compute static occlusion culling data asynchronously.

The memory limit (specified in bytes) is a hint to the PVS baking system about the likely memory requirements.  
  
Additional resources: [Compute](StaticOcclusionCulling.Compute.md), [Cancel](StaticOcclusionCulling.Cancel.md), [isRunning](StaticOcclusionCulling-isRunning.md).
