---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Touch-deltaPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Touch-deltaPosition.html"
source_sha256: 2d121b2a4036efdb708f23e32a174107a41764ec762302bd0125c9acb6d59152
---

# [Touch](Touch.md).deltaPosition

## Declaration

```csharp
public Vector2 deltaPosition;
```

### Description

The position delta since last change in pixel coordinates.

The absolute position of the touch is recorded periodically and available in the [position](Touch-position.md) property. The deltaPosition value is a Vector2 in pixel coordinates that represents the difference between the touch position recorded on the most recent update and that recorded on the previous update. The [deltaTime](Touch-deltaTime.md) value gives the time that elapsed between the previous and current updates; you can calculate the touch's speed of motion by dividing deltaPosition.magnitude by [deltaTime](Touch-deltaTime.md).  
  
Additional resources: [deltaTime](Touch-deltaTime.md).
