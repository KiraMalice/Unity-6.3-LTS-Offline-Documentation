---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColliderErrorState2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColliderErrorState2D.html"
source_sha256: e3a171e3154317f4f54e207df13df62b9ec751c954697e2d0a2392524fbf7b11
---

# ColliderErrorState2D

enumeration

## Declaration

```csharp

```

### Description

Indicates what (if any) error was encountered when creating a 2D Collider.

This error state can be read directly from the 2D Collider via the property: [Collider2D.errorState](Collider2D-errorState.md).

### Properties

| Property | Description |
| --- | --- |
| [None](ColliderErrorState2D.None.md) | Indicates that no error was encountered, therefore the 2D Collider was created successfully. |
| [NoShapes](ColliderErrorState2D.NoShapes.md) | Indicates that no physics shapes were created by the 2D Collider because the state of 2D Collider resulted in vertices too close or an area that is too small for the physics engine to handle. |
| [RemovedShapes](ColliderErrorState2D.RemovedShapes.md) | Indicates that some physics shapes were not created by the 2D Collider because the state of 2D Collider resulted in vertices too close or an area that is too small for the physics engine to handle. |
