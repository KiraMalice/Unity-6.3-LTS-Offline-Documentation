---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.InsertArrayElementAtIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.InsertArrayElementAtIndex.html"
source_sha256: 544c62f764f2714c3586b47ee215b6c8a0c71496065952a6b624bde324b895b6
---

# [SerializedProperty](SerializedProperty.md).InsertArrayElementAtIndex

## Declaration

```csharp
public void InsertArrayElementAtIndex(int index);
```

### Description

Insert an new element at the specified index in the array.

The value of the inserted element is undefined and should be explicitly set after calling this function.   
Additional resources: [isArray](SerializedProperty-isArray.md), [arraySize](SerializedProperty-arraySize.md), [GetArrayElementAtIndex](SerializedProperty.GetArrayElementAtIndex.md).

```csharp
using UnityEditor;
using UnityEngine;

public class InsertArrayElementAtIndexExample : ScriptableObject
{
    public string[] m_Data;

    [MenuItem("Example/SerializedProperty/InsertArrayElementAtIndex Example")]
    static void MenuCallback()
    {
        InsertArrayElementAtIndexExample obj = ScriptableObject.CreateInstance<InsertArrayElementAtIndexExample>();
        obj.m_Data = new string[] { "The", "cat" };

        SerializedObject serializedObject = new SerializedObject(obj);
        SerializedProperty arrayProperty = serializedObject.FindProperty("m_Data");

        arrayProperty.InsertArrayElementAtIndex(1);
        arrayProperty.GetArrayElementAtIndex(1).stringValue = "big";

        arrayProperty.InsertArrayElementAtIndex(arrayProperty.arraySize);
        arrayProperty.GetArrayElementAtIndex(arrayProperty.arraySize - 1).stringValue = "jumped.";

        serializedObject.ApplyModifiedProperties();

        // Outputs "The big cat jumped."
        Debug.Log("Final array contents: " + string.Join(" ", obj.m_Data));
    }
}
```
