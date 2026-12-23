---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TreeMotionVectorModeOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TreeMotionVectorModeOverride.html"
source_sha256: 2948514f63b473484bebb76ea260efb00b7182e6cb15c3fed9b636013072d252
---

# TreeMotionVectorModeOverride

enumeration

## Declaration

```csharp

```

### Description

Options for motion vector rendering on the terrain.

### Properties

| Property | Description |
| --- | --- |
| [CameraMotionOnly](TreeMotionVectorModeOverride.CameraMotionOnly.md) | Use only camera movement to track motion for all SpeedTree models painted on the terrain. |
| [PerObjectMotion](TreeMotionVectorModeOverride.PerObjectMotion.md) | Use a specific pass to track motion for all SpeedTree models painted on the terrain. |
| [ForceNoMotion](TreeMotionVectorModeOverride.ForceNoMotion.md) | Don't track motion for SpeedTree models painted on the terrain. Note that models are still rendered in the object motion vector pass, so the CPU performance is similar to `Per Object Motion`. |
| [InheritFromPrototype](TreeMotionVectorModeOverride.InheritFromPrototype.md) | For each SpeedTree model painted on the terrain, inherit the motion vector rendering mode from the import settings, instead of a terrain-global value. |
