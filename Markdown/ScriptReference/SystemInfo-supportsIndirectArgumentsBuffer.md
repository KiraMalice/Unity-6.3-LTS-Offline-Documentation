---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsIndirectArgumentsBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsIndirectArgumentsBuffer.html"
source_sha256: 3afbc283de3c07891ca68c0612d80fa16af10d53d4377839f50f78b1152c8b70
---

# [SystemInfo](SystemInfo.md).supportsIndirectArgumentsBuffer

## Declaration

```csharp
public static bool supportsIndirectArgumentsBuffer;
```

### Description

Returns `true` if the graphics system supports GPU draw calls with indirect argument buffers. (Read Only)

The following methods use indirect argument buffers and do not have fallbacks for systems that do not support GPU draw calls with indirect argument buffers:  
[Graphics.DrawProceduralIndirect](Graphics.DrawProceduralIndirect.md), [Graphics.DrawMeshInstancedIndirect](Graphics.DrawMeshInstancedIndirect.md), [CommandBuffer.DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md), [CommandBuffer.DrawMeshInstancedIndirect](Rendering.CommandBuffer.DrawMeshInstancedIndirect.md).  
Ensure that the system supports indirect argument buffers before using those methods.
