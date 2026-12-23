---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.SetInt.html"
source_sha256: 8046e77bd46706a9db8a9ca195f2ee8f0d3dfa2f8a40a4a93889601cf605cbc3
---

# [EditorPrefs](EditorPrefs.md).SetInt

## Declaration

```csharp
public static void SetInt(string key,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | Name of key to write integer to. |
| value | Value of the integer to write into the storage. |

### Description

Sets the value of the preference identified by key as an integer.

Sets the value of the preference identified by `key` as an integer.  
  
Additional resources: [GetInt](EditorPrefs.GetInt.md).

```csharp
// A small editor window that allows an integer value to be
// read and written to the EditorPrefs online storage.
//
// SetIntExample is the name of the int to read/write.

using UnityEngine;
using UnityEditor;

public class ExampleClass : EditorWindow
{
    int intValue = 42;

    [MenuItem("Examples/Prefs.SetInt Example")]
    static void Init()
    {
        ExampleClass window = (ExampleClass)EditorWindow.GetWindow(typeof(ExampleClass));
        window.Show();
    }

    void OnGUI()
    {
        int temp;
        temp = EditorPrefs.GetInt("SetIntExample", -1);
        EditorGUILayout.LabelField("Current stored value: " + temp.ToString());
        intValue = EditorGUILayout.IntField("Value to write to Prefs: ", intValue);
        if (GUILayout.Button("Save value: " + intValue.ToString()))
        {
            EditorPrefs.SetInt("SetIntExample", intValue);
            Debug.Log("SetInt: " + intValue);
        }
    }
}
```
