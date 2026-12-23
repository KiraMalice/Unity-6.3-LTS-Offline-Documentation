---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.GetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.GetBool.html"
source_sha256: 11f4a3fbc6dc87f3f08855f5c5edcdc107fa12fb35cd73b3d7048b1e4d004b7f
---

# [EditorPrefs](EditorPrefs.md).GetBool

## Declaration

```csharp
public static bool GetBool(string key);
```

## Declaration

```csharp
public static bool GetBool(string key,
bool defaultValue = false);
```

### Description

Returns the value corresponding to `key` in the preference file if it exists.

If it doesn't exist, it will return `defaultValue`.  
  
![](../../StaticFiles/ScriptRefImages/EditorPrefsBool.png)  
*Round rotations/positions and remember the active option.*

```csharp
using UnityEngine;
using UnityEditor;

public class EditorPrefsBoolExample : EditorWindow
{
    bool showRoundPosition = true;
    bool showRoundRotation = true;

    [MenuItem("Examples/Round positions-rotations")]
    static void Init()
    {
        EditorPrefsBoolExample window = (EditorPrefsBoolExample)EditorWindow.GetWindow(typeof(EditorPrefsBoolExample), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        showRoundPosition = EditorGUILayout.BeginToggleGroup("Round Position", showRoundPosition);
        if (GUILayout.Button("Round Position!"))
            DoRoundPosition();
        EditorGUILayout.EndToggleGroup();
        showRoundRotation = EditorGUILayout.BeginToggleGroup("Round Rotation", showRoundRotation);
        if (GUILayout.Button("Round Rotation!"))
            DoRoundRotation();
        EditorGUILayout.EndToggleGroup();
    }

    void DoRoundPosition()
    {
        foreach (Transform t in Selection.transforms)
            t.localPosition = new Vector3(Mathf.Round(t.localPosition.x),
                Mathf.Round(t.localPosition.z),
                Mathf.Round(t.localPosition.y));
    }

    void DoRoundRotation()
    {
        foreach (Transform t in Selection.transforms)
            t.rotation = Quaternion.Euler(
                new Vector3(Mathf.Round(t.eulerAngles.x / 45f) * 45f,
                    Mathf.Round(t.eulerAngles.y / 45f) * 45f,
                    Mathf.Round(t.eulerAngles.z / 45f) * 45f));
    }

    void OnFocus()
    {
        if (EditorPrefs.HasKey("ShowRoundPosition"))
            showRoundPosition = EditorPrefs.GetBool("ShowRoundPosition");
        if (EditorPrefs.HasKey("ShowRoundRotation"))
            showRoundPosition = EditorPrefs.GetBool("ShowRoundRotation");
    }

    void OnLostFocus()
    {
        EditorPrefs.SetBool("ShowRoundPosition", showRoundPosition);
        EditorPrefs.SetBool("ShowRoundRotation", showRoundRotation);
    }

    void OnDestroy()
    {
        EditorPrefs.SetBool("ShowRoundPosition", showRoundPosition);
        EditorPrefs.SetBool("ShowRoundRotation", showRoundRotation);
    }
}
```
