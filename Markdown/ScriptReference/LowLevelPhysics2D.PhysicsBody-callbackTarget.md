---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody-callbackTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody-callbackTarget.html"
source_sha256: ae29834baa7d9f7ce0f72c43202fa79730d3f1046054df4e1937764c9231fc27
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).callbackTarget

## Declaration

```csharp
public object callbackTarget;
```

### Description

Get/Set the System.Object that event callbacks for this body will be sent to.
Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected.
To avoid this, you should have at least a single reference to the object in your code.
This includes the following events:
- A [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md) with call [IBodyUpdateCallback](LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.md).
