---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Touch-deltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Touch-deltaTime.html"
source_sha256: f2c36d9de37187adbae9038ec5a912ce498890c0bd663267d6c5c3bcddb7e915
---

# [Touch](Touch.md).deltaTime

## Declaration

```csharp
public float deltaTime;
```

### Description

Amount of time that has passed since the last recorded change in Touch values.

Values for the various touch properties are updated periodically. The deltaTime value is simply the amount of time that elapsed between the previous update and the current one. This is primarily useful for determining the movement speed of the touch position with reference to [deltaPosition](Touch-deltaPosition.md).  
  
Additional resources: deltaPosition.
