---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.OpaqueSortMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.OpaqueSortMode.html"
source_sha256: 419531ac590bdb174490c0b74f584d44f07353541a43c6604b5ffce0703c8aff
---

# OpaqueSortMode

enumeration

## Declaration

```csharp

```

### Description

Opaque object sorting mode of a [Camera](Camera.md).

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
  
Additional resources: [Camera.opaqueSortMode](Camera-opaqueSortMode.md).

### Properties

| Property | Description |
| --- | --- |
| [Default](Rendering.OpaqueSortMode.Default.md) | Default opaque sorting mode. |
| [FrontToBack](Rendering.OpaqueSortMode.FrontToBack.md) | Do rough front-to-back sorting of opaque objects. |
| [NoDistanceSort](Rendering.OpaqueSortMode.NoDistanceSort.md) | Do not sort opaque objects by distance. |
