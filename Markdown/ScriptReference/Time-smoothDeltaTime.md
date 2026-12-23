---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-smoothDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-smoothDeltaTime.html"
source_sha256: a16de3bb8e66ec913807d150e681980833b06089c7ea4763edadb7b464b02dec
---

# [Time](Time.md).smoothDeltaTime

## Declaration

```csharp
public static float smoothDeltaTime;
```

### Description

A smoothed out Time.deltaTime (Read Only).

This value is equal to [Time.deltaTime](Time-deltaTime.md) when it is constant (i.e. smooth frame rate). When deltaTime varies between frames (e.g. on a frame hitch), this value increases or decreases gradually towards deltaTime over multiple frames.  
  
See [Time and Frame Rate Management](../Manual/managing-time-and-frame-rate.md) in the User Manual for more information about how this property relates to the other Time properties.
