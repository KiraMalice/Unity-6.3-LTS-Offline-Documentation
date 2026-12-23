---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu-priority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu-priority.html"
source_sha256: a159dc30df341bc6ec15b8c25c5af28a503b2d02eeff62d4140ff596c910458f
---

**Method group is Obsolete**

# [IRenderPipelineGraphicsSettingsContextMenu](Rendering.IRenderPipelineGraphicsSettingsContextMenu.md).priority

## Declaration

```csharp
Obsolete 

public int priority;
```

### Description

Define a priority amongst contextual menu providers in case several target the same type.

The smaller the priority, the sooner it is used on the menu.
Default value is 0.
