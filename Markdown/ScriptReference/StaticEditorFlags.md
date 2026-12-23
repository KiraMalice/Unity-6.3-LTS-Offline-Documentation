---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.html"
source_sha256: 0781081c0f8fa0058b2b5bcf1d60d6bdfe21bc47057d935d6dad8d687c65b70c
---

# StaticEditorFlags

enumeration

## Declaration

```csharp

```

### Description

Describes which Unity systems consider the GameObject as static, and include the GameObject in their precomputations in the Unity Editor.

Setting StaticEditorFlags at runtime has no effect on these systems.  
  
For more information, see the  [Unity Manual documentation on StaticEditorFlags](../Manual/StaticObjects.md).  
  
 Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)

### Properties

| Property | Description |
| --- | --- |
| [ContributeGI](StaticEditorFlags.ContributeGI.md) | Include the target Mesh Renderer in global illumination calculations. |
| [OccluderStatic](StaticEditorFlags.OccluderStatic.md) | Mark the GameObject as a Static Occluder in the occlusion culling system. |
| [OccludeeStatic](StaticEditorFlags.OccludeeStatic.md) | Mark the GameObject as a Static Occludee in the occlusion culling system. |
| [BatchingStatic](StaticEditorFlags.BatchingStatic.md) | Combine the GameObject's Mesh with other eligible Meshes, to potentially reduce runtime rendering costs. |
| [ReflectionProbeStatic](StaticEditorFlags.ReflectionProbeStatic.md) | Include this GameObject when when precomputing data for Reflection Probes whose Type property is set to Baked. |
