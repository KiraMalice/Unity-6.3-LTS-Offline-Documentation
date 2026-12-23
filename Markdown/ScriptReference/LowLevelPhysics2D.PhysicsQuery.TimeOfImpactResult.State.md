---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult.State.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult.State.html"
source_sha256: 0a0d11142338be21dc32698eae275d8d4f6920a9e401b9b89a9ae177a62f6a24
---

# State

enumeration

## Declaration

```csharp

```

### Description

Describes the time-of-impact state.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult.State.Unknown.md) | The query encountered an error and returned an unknown result. This should not happen unless a serious issue was encountered. |
| [Failed](LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult.State.Failed.md) | The query failed to find a good result. The query ran out of iterations finding an impact. |
| [Overlapped](LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult.State.Overlapped.md) | The shapes were initially overlapped. |
| [Hit](LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult.State.Hit.md) | An impact was detected. |
| [Separated](LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult.State.Separated.md) | No impact was detected during the interval. |
