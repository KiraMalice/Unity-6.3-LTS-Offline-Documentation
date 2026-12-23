---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.IsCreated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.IsCreated.html"
source_sha256: a3a295ac3540d81129bd0ad0e02cbd06d24e2f326c5d1910222569de45a0408b
---

# [RenderTexture](RenderTexture.md).IsCreated

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool IsCreated();
```

### Description

Is the render texture actually created?

RenderTexture constructor does not actually create the hardware texture;
by default the texture is created the first time it is set [active](RenderTexture-active.md).
`IsCreated` returns `true` if the hardware resources for this render
are created.  
  
Additional resources: [Create](RenderTexture.Create.md), [Release](RenderTexture.Release.md) functions.
