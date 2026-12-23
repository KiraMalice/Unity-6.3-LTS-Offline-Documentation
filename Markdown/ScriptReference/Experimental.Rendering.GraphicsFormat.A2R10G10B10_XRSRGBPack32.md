---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormat.A2R10G10B10_XRSRGBPack32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormat.A2R10G10B10_XRSRGBPack32.html"
source_sha256: 37be5411d9cc5177e55a12f6d4cb6ad7ce7e1b0b6395c94f7e829d0ae3768a64
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).A2R10G10B10\_XRSRGBPack32

## Declaration

```csharp

```

### Description

A four-component, 32-bit packed unsigned normalized format that has a 2-bit A component in bits 30..31, a 10-bit R component in bits 20..29, a 10-bit G component in bits 10..19, and a 10-bit B component in bits 0..9. The components are gamma encoded and their values range from -0.5271 to 1.66894. The alpha component is clamped to either 0.0 or 1.0 on sampling, rendering, and writing operations.
