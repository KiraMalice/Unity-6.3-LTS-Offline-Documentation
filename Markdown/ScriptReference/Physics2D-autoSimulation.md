---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-autoSimulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-autoSimulation.html"
source_sha256: 0e873cdf3c68da94d90f7e56738249b58db31e90b09369e2aadcb3687a6e326b
---

**Removed**

# [Physics2D](Physics2D.md).autoSimulation

## Declaration

```csharp
Obsolete 

public static bool autoSimulation;
```

### Description

Set whether the physics should be simulated automatically or not.

By default, physics is updated every [Time.fixedDeltaTime](Time-fixedDeltaTime.md) during the play mode. It happens automatically as part of the regular game loop.  
  
However, there are cases where being able to advance physics manually is needed. One particular example example could be networked physics where rewinding time back and applying all the player input is required up on receiving data from the authoritative server.  
  
To control the physics simulation manually, disable the automatic simulation first and then use [Physics2D.Simulate](Physics2D.Simulate.md) to advance time. Note that [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) will still be called at the rate defined by [Time.fixedDeltaTime](Time-fixedDeltaTime.md), but the physics simulation will no longer be advanced automatically.  
  
Additional resources: [Physics2D.Simulate](Physics2D.Simulate.md).
