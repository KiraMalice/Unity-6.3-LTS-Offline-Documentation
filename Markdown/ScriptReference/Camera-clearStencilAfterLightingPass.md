---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-clearStencilAfterLightingPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-clearStencilAfterLightingPass.html"
source_sha256: 25fc67159138051a264669f9f8b6e80d3d376658875bf21877b76fa9e3e91688
---

# [Camera](Camera.md).clearStencilAfterLightingPass

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool clearStencilAfterLightingPass;
```

### Description

Should the camera clear the stencil buffer after the deferred light pass?

When using Deferred Shading, the G-buffer and lighting passes use the stencil buffer.
By default contents of the stencil buffer are preserved (not cleared) and end up containing information related
to lights. Setting this property to `true` makes
stencil be cleared to zero after the deferred light pass is done.  
  
Typically if you're using deferred shading camera and UI elements with Masks (see UI.Mask), you'll want the stencil
buffer to be cleared.
