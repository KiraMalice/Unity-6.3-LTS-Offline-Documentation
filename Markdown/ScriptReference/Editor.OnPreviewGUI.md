---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.OnPreviewGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.OnPreviewGUI.html"
source_sha256: df51df34cd6a76641753fdc95aca594628cc6cb80ffd75d1b37ff9c0517f6b3e
---

# [Editor](Editor.md).OnPreviewGUI

## Declaration

```csharp
public void OnPreviewGUI(Rect r,
GUIStyle background);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | The rectangle in which to draw the preview. |
| background | Background image. |

### Description

Creates a custom preview for the preview area of the Inspector, the headers of the primary Editor, and the object selector.  
  
You must implement [Editor.HasPreviewGUI](Editor.HasPreviewGUI.md) for this method to be called.

If you implement [OnInteractivePreviewGUI](Editor.OnInteractivePreviewGUI.md), then this method is only called for non-interactive custom previews.
The overidden method should render a preview of the asset in the specified rectangle (r).
The default implementation is a no-op.  
  
**Note:** Inspector previews are limited to the primary Editor of persistent objects, such as GameObjectInspector, MaterialEditor, and TextureInspector. A component cannot have its own Inspector preview.

```csharp
using UnityEngine;
using UnityEditor;

[CreateAssetMenu]
class MyObject : ScriptableObject
{
    public string text;
}

// Show a preview of the text saved in MyObject.
[CustomEditor(typeof(MyObject))]
public class MyObjectEditor : Editor
{
    public override bool HasPreviewGUI() => true;

    public override void OnPreviewGUI(Rect r, GUIStyle background)
    {
        GUI.Label(r, (target as MyObject).text);
    }
}
```

Additional resources: [OnInteractivePreviewGUI](Editor.OnInteractivePreviewGUI.md).
