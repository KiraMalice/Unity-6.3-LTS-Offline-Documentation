---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsVisualizationSettings-useVariedContactColors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsVisualizationSettings-useVariedContactColors.html"
source_sha256: 2afd5305a76adbb63ec12a3cb356681d2c5204247d7559e363d13c0cf0232aa5
---

# [PhysicsVisualizationSettings](PhysicsVisualizationSettings.md).useVariedContactColors

## Declaration

```csharp
public static bool useVariedContactColors;
```

### Description

Whether varied colors are used for [PhysicsDebugWindow](PhysicsDebugWindow.md) contact visualization.

If you set this property to false, [PhysicsVisualizationSettings.contactColor](PhysicsVisualizationSettings-contactColor.md), [PhysicsVisualizationSettings.contactImpulseColor](PhysicsVisualizationSettings-contactImpulseColor.md), and [PhysicsVisualizationSettings.contactSeparationColor](PhysicsVisualizationSettings-contactSeparationColor.md) properties are used to visualize contacts.  
  
If you set this property to true, random colors are used to visualize contacts. The Collider instance ID is hashed into a color that is used for the arrow representing the contact normal. The separation is visualized by an inverse color and the impulse is black. Note that [PhysicsDebugWindow](PhysicsDebugWindow.md) does not take [PhysicsVisualizationSettings.baseAlpha](PhysicsVisualizationSettings-baseAlpha.md) into account.
