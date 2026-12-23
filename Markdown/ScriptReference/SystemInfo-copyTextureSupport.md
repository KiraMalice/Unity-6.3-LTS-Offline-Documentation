---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-copyTextureSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-copyTextureSupport.html"
source_sha256: 6c7e39042f9c03edbbd667c36daf76d285c6dbe615a4238e774897f489db1631
---

# [SystemInfo](SystemInfo.md).copyTextureSupport

## Declaration

```csharp
public static Rendering.CopyTextureSupport copyTextureSupport;
```

### Description

Support for various [Graphics.CopyTexture](Graphics.CopyTexture.md) cases (Read Only).

Most modern platforms and graphics APIs support quite flexible texture copy (e.g. copy from a [RenderTexture](RenderTexture.md)
into a [Cubemap](Cubemap.md) face). However some older systems might not support certain parts of texture copy functionality.
[CopyTextureSupport](Rendering.CopyTextureSupport.md) flags indicate this.  
  
Additional resources: [Graphics.CopyTexture](Graphics.CopyTexture.md), [CopyTextureSupport](Rendering.CopyTextureSupport.md).
