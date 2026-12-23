---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.OnGetFrameBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.OnGetFrameBounds.html"
source_sha256: 310479f69cce63e47e6ddead7d5c23a056156ec818e89e3aa57e05e9dc862c2f
---

# [Editor](Editor.md).OnGetFrameBounds()

## Declaration

```csharp

```

### Description

Gets custom bounds for the target of this editor.

Use this method to retrieve the Bounds for a custom window derived from the [Editor](Editor.Editor.md) class. This method is always used in conjunction with [Editor.HasFrameBounds](Editor.HasFrameBounds.md) which either returns true or false, depending on the implementation.

```csharp
using UnityEngine;
using UnityEditor;

// This example traverses all bones in the hierarchy and calculates bounds for the entire object
public class GameObjectEditorWindow: Editor
{
    private bool HasFrameBounds()
    {
        // the result of this function depends on implementation
        // it will most likely be used to evaluate whether bounds
        // can exist for the targets of this Editor Window
        return Selection.objects.Length > 0;
    }

    public Bounds OnGetFrameBounds()
    {
        Transform bone = Selection.activeTransform;
        Bounds bounds = new Bounds(bone.position, new Vector3(0, 0, 0));
        foreach (Transform child in bone)
            bounds.Encapsulate(child.position);

        if (bone.parent) bounds.Encapsulate(bone.parent.position);

        return bounds;
    }
}
```
