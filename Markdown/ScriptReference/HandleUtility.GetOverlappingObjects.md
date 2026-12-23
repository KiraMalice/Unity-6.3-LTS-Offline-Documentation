---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GetOverlappingObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GetOverlappingObjects.html"
source_sha256: 9fa4da1ccc0cc4d198e0c42c00617d84dee0ec8ee6f16c5281249432f4a23b96
---

# [HandleUtility](HandleUtility.md).GetOverlappingObjects

## Declaration

```csharp
public static void GetOverlappingObjects(Vector2 position,
List<Object> outObjectList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The mouse position to test. |
| outObjectList | The list to hold the returned objects. |

### Description

Gets an ordered list of objects that would be picked under the give mouse position.

The `position` argument specifies the test location in GUI coordinates.  
  
This function returns an unprocessed list of objects that could be either GameObjects or Components. This list also doesn't take the [SelectionBase attribute](UnityEngine.SelectionBaseAttribute.md) or prefab roots into account.  
  
This function must be called during a Scene GUI event that is not [Repaint](UnityEngine.EventType.Repaint.md). It only works with the current [SceneView](SceneView.md).  
  
Additional resources: [PickGameObject](HandleUtility.PickGameObject.md), [SceneView.duringSceneGui](SceneView-duringSceneGui.md).
