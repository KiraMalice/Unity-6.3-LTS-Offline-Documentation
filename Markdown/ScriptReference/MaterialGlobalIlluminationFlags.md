---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialGlobalIlluminationFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialGlobalIlluminationFlags.html"
source_sha256: 18a626c0e00c7545d80f399fc35f34307f048f3db7f7b538779d975d5cd60e08
---

# MaterialGlobalIlluminationFlags

enumeration

## Declaration

```csharp

```

### Description

How the material interacts with lightmaps and lightprobes.

Additional resources: [Material.globalIlluminationFlags](Material-globalIlluminationFlags.md).

### Properties

| Property | Description |
| --- | --- |
| [None](MaterialGlobalIlluminationFlags.None.md) | The emissive lighting does not affect Global Illumination at all. |
| [RealtimeEmissive](MaterialGlobalIlluminationFlags.RealtimeEmissive.md) | The emissive lighting will affect Enlighten Realtime Global Illumination. It emits lighting into real-time lightmaps and real-time Light Probes. |
| [BakedEmissive](MaterialGlobalIlluminationFlags.BakedEmissive.md) | The emissive lighting affects baked Global Illumination. It emits lighting into baked lightmaps and baked lightprobes. |
| [EmissiveIsBlack](MaterialGlobalIlluminationFlags.EmissiveIsBlack.md) | The emissive lighting is guaranteed to be black. This lets the lightmapping system know that it doesn't have to extract emissive lighting information from the material and can simply assume it is completely black. |
| [AnyEmissive](MaterialGlobalIlluminationFlags.AnyEmissive.md) | Helper Mask to be used to query the enum only based on whether Enlighten Realtime Global Illumination or baked GI is set, ignoring all other bits. |
