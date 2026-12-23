---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetInstanceMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetInstanceMultiplier.html"
source_sha256: 3ba0464db0fbd73c5fa6b23fcf69445698fc35631283352365ce9a576cd1043e
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetInstanceMultiplier

## Declaration

```csharp
public void SetInstanceMultiplier(uint multiplier);
```

### Description

Adds a command to multiply the instance count of every draw call by a specific multiplier.

Changing the instance multiplier is useful for stereo rendering optimizations such as single pass instanced rendering. For example, if you set the multiplier to 2, a command that draws one instance, instead draws two, and a command that draws two instances, draws four. See [Single Pass Instanced Rendering](../Manual/SinglePassInstancing.md) for more information.  
  
 The multiplier is used until you reset it by calling this function again with a new value. The default multiplier is 1. Passing a parameter value of 0 to this function also sets the instance multiplier to 1.  
  
 The instance multiplier affects draw calls submitted by internal Unity Engine functions as well as [CommandBuffer.DrawMesh](Rendering.CommandBuffer.DrawMesh.md), [CommandBuffer.DrawMeshInstanced](Rendering.CommandBuffer.DrawMeshInstanced.md), [Graphics.DrawMeshInstanced](Graphics.DrawMeshInstanced.md), [CommandBuffer.DrawProcedural](Rendering.CommandBuffer.DrawProcedural.md), and [Graphics.DrawProcedural](Graphics.DrawProcedural.md)  
  
 Note that the multiplier is not used for the indirect commands, [CommandBuffer.DrawMeshInstancedIndirect](Rendering.CommandBuffer.DrawMeshInstancedIndirect.md), [Graphics.DrawMeshInstancedIndirect](Graphics.DrawMeshInstancedIndirect.md), [CommandBuffer.DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md), [Graphics.DrawProceduralIndirect](Graphics.DrawProceduralIndirect.md).
