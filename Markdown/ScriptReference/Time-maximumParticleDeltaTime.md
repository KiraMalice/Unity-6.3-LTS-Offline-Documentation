---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-maximumParticleDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-maximumParticleDeltaTime.html"
source_sha256: d444195147c67d0a6703b1acc36816633875ca20afc97610980660c17ec3158f
---

# [Time](Time.md).maximumParticleDeltaTime

## Declaration

```csharp
public static float maximumParticleDeltaTime;
```

### Description

The maximum time a frame can spend on particle updates. If the frame takes longer than this, then updates are split into multiple smaller updates.

Use this function to balance the accuracy of particle simulation against your performance target.  
  
Using a small value gives higher quality particle simulations, but takes more processing time. Particle updates run multiple times at smaller time increments,
if the frame time exceeds the threshold provided.  
  
Conversely, a higher value ensures that particle simulations are not broken down into multiple steps per frame, giving the best performance, but loses simulation
accuracy when using some of the more advanced particle simulation features.
