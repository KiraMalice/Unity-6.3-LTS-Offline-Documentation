---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint-enableUnpinned.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint-enableUnpinned.html"
source_sha256: 82152c3068aa8c723f21dd1d24957ef8d98f6b700765251c21ab6a69853ae2a3
---

# [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint.md).enableUnpinned

## Declaration

```csharp
public bool enableUnpinned;
```

### Description

Enable/Disable unpinned mode where only Body A is affected and body B and its local anchor point is ignored.
Body B must still be assigned so it is typical to assign a static ground body, preferably shared/reused.
