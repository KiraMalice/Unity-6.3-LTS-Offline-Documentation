---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-contactEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-contactEvents.html"
source_sha256: d069ea1e3d8bbec1d081166ab04fa7cf5211a7e156b13f9a8ab63492c81270e5
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).contactEvents

## Declaration

```csharp
public bool contactEvents;
```

### Description

Controls whether this shape produces contact events which can be retrieved after the simulation has completed.
Any contact events can be used to call the assigned [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md).
A contact event is produced if either shapes involved have their contactEvents enabled.
A contact event will produce a [IContactCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.md) to the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved.
