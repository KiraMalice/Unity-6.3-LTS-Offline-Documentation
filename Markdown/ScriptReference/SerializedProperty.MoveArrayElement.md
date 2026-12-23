---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.MoveArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.MoveArrayElement.html"
source_sha256: 9137a207156fa1baaa7b90461cafc00eb74ed2f568899d92bcee25934c95044e
---

# [SerializedProperty](SerializedProperty.md).MoveArrayElement

## Declaration

```csharp
public bool MoveArrayElement(int srcIndex,
int dstIndex);
```

### Description

Move an array element from srcIndex to dstIndex.

Additional resources: [isArray](SerializedProperty-isArray.md), [InsertArrayElementAtIndex](SerializedProperty.InsertArrayElementAtIndex.md), [DeleteArrayElementAtIndex](SerializedProperty.DeleteArrayElementAtIndex.md)

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

public class MoveArrayElementExample : ScriptableObject
{
    public List<string> m_Data;

    [MenuItem("Example/SerializedProperty/MoveArrayElementExample Example")]
    static void MenuCallback()
    {
        MoveArrayElementExample obj = ScriptableObject.CreateInstance<MoveArrayElementExample>();
        obj.m_Data = new List<string>() { "cat", "The", "jumped.", "big" };

        SerializedObject serializedObject = new SerializedObject(obj);
        SerializedProperty arrayProperty = serializedObject.FindProperty("m_Data");

        arrayProperty.MoveArrayElement(0, 1);
        arrayProperty.MoveArrayElement(3, 1);

        serializedObject.ApplyModifiedProperties();

        // Outputs "The big cat jumped."
        Debug.Log("Final array contents: " + string.Join(" ", obj.m_Data));
    }
}
```
