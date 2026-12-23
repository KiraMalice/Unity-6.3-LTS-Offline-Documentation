---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-sleepMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-sleepMode.html"
source_sha256: dc626ea170fb0912ccdc7458125c62ad57df7976fdb9712e478170fea4d06d2a
---

# [Rigidbody2D](Rigidbody2D.md).sleepMode

## Declaration

```csharp
public RigidbodySleepMode2D sleepMode;
```

### Description

The sleep state that the rigidbody will initially be in.

*Sleeping* is an optimisation that is used to temporarily remove an object from physics simulation when it is at rest. This property chooses whether the rigidbody should start off asleep, awake or have sleeping turned off altogether.  
  
For more information about Rigidbody sleeping, refer to the [Physics Overview](../Manual/PhysicsOverview.md).  
  
Additional resources: [Sleep](Rigidbody2D.Sleep.md), [IsSleeping](Rigidbody2D.IsSleeping.md), [WakeUp](Rigidbody2D.WakeUp.md), [Rigidbody.Sleep](Rigidbody.Sleep.md).
