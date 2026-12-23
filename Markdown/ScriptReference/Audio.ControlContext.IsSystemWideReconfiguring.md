---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.IsSystemWideReconfiguring.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.IsSystemWideReconfiguring.html"
source_sha256: aec5c01fe79de30041bdbfbc602def8a75dae21fa836eb28a335a3424668e24e
---

# [ControlContext](Audio.ControlContext.md).IsSystemWideReconfiguring

## Declaration

```csharp
public bool IsSystemWideReconfiguring;
```

### Description

Returns true if the audio system is currently performing a system-wide reconfiguration.

This property is true when the system is reconfiguring all processors due to a change
in audio settings (e.g., sample rate change). During system-wide reconfiguration, the
realtime audio thread is suspended, making it safe to call Configure on
nested [GeneratorInstance](Audio.GeneratorInstance.md)s.
  
  
During initial processor creation (outside of system-wide reconfiguration), this will be false,
so calling Configure on nested processors will fail. Use lazy initialization
patterns instead (check Exists first, create if needed, only call
Configure when this property is true and the nested processor already exists).
  
  
Additional resources: Configure
