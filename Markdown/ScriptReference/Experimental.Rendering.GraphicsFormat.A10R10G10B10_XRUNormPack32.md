---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormat.A10R10G10B10_XRUNormPack32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormat.A10R10G10B10_XRUNormPack32.html"
source_sha256: 03870b47f5d0ed2784cd066ddc8955d0fa18fc180c053274807463b2fd2a1ec8
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).A10R10G10B10\_XRUNormPack32

## Declaration

```csharp

```

### Description

A four-component, 64-bit packed unsigned normalized format that has a 10-bit A component in bits 30..39, a 10-bit R component in bits 20..29, a 10-bit G component in bits 10..19, and a 10-bit B component in bits 0..9. The components are linearly encoded and their values range from -0.752941 to 1.25098 (pre-expansion). The alpha component is clamped to either 0.0 or 1.0 on sampling, rendering, and writing operations.
