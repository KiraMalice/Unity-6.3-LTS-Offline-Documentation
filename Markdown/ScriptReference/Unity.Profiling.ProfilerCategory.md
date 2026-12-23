---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerCategory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerCategory.html"
source_sha256: 4e0892071583d9b7315b04068810f46e46bd3d2c020bb5c49d19de6d94ebb706
---

# ProfilerCategory

struct in
Unity.Profiling

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use to specify category for instrumentation Profiler markers.

```csharp
using Unity.Profiling;

public class MySystemClass
{
    static readonly ProfilerMarker s_SimulatePerfMarker = new ProfilerMarker(ProfilerCategory.Ai, "MySystem.Simulate");

    public void UpdateLogic()
    {
        using (s_SimulatePerfMarker.Auto())
        {
            // ...
        }
    }
}
```

Additional resources: [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).

### Static Properties

| Property | Description |
| --- | --- |
| [Ai](Unity.Profiling.ProfilerCategory.Ai.md) | AI and NavMesh Profiler category. |
| [Animation](Unity.Profiling.ProfilerCategory.Animation.md) | Animation Profiler category. |
| [Audio](Unity.Profiling.ProfilerCategory.Audio.md) | Audio system Profiler category. |
| [FileIO](Unity.Profiling.ProfilerCategory.FileIO.md) | File IO Profiler category. |
| [Gui](Unity.Profiling.ProfilerCategory.Gui.md) | UI Profiler category. |
| [Input](Unity.Profiling.ProfilerCategory.Input.md) | Input system Profiler category. |
| [Internal](Unity.Profiling.ProfilerCategory.Internal.md) | Internal Unity systems Profiler category. |
| [Lighting](Unity.Profiling.ProfilerCategory.Lighting.md) | Global Illumination Profiler category. |
| [Loading](Unity.Profiling.ProfilerCategory.Loading.md) | Loading system Profiler category. |
| [Memory](Unity.Profiling.ProfilerCategory.Memory.md) | Memory allocation Profiler category. |
| [Network](Unity.Profiling.ProfilerCategory.Network.md) | Networking system Profiler category. |
| [Particles](Unity.Profiling.ProfilerCategory.Particles.md) | Particle system Profiler category. |
| [Physics](Unity.Profiling.ProfilerCategory.Physics.md) | Physics system Profiler category. |
| [Physics2D](Unity.Profiling.ProfilerCategory.Physics2D.md) | The Physics 2D system category for the Profiler. |
| [Render](Unity.Profiling.ProfilerCategory.Render.md) | Rendering system Profiler category. |
| [Scripts](Unity.Profiling.ProfilerCategory.Scripts.md) | Generic C# code Profiler category. |
| [Video](Unity.Profiling.ProfilerCategory.Video.md) | Video system Profiler category. |
| [VirtualTexturing](Unity.Profiling.ProfilerCategory.VirtualTexturing.md) | Virtual Texturing system Profiler category. |
| [Vr](Unity.Profiling.ProfilerCategory.Vr.md) | VR systen Profiler category. |

### Properties

| Property | Description |
| --- | --- |
| [Color](Unity.Profiling.ProfilerCategory.Color.md) | Gets Profiler category color. |
| [Name](Unity.Profiling.ProfilerCategory.Name.md) | Gets Profiler category name. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ProfilerCategory](Unity.Profiling.ProfilerCategory-ctor.md) | Use to construct ProfilerCategory by category name. |
