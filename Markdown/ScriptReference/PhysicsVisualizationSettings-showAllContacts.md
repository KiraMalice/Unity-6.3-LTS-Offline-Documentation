---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsVisualizationSettings-showAllContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsVisualizationSettings-showAllContacts.html"
source_sha256: 7afa9400756b212b807edc9bcf1ef378b099a83aed36df76e16641bfa97eefa7
---

# [PhysicsVisualizationSettings](PhysicsVisualizationSettings.md).showAllContacts

## Declaration

```csharp
public static bool showAllContacts;
```

### Description

Whether the [PhysicsDebugWindow](PhysicsDebugWindow.md) visualizes all contacts.

If you set this property to false, only the following Colliders report collisions to the [PhysicsDebugWindow](PhysicsDebugWindow.md): physics objects that have MonoBehaviour scripts with OnCollisionsEnter, OnCollisionsStay, and OnCollisionExit methods implemented, and Colliders that have Collider.generatesContacts property set to `true`.  
  
If you set this property to true, all physics objects report all collisions to the [PhysicsDebugWindow](PhysicsDebugWindow.md). If this property is set to true, Unity still takes [PhysicsVisualizationSettings.useContactFiltering](PhysicsVisualizationSettings-useContactFiltering.md) into account.  
  
In Play mode, if you switch this property from false to true, this doesn't affect the Colliders that have already been initialized. In Play mode, if you switch this property from true to false, this hides the contact visualization but the Colliders remain subscribed.
