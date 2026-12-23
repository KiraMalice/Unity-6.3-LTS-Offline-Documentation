---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.Flush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.Flush.html"
source_sha256: b91965007f05ba88760416f9cc21e3d95e40c1d7e10d64f37d9bb464ed34f016
---

# [GL](GL.md).Flush

## Declaration

```csharp
public static void Flush();
```

### Description

Sends queued-up commands in the driver's command buffer to the GPU.

When Direct3D 11 is the active graphics API, this call maps to ID3D11DeviceContext::Flush.
When Direct3D 12 is the active graphics API, pending command lists are executed.
When OpenGL is the active graphics API, this call maps to glFlush.
