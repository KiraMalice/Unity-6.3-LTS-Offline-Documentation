---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsMultisampleAutoResolve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsMultisampleAutoResolve.html"
source_sha256: c71345a3e5237de85fb776fe343c281ed252c5be000017d7f851cdd2938dde25
---

# [SystemInfo](SystemInfo.md).supportsMultisampleAutoResolve

## Declaration

```csharp
public static bool supportsMultisampleAutoResolve;
```

### Description

Returns true if multisampled textures are resolved automatically

Some platforms support multisampling without using an intermediate multisampled texture that needs to be explicitly resolved. Such platforms automatically resolve the multisampling which provides a performance gain by saving bandwidth.
Additional resources: [CommandBuffer.Blit](Rendering.CommandBuffer.Blit.md).
