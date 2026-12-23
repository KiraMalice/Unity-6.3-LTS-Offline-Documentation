---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.RegisterCreatedObjectUndo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.RegisterCreatedObjectUndo.html"
source_sha256: e248f1e834629bcc1a69a32e6dc18f47baeb14cacb038970512b2b0af586aaa6
---

# [Undo](Undo.md).RegisterCreatedObjectUndo

## Declaration

```csharp
public static void RegisterCreatedObjectUndo(Object objectToUndo,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectToUndo | The newly created object. This object is destroyed when the undo operation is performed. When the value is a GameObject, Unity registers the GameObject and its child GameObjects, but not sibling or parent GameObjects. |
| name | The name of the action to undo. Use this string to provide a short description of the action to be undone. For **Undo** or **Redo** items in the **Edit** menu, Unity adds "Undo" or "Redo" to the string that you provide. For example, if you provide the string "Create GameObject", the Unity Editor displays the menu item **Edit** > **Undo Create GameObject**. |

### Description

Registers an undo operation to undo the creation of an object.

This method registers the creation of an object to the undo stack so that users can undo a create object action. Use this method each time you define an action that creates an object, for example, inside a custom Editor or menu item. Unity updates the undo action in the **Edit** menu with the name of the undo operation.
When the user performs the undo action, Unity destroys the object.  
  
**Note:** The undo process destroys objects in the same way as [Object.Destroy](Object.Destroy.md), but with no delay.  
  
When you create and modify an object at the same time, use the following workflow to ensure that [Undo.RegisterCreatedObjectUndo](Undo.RegisterCreatedObjectUndo.md) saves all updates to the object:

1. Create the object.
2. Register the object as created with `Undo.RegisterCreatedObjectUndo`.
3. Register the object with [Undo.RegisterCompleteObjectUndo](Undo.RegisterCompleteObjectUndo.md) so that the Editor records changes to the object. If the object has any child GameObjects, register it with [Undo.RegisterFullObjectHierarchyUndo](Undo.RegisterFullObjectHierarchyUndo.md) instead.
4. Update the object.

If you do not follow this workflow, `Undo.RegisterCreatedObjectUndo` might not save any updates to the object other than object creation.  
  
When you register a new object with `Undo.RegisterCreatedObjectUndo`, Unity registers any changes to objects that are currently recorded by [Undo.RecordObject](Undo.RecordObject.md) and then stops recording. This means that after you register a new object, Unity does not record any subsequent changes to any other objects that `Undo.RecordObject` was already recording.  
  
When Unity is already recording changes to existing objects with `Undo.RecordObject` and you want to register newly created objects, it is best practice to follow this workflow:

1. Complete any changes you want to make to objects that `Undo.RecordObject` is recording. Unity calls [Undo.FlushUndoRecordObjects](Undo.FlushUndoRecordObjects.md) automatically.
2. Register newly created objects with `Undo.RegisterCreatedObjectUndo`.

If you do not follow this workflow, Unity might not store the state of the recorded objects on the undo stack correctly.  
  
The following example shows how to create and modify a GameObject with a child as an operation that can be undone in a single undo step.

```csharp
using UnityEditor;
using UnityEngine;

class CreateGameObjectMenu
{
    [MenuItem("Example/Create GameObject")]
    static void CreateGameObject()
    {
        // Create new undo group
        Undo.IncrementCurrentGroup();

        // Create GameObject hierarchy
        GameObject go = new GameObject("my GameObject");
        Undo.RegisterCreatedObjectUndo(go, "Create my GameObject");
        GameObject child = new GameObject();
        Undo.RegisterCreatedObjectUndo(child, "Create child");
        Undo.SetTransformParent(child.transform, go.transform, "Modify parent");

        // Move GameObject hierarchy
        Undo.RegisterFullObjectHierarchyUndo(go, "Update my GameObject position");
        go.transform.position = new Vector3(5, 5, 5);

        // Name undo group
        Undo.SetCurrentGroupName("Create and Reposition GameObject with Child");
    }
}
```

**Note:** This operation cannot be performed when [isProcessing](Undo-isProcessing.md) is `true`.
