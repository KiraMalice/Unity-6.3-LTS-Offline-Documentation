---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-clothSolverFrequency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-clothSolverFrequency.html"
source_sha256: 6780795bdbe15a56d99636e204fc924e976ca38a91f19bdde6b514af2f299392
---

# [Cloth](Cloth.md).clothSolverFrequency

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public float clothSolverFrequency;
```

### Description

Number of cloth solver iterations per second.

The solver frequency is specified as iterations per second. A solver frequency value of 240 corresponds to 4 iterations per frame at 60 frames per second. In general, simulation will become more accurate if higher solver frequency value is used. However, simulation time grows roughly linearly with solver frequency. Typically this value is between 120 and 300.
