---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTargetSetup-depthSlice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTargetSetup-depthSlice.html"
source_sha256: eaaeab2f172194cfe5fe33200ca029028886dc852a4c9825c14029c332c7c7a5
---

# [RenderTargetSetup](RenderTargetSetup.md).depthSlice

## Declaration

```csharp
public int depthSlice;
```

### Description

Slice of a [Texture3D](Texture3D.md) or [Texture2DArray](Texture2DArray.md) to set as a render target.

Some platforms (e.g. D3D11) support setting -1 as the slice, which binds whole render target for rendering. Then typically a geometry
shader is used to direct rendering into the appropriate slice.
