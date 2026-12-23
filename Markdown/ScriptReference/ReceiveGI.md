---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReceiveGI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReceiveGI.html"
source_sha256: 36509914ce8dfc54f0b34881887222278a5312b45d84ba422ee8f82fa13a4b4b
---

# ReceiveGI

enumeration

## Declaration

```csharp

```

### Description

This property only takes effect if you enable a global illumination setting such as [Baked Global Illumination](../Manual/class-LightingSettings.md#MixedLighting.html) or [Enlighten Realtime Global Illumination](../Manual/class-LightingSettings.md#RealtimeLighting.html) for the target Scene. When you enable ReceiveGI, you can determine whether illumination data at runtime will come from [Light Probes](../Manual/LightProbes.md) or Lightmaps. When you set ReceiveGI to Lightmaps, the Mesh Renderer receives global illumination from lightmaps. That means the Renderer is included in lightmap atlases, possibly increasing their size, memory consumption and storage costs. Calculating global illumination values for texels in this Renderer also adds to bake times. When you set ReceiveGI to Light Probes, the Mesh Renderer is not assigned space in lightmap atlases. Instead it receives global illumination stored by Light Probes in the target Scene. This can reduce bake times by avoiding the memory consumption and storage cost associated with lightmaps. ReceiveGI is only editable if you enable [StaticEditorFlags.ContributeGI](StaticEditorFlags.ContributeGI.md) for the GameObject associated with the target Mesh Renderer. Otherwise this property defaults to the Light Probes setting.

### Properties

| Property | Description |
| --- | --- |
| [Lightmaps](ReceiveGI.Lightmaps.md) | Makes the GameObject use lightmaps to receive Global Illumination. |
| [LightProbes](ReceiveGI.LightProbes.md) | The object will have the option to use Light Probes to receive Global Illumination. See LightProbeUsage. |
