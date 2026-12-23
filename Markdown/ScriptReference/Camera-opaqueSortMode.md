---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-opaqueSortMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-opaqueSortMode.html"
source_sha256: 2ca091c47fe7a3163fce6dec045aacbf39abb97f8eddb19123b681cbb673dff8
---

# [Camera](Camera.md).opaqueSortMode

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Rendering.OpaqueSortMode opaqueSortMode;
```

### Description

Opaque object sorting mode.

Opaque objects are sorted by various criteria (sorting layers, shader queues,
materials, distance, lightmaps etc.) to maximize both the CPU efficiency (reduce number
of state changes and improve draw call batching), and to maximize GPU efficiency
(many GPUs prefer rough front-to-back rendering order for faster rejection of invisible
surfaces).  
  
By default, opaque objects are grouped in rough front-to-back buckets, on the GPUs
where doing that is beneficial. There are GPUs where doing this distance based
sorting is not really helpful (most notably, PowerVR/Apple GPUs), and so on these GPUs
the distance based sorting is not done by default.  
  
The [Camera.opaqueSortMode](Camera-opaqueSortMode.md) property lets you override this default behavior.
For example, you might want to never do distance-based sorting for opaque objects,
if you know you need much more CPU performance than GPU performance.  
  
Additional resources: [OpaqueSortMode](Rendering.OpaqueSortMode.md) enum, [transparencySortMode](Camera-transparencySortMode.md).
