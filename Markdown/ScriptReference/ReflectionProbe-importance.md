---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-importance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-importance.html"
source_sha256: f9dd0aeceebd587368ca49ae394d4d5d53304c6f3b1e4720dbca5a224e55c944
---

# [ReflectionProbe](ReflectionProbe.md).importance

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public int importance;
```

### Description

Reflection probe importance.

The bigger the value the more important the probe is.
When deciding which probe to use for the object, Unity will always pick **Important** probe over the **Not Important**.
This property also affects blending, if object is inside both **Important** and **Not Important** probe, only **Important** probe will be used, when object is leaving **Important** probe bounding box, it will gradually blend over **Not Important** probe. If both probes would have same importance, the object would use both probes.
