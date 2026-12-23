---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MixedLightingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MixedLightingMode.html"
source_sha256: 37b49cf0082e852657ea0dc455859aaf19985a15f35c58a275f457199f04ceb6
---

# MixedLightingMode

enumeration

## Declaration

```csharp

```

### Description

Enum describing what lighting mode to be used with Mixed lights.

Summary of the baked data associated with each mode:  
  
**IndirectOnly**   
Lightmaps

- direct: no
- occlusion: no

Light probes

- direct: no
- occlusion: no

**Shadowmask**   
Lightmaps

- direct: no
- occlusion: yes

Light probes

- direct: no
- occlusion: yes

**Subtractive**   
Light maps

- direct: yes
- occlusion: no

Light probes

- direct: no
- occlusion: yes

### Properties

| Property | Description |
| --- | --- |
| [IndirectOnly](MixedLightingMode.IndirectOnly.md) | Mixed lights provide real-time direct lighting while indirect light is baked into lightmaps and light probes. |
| [Shadowmask](MixedLightingMode.Shadowmask.md) | Mixed lights provide real-time direct lighting. Indirect lighting gets baked into lightmaps and light probes. Shadowmasks and light probe occlusion get generated for baked shadows. The Shadowmask Mode used at run time can be set in the Quality Settings panel. |
| [Subtractive](MixedLightingMode.Subtractive.md) | Mixed lights provide baked direct and indirect lighting for static objects. Dynamic objects receive real-time direct lighting and cast shadows on static objects using the main directional light in the Scene. |
