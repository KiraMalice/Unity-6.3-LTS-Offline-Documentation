---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection.html"
source_sha256: 80adc4ebc1b8e70571b35e465ea5aab13de7800ac6c84bb2d0816de1eca699d9
---

# Selection

class in
UnityEditor

## Declaration

```csharp

```

### Description

Access to the selection in the editor.

### Static Properties

| Property | Description |
| --- | --- |
| [activeContext](Selection-activeContext.md) | Returns the current context object, as was set via SetActiveObjectWithContext. |
| [activeEntityId](Selection-activeEntityId.md) | Returns the entityId of the actual object selection. Includes Prefabs, non-modifiable objects. |
| [activeGameObject](Selection-activeGameObject.md) | Returns the active game object. (The one shown in the inspector). |
| [activeObject](Selection-activeObject.md) | Returns the actual object selection. Includes Prefabs, non-modifiable objects. |
| [activeTransform](Selection-activeTransform.md) | Returns the active transform. (The one shown in the inspector). |
| [assetGUIDs](Selection-assetGUIDs.md) | Returns the guids of the selected assets. |
| [count](Selection-count.md) | Returns the number of objects in the Selection. |
| [entityIds](Selection-entityIds.md) | The actual unfiltered selection from the Scene returned as entityIds instead of objects. |
| [gameObjects](Selection-gameObjects.md) | Returns the actual game object selection. Includes Prefabs, non-modifiable objects. |
| [objects](Selection-objects.md) | The actual unfiltered selection from the Scene. |
| [selectionChanged](Selection-selectionChanged.md) | Delegate callback triggered when currently active/selected item has changed. |
| [transforms](Selection-transforms.md) | Returns the top level selection, excluding Prefabs. |

### Static Methods

| Method | Description |
| --- | --- |
| [Contains](Selection.Contains.md) | Returns whether an object is contained in the current selection. |
| [GetFiltered](Selection.GetFiltered.md) | Returns the current selection filtered by type and mode. |
| [GetTransforms](Selection.GetTransforms.md) | Retrieves the transforms of selected objects. |
| [SetActiveObjectWithContext](Selection.SetActiveObjectWithContext.md) | Selects an object with a context. |
