---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.DuplicateCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.DuplicateCommand.html"
source_sha256: 95d4901dbdb516f08d978d0acc54ddf7a99308ae11464a3c0839bc9b9b7f51ff
---

# [SerializedProperty](SerializedProperty.md).DuplicateCommand

## Declaration

```csharp
public bool DuplicateCommand();
```

### Description

Duplicates the array element referenced by the SerializedProperty.

Used to insert another element in the array, initialized to the same contents as the SerializedProperty.
Additional resources: [InsertArrayElementAtIndex](SerializedProperty.InsertArrayElementAtIndex.md)

```csharp
using UnityEditor;
using UnityEngine;

public class SerializedPropertyDuplicateCommandExample : ScriptableObject
{
    public string[] m_Data;

    [MenuItem("Example/SerializedProperty/DuplicateCommand Example")]
    static void MenuCallback()
    {
        SerializedPropertyDuplicateCommandExample obj = ScriptableObject.CreateInstance<SerializedPropertyDuplicateCommandExample>();
        obj.m_Data = new string[] { "A", "B", "C" };

        SerializedObject serializedObject = new SerializedObject(obj);
        SerializedProperty arrayProperty = serializedObject.FindProperty("m_Data");

        SerializedProperty element1 = arrayProperty.GetArrayElementAtIndex(1);
        element1.DuplicateCommand();
        element1.DuplicateCommand();

        // Last entry has been shifted from index 2 to index 4
        SerializedProperty lastElement = arrayProperty.GetArrayElementAtIndex(4);
        lastElement.DuplicateCommand();

        serializedObject.ApplyModifiedProperties();

        // Outputs "A B B B C C"
        Debug.Log("Final array contents: " + string.Join(" ", obj.m_Data));
    }
}
```
