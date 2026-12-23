---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetWireframe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetWireframe.html"
source_sha256: 88896365bff509f219f730d77484f0e956d933842e14549c5807529da43b24f3
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetWireframe

## Declaration

```csharp
public void SetWireframe(bool enable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| enable | A boolean indicating whether to enable wireframe mode. |

### Description

Add a "set wireframe" command to the buffer.

When enabled the scene will be rendered in wireframe mode (see [GL.wireframe](GL-wireframe.md)). This is not supported on some platforms (f.e. OpenGL ES).
