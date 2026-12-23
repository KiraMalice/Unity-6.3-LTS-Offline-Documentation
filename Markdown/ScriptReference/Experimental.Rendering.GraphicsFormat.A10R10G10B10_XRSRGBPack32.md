---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormat.A10R10G10B10_XRSRGBPack32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormat.A10R10G10B10_XRSRGBPack32.html"
source_sha256: 806f5e2caebd24a1791aa16c3988274bfedc260519a99c282b8fcc54e167567d
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).A10R10G10B10\_XRSRGBPack32

## Declaration

```csharp

```

### Description

A four-component, 64-bit packed unsigned normalized format that has a 10-bit A component in bits 30..39, a 10-bit R component in bits 20..29, a 10-bit G component in bits 10..19, and a 10-bit B component in bits 0..9. The components are gamma encoded and their values range from -0.5271 to 1.66894. The alpha component is clamped to either 0.0 or 1.0 on sampling, rendering, and writing operations.
