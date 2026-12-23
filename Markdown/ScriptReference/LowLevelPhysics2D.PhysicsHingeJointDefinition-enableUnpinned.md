---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJointDefinition-enableUnpinned.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJointDefinition-enableUnpinned.html"
source_sha256: 126275427eefd7d2755c63f51a8d107f5f8b54413924b10d8973dbc539ddc7ca
---

# [PhysicsHingeJointDefinition](LowLevelPhysics2D.PhysicsHingeJointDefinition.md).enableUnpinned

## Declaration

```csharp
public bool enableUnpinned;
```

### Description

Enable/Disable unpinned mode where only Body A is affected and body B and its local anchor point is ignored.
Body B must still be assigned so it is typical to assign a static ground body, preferably shared/reused.
