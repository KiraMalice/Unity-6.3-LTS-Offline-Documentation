---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.HasPreviewGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.HasPreviewGUI.html"
source_sha256: 43df0e4b68388a3fe08954d64ccd740e099dfc50ef10d1d6adeba69aac1e6230
---

# [Editor](Editor.md).HasPreviewGUI

## Declaration

```csharp
public bool HasPreviewGUI();
```

### Returns

**bool**
True if this component can be Previewed in its current state.

### Description

Override this method in subclasses if you implement [OnPreviewGUI](Editor.OnPreviewGUI.md).

You can also use it to disable or enable preview depending on the target asset.
The default implementation simply returns false, so if you override [OnPreviewGUI](Editor.OnPreviewGUI.md) you have to override this method as well.  
  
**Note:** Inspector previews are limited to the primary editor of persistent objects (assets), e.g., GameObjectInspector, MaterialEditor, TextureInspector.
This means that it is currently not possible for a component to have its own inspector preview.

```csharp
using UnityEngine;
using UnityEditor;

public class GameObjectEditorWindow: EditorWindow
{
    GameObject gameObject;
    Editor gameObjectEditor;

    [MenuItem("Window/GameObject Editor")]
    static void ShowWindow()
    {
        GetWindow<GameObjectEditorWindow>("GameObject Editor");
    }

    void OnGUI()
    {
        gameObject = (GameObject) EditorGUILayout.ObjectField(gameObject, typeof(GameObject), true);

        if (gameObject != null)
        {
            if (gameObjectEditor == null)
                gameObjectEditor = Editor.CreateEditor(gameObject);

            gameObjectEditor.OnPreviewGUI(GUILayoutUtility.GetRect(500, 500), EditorStyles.whiteLabel);
        }
    }
}
```
