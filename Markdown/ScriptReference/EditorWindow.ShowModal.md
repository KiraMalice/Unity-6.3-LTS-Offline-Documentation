---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.ShowModal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.ShowModal.html"
source_sha256: 62125b99ed106d523295fb7ecfc9d69bd2cba8c514b768d4083d4677c127faeb
---

# [EditorWindow](EditorWindow.md).ShowModal

## Declaration

```csharp
public void ShowModal();
```

### Description

Show modal editor window.

Other windows will not be accessible and any script recompilation will not happen until this window is closed.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class ShowModalExample : EditorWindow
{
    [MenuItem("Examples/Modal Window")]
    public static void ShowExample()
    {
        ShowModalExample wnd = GetWindow<ShowModalExample>();
        wnd.titleContent = new GUIContent("Must Read Before Continuing");
        wnd.ShowModal();
    }

    public void OnEnable()
    {
        Label recommendationLabel = new Label("We recommend you activate this custom setting before you continue.");
        rootVisualElement.Add(recommendationLabel);
        Label instructionLabel = new Label("To continue using the Editor, you can either activate the setting, or choose to ignore it by closing the window.");
        rootVisualElement.Add(instructionLabel);
        Button customSettingButton = new Button(() =>
        {
            Debug.Log("Custom Setting Activated");
            Close();
        });
        customSettingButton.text = "Activate Custom Setting";
        rootVisualElement.Add(customSettingButton);
    }
}
```
