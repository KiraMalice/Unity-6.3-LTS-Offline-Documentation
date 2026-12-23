---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutManager.RegisterContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutManager.RegisterContext.html"
source_sha256: 8321dc7bc9f32ec6255119854c82c552df98bf3b954ef2d5c43c04a3b88bf0da
---

# [ShortcutManager](ShortcutManagement.ShortcutManager.md).RegisterContext

## Declaration

```csharp
public static void RegisterContext(ShortcutManagement.IShortcutContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The custom context to add to the shortcut context list. |

### Description

Registers a [IShortcutContext](ShortcutManagement.IShortcutContext.md) as a custom context used to filter shortcuts.

Additional resources: [ShortcutManager.UnregisterContext](ShortcutManagement.ShortcutManager.UnregisterContext.md).

```csharp
using UnityEditor;
using UnityEditor.ShortcutManagement;
using UnityEngine;

public class ShortcutContextSample : EditorWindow
{
    public class CustomShortcutContext : IShortcutContext
    {
        public bool active
        {
            get
            {
                if (!(focusedWindow is ShortcutContextSample view))
                    return false;

                return view.toggleValue;
            }
        }
    }

    [Shortcut("Custom Shortcut Context/Sample Shortcut", typeof(CustomShortcutContext), KeyCode.Mouse1)]
    static void SampleShortcut(ShortcutArguments args)
    {
        Debug.Log("The sample shortcut was called.");
    }

    bool m_ToggleValue = false;
    public bool toggleValue => m_ToggleValue;

    CustomShortcutContext m_ShortcutContext = new CustomShortcutContext();

    [MenuItem("Window/Custom Editor Window")]
    public static void ShowWindow()
    {
        ShortcutContextSample wnd = GetWindow<ShortcutContextSample>();
        wnd.titleContent = new GUIContent("Custom Editor Window");
    }

    void OnGUI()
    {
        var content = new GUIContent("Toggle", "Toggle to activate the shortcut context.");
        m_ToggleValue = EditorGUILayout.Toggle(content, m_ToggleValue);
    }

    private void OnEnable()
    {
        ShortcutManager.RegisterContext(m_ShortcutContext);
    }

    private void OnDisable()
    {
        ShortcutManager.UnregisterContext(m_ShortcutContext);
    }
}
```
