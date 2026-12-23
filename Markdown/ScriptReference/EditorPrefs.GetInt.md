---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.GetInt.html"
source_sha256: 1ed296bf7f22fe795c5e9df8f43e78d3641d7a760124f679858c929218b3b601
---

# [EditorPrefs](EditorPrefs.md).GetInt

## Declaration

```csharp
public static int GetInt(string key);
```

## Declaration

```csharp
public static int GetInt(string key,
int defaultValue = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | Name of key to read integer from. |
| defaultValue | Integer value to return if the key is not in the storage. |

### Returns

**int**
The value stored in the preference file.

### Description

Returns the value corresponding to `key` in the preference file if it exists.

If the value doesn't already exist in the preference file the function will return `defaultValue`.  
  
Additional resources: [SetInt](EditorPrefs.SetInt.md).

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

    [MenuItem("Examples/Prefs.GetInt Example")]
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
