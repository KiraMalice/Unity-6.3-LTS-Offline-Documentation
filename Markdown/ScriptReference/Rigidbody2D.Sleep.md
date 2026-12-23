---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.Sleep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.Sleep.html"
source_sha256: 0394a941a0ccb6ff9254b6e365e315c3c703f395946e3001d8d3f36060e6a718
---

# [Rigidbody2D](Rigidbody2D.md).Sleep

## Declaration

```csharp
public void Sleep();
```

### Description

Make the rigidbody "sleep".

*Sleeping* is an optimisation that is used to temporarily remove an object from physics simulation when it is at rest. This function makes the rigidbody sleep - it is sometimes desirable to enable this manually rather than allowing automatic sleeping with the *sleepMode* property.  
  
Additional resources: [IsSleeping](Rigidbody2D.IsSleeping.md), [WakeUp](Rigidbody2D.WakeUp.md), [sleepMode](Rigidbody2D-sleepMode.md).
