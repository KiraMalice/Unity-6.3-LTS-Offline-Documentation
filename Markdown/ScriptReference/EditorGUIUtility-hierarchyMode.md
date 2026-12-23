---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-hierarchyMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-hierarchyMode.html"
source_sha256: 2a455cbdf15c2874607bf41f35ff91e45e20ae918afdf66070b897b748fe850a
---

# [EditorGUIUtility](EditorGUIUtility.md).hierarchyMode

## Declaration

```csharp
public static bool hierarchyMode;
```

### Description

Is the Editor GUI in hierarchy mode?

In hierarchy mode, [EditorGUI.Foldout](EditorGUI.Foldout.md) controls are positioned with the foldout triangle to the left of the specified [Rect](Rect.md) for the control, rather than being inside the Rect. This way, the label of the foldout is aligned together with labels of other Editor GUI controls.
