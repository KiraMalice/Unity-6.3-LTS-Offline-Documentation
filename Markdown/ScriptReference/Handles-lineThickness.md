---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles-lineThickness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles-lineThickness.html"
source_sha256: 95c4580c86e5655b525f65c739f6b2159494e833fabf21825979f7d587ba0e47
---

# [Handles](Handles.md).lineThickness

## Declaration

```csharp
public static float lineThickness;
```

### Description

Retrieves the user preference setting that controls the thickness of tool handle lines. (Read Only)

Tools like Move, Scale, or Rotate display their lines using this thickness value. Users can set this value in the Editor's [Preferences][Preferences](../Manual/preferences-scene-view.md) window.  
  
You can use the preferred thickness value in custom handles.  
  
Additional resources: [Handles.DrawLine](Handles.DrawLine.md), [Handles.DrawWireDisc](Handles.DrawWireDisc.md).
